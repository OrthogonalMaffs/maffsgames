"""Make Lend Me a Fiver?'s recorded voice (VOICE-FILES): one MP3 per spoken string, Google Gemini-TTS.

    python -X utf8 tools/voice/generate.py --dry-run     count, characters and estimated cost; no key, no network
    python -X utf8 tools/voice/generate.py               the paid run; only makes what is new or has changed

Run by hand on Jon's machine, never in CI. Gemini voices refuse a plain API key, so it uses Jon's own sign-in
(gcloud auth application-default login): a short-lived token, sent only in the request header and never printed or
stored by this script. Files are static: a player's device sends nothing.
A file's name is a hash of its model, voice, mood and text, so changing any of them makes a new file.
"""
import argparse
import base64
import concurrent.futures
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request

REPO = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
GAME = os.path.join(REPO, 'games', 'lend-me-a-fiver')
OUT = os.path.join(GAME, 'voice')
ENDPOINT = 'https://texttospeech.googleapis.com/v1/text:synthesize'
MODEL = 'gemini-3.1-flash-tts-preview'
LANGUAGE = 'en-GB'

# Jon's moods, verbatim (docs/queue/next.md, VOICE-FILES; 18 and 19 Dec 2026). The teacher has no accent.
TEACHER = ('A warm, friendly, patient teacher reading a maths question clearly to a four-year-old')
MOODS = {
    'teacher': ('Pulcherrima', TEACHER),
    'praise': ('Umbriel', 'A super cool unicorn from Devon just back from surfing in Newquay is giving feedback on '
               'a quiz that a 4 year old is taking. He is very impressed. You can hear the tiniest bit of a '
               'West Country accent, not broad, just a twang'),
    'soft': ('Umbriel', 'A super cool unicorn just back from surfing in Newquay is giving feedback on a quiz that '
             'a 4 year old is taking. The child got it wrong, so he is kind and gentle about it. You can hear the '
             'tiniest bit of a West Country accent, not broad, just a twang'),
    'encourage': ('Umbriel', 'A super cool unicorn just back from surfing in Newquay is getting a 4 year old ready '
                  'for the next question in a quiz. He is cheerful and relaxed. You can hear the tiniest bit of a '
                  'West Country accent, not broad, just a twang'),
}

# Published prices, cloud.google.com/text-to-speech/pricing, read 19 Dec 2026.
USD_IN, USD_OUT, AUDIO_TOKENS_PER_SECOND = 1.0 / 1e6, 20.0 / 1e6, 25
GBP_PER_USD = 0.80          # rounded up, for the estimate only
STOP_GBP = 3.0
WORKERS = 6                 # requests in flight; a 429 waits and tries again


def strings():
    """Every (mood, text) the game can speak, in a stable order, without repeats."""
    with open(os.path.join(GAME, 'bank.json'), encoding='utf-8') as f:
        items = json.load(f)['items']
    with open(os.path.join(GAME, 'index.html'), encoding='utf-8') as f:
        html = f.read()
    found = [('teacher', it['say']) for it in items] + [('teacher', it['fb']) for it in items]
    found.append(('teacher', re.search(r"var INSTRUCTION = '(.*?)';", html).group(1)))
    found.append(('teacher', 'Well done!'))
    found.append(('teacher', 'Five stars!'))
    found += [('teacher', 'You got %d star%s.' % (n, '' if n == 1 else 's')) for n in range(5)]
    block = re.search(r'var LINES = \{(.*?)\n  \};', html, re.S).group(1)
    for mood in ('praise', 'soft', 'encourage'):
        body = re.search(r'\b%s: \[(.*?)\]' % mood, block, re.S).group(1)
        lines = [json.loads(s) for s in re.findall(r'"(?:[^"\\]|\\.)*"', body)]
        if not lines:
            sys.exit('no %s lines found in the page' % mood)
        found += [(mood, t) for t in lines]
    return list(dict.fromkeys(found))


# Jon, 19 Dec 19:07: the API refuses this line with the current encourage prompt, so it keeps the recording made with
# the prompt's earlier wording (which Jon heard and chose). It is never made again; the manifest says where it came from.
EARLIER = {('encourage', 'Take your time. Unicorns are never in a hurry.'): (
    'a716df853abee89c.mp3', "recorded with the encourage mood's earlier wording, 19 Dec")}


def file_name(mood, text):
    if (mood, text) in EARLIER:
        return EARLIER[mood, text][0]
    voice, prompt = MOODS[mood]
    raw = '\x1f'.join((MODEL, LANGUAGE, voice, prompt, text))
    return hashlib.sha1(raw.encode('utf-8')).hexdigest()[:16] + '.mp3'


def estimate(todo):
    """USD. Speech length is guessed from characters: 12 a second (slow, for young children) plus 0.6 s a clip."""
    tokens_in = sum((len(MOODS[m][1]) + len(t)) / 4 for m, t in todo)
    seconds = sum(len(t) / 12 + 0.6 for _, t in todo)
    return seconds, tokens_in * USD_IN + seconds * AUDIO_TOKENS_PER_SECOND * USD_OUT


_token = [None, 0.0]


def access_token():
    """A short-lived token from Jon's own sign-in (gcloud application-default); held in memory, never printed."""
    if not _token[0] or time.time() - _token[1] > 1800:
        gcloud = shutil.which('gcloud') or os.path.expanduser('~/google-cloud-sdk/bin/gcloud')
        out = subprocess.run([gcloud, 'auth', 'application-default', 'print-access-token'],
                             capture_output=True, text=True)
        if out.returncode or not out.stdout.strip():
            sys.exit('not signed in: run  gcloud auth application-default login')
        _token[:] = [out.stdout.strip(), time.time()]
    return _token[0]


class Refused(Exception):
    pass


def speak(project, mood, text):
    voice, prompt = MOODS[mood]
    body = {'input': {'prompt': prompt, 'text': text},
            'voice': {'languageCode': LANGUAGE, 'name': voice, 'modelName': MODEL},
            'audioConfig': {'audioEncoding': 'MP3'}}
    data = json.dumps(body).encode('utf-8')
    for attempt in range(6):
        token = access_token()
        req = urllib.request.Request(ENDPOINT, data=data, headers={
            'Content-Type': 'application/json', 'Authorization': 'Bearer ' + token, 'x-goog-user-project': project})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return base64.b64decode(json.load(r)['audioContent'])
        except urllib.error.HTTPError as e:
            said = e.read().decode('utf-8', 'replace').replace(token, '***')[:600]
            if e.code == 400 and attempt >= 2:   # one line refused, not the run: report it and carry on
                raise Refused(said)
            if e.code not in (400, 429, 500, 502, 503, 504) or attempt == 5:
                sys.exit('the API refused (%d): %s' % (e.code, said))
        except (urllib.error.URLError, TimeoutError) as e:
            if attempt == 5:
                sys.exit('the API could not be reached: %s' % str(e).replace(token, '***'))
        time.sleep(15 * (attempt + 1))


def write_manifest(wanted):
    manifest = {'model': MODEL, 'language': LANGUAGE,
                'moods': {m: {'voice': v, 'prompt': p} for m, (v, p) in MOODS.items()}, 'files': {}}
    for (mood, text), (_, note) in EARLIER.items():
        manifest.setdefault('earlier', {}).setdefault(mood, {})[text] = note
    for mood, text in wanted:
        if os.path.isfile(os.path.join(OUT, file_name(mood, text))):
            manifest['files'].setdefault(mood, {})[text] = file_name(mood, text)
    with open(os.path.join(OUT, 'index.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
        f.write('\n')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--project', help='the Google Cloud project id or number (needed for the paid run)')
    args = ap.parse_args()
    wanted = strings()
    todo = [(m, t) for m, t in wanted if not os.path.isfile(os.path.join(OUT, file_name(m, t)))]
    seconds, usd = estimate(todo)
    for mood in MOODS:
        rows = [t for m, t in wanted if m == mood]
        print('%-10s %4d strings %6d characters' % (mood, len(rows), sum(map(len, rows))))
    print('total      %4d strings %6d characters; %d to make' % (len(wanted), sum(len(t) for _, t in wanted), len(todo)))
    print('estimate   %.1f minutes of audio, $%.2f (about GBP %.2f); twice as long would be GBP %.2f'
          % (seconds / 60, usd, usd * GBP_PER_USD, 2 * usd * GBP_PER_USD))
    if args.dry_run:
        return
    if usd * GBP_PER_USD > STOP_GBP:
        sys.exit('STOP: the estimate is over GBP %.0f' % STOP_GBP)
    if not args.project:
        sys.exit('give --project')
    os.makedirs(OUT, exist_ok=True)
    lost = [job for job in todo if job in EARLIER]
    if lost:
        sys.exit('STOP: the kept recording is missing; restore it from git: %s' % file_name(*lost[0]))
    access_token()
    refused = []

    def make(job):
        path = os.path.join(OUT, file_name(*job))
        try:
            data = speak(args.project, *job)
        except Refused:
            refused.append(job)
            return
        with open(path + '.part', 'wb') as f:
            f.write(data)
        os.replace(path + '.part', path)

    with concurrent.futures.ThreadPoolExecutor(WORKERS) as pool:
        jobs = [pool.submit(make, job) for job in todo]
        try:
            for n, done in enumerate(concurrent.futures.as_completed(jobs), 1):
                done.result()
                if n % 25 == 0 or n == len(todo):
                    print('  made %d of %d' % (n, len(todo)), flush=True)
        except BaseException:
            for job in jobs:
                job.cancel()
            raise
    keep = {file_name(m, t) for m, t in wanted} | {'index.json'}
    for name in os.listdir(OUT):
        if name not in keep:
            os.remove(os.path.join(OUT, name))
    write_manifest(wanted)
    sizes = [os.path.getsize(os.path.join(OUT, n)) for n in os.listdir(OUT) if n.endswith('.mp3')]
    print('done: %d files, %.1f MB' % (len(sizes), sum(sizes) / 1e6))
    for mood, text in refused:
        print('refused by the API (not made): %s | %s' % (mood, text))
    if refused:
        sys.exit(1)


if __name__ == '__main__':
    main()
