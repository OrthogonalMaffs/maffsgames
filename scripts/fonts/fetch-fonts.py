#!/usr/bin/env python3
"""Fetch the web fonts students see, pinned for the phone-fit checks (contract FONT-FIT, 10 Oct 2026).

Test-only: no page loads these. The checks serve them in place of the CDNs (bank_common.real_fonts_route), so
every phone-fit measurement is taken in the fonts a phone draws, not in the runner's fallback font.

    python scripts/fonts/fetch-fonts.py          # (re)writes scripts/fonts/katex/, google/, dejavu/ and SHA256SUMS
    python scripts/fonts/fetch-fonts.py --compare [--warn-only]   # the live files against SHA256SUMS (CI: --warn-only)
    python scripts/fonts/fetch-fonts.py --selftest                # --compare's plants (no network)

  katex/   KaTeX 0.16.9 (the version every page loads from cdn.jsdelivr.net), from the npm registry's tarball:
           dist/katex.min.css, katex.min.js, contrib/auto-render.min.js, every fonts/*.woff2, and its LICENSE.
  google/  every Google Fonts stylesheet the site's pages request (each distinct css2 URL, found by scanning the
           repo's .html, .js and .css), fetched with headless Chromium's user agent so Google returns exactly the
           woff2 @font-face rules Chromium gets; and every font file those stylesheets name, by its fonts.gstatic.com
           path. google/manifest.json maps each css2 query string to its stylesheet file.
  dejavu/  Ubuntu 24.04's DejaVu fallback faces, fonts-dejavu-core and fonts-dejavu-mono 2.37-8 (the packages the bare
           runner has), checksum-pinned. Not a web font: CI's container jobs unpack them to pin the generic families
           (the workflow's "Pin fallback fonts" step), from here, so no job fetches them from Launchpad (contract SHARD,
           27 Oct 2026: that fetch, on every job, was what made job setup slow).
"""
import difflib, hashlib, io, json, os, re, sys, tarfile, time, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
KATEX_TGZ = "https://registry.npmjs.org/katex/-/katex-0.16.9.tgz"
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "HeadlessChrome/141.0.7390.37 Safari/537.36")
CSS2 = re.compile(r"https://fonts\.googleapis\.com/css2\?[^\"'\s)<>]+")


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def write(rel, data):
    p = os.path.join(HERE, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "wb") as f:
        f.write(data)


def katex():
    tar = tarfile.open(fileobj=io.BytesIO(get(KATEX_TGZ)), mode="r:gz")
    want = re.compile(r"^package/(LICENSE|dist/katex\.min\.(css|js)|dist/contrib/auto-render\.min\.js|dist/fonts/[^/]+\.woff2)$")
    n = 0
    for m in tar.getmembers():
        if m.isfile() and want.match(m.name):
            write(os.path.join("katex", m.name[len("package/"):]), tar.extractfile(m).read())
            n += 1
    return n


# The two packages the workflow's "Pin fallback fonts" step unpacks, with their pinned SHA256 (Ubuntu 24.04, 2.37-8).
DEJAVU = (("fonts-dejavu-core_2.37-8_all.deb", "40049660c194f3b8a2541fc7369efebb10e9f94bdac836a2f38fafedd10fa73a"),
          ("fonts-dejavu-mono_2.37-8_all.deb", "8a599d6553307db7ecb795d2f0e5a301e03234afc75c7358b0ba43466454c89a"))
DEJAVU_FROM = ("https://launchpad.net/ubuntu/+archive/primary/+files/",
               "http://archive.ubuntu.com/ubuntu/pool/main/f/fonts-dejavu/")


def dejavu():
    """The DejaVu packages, each from the first source whose bytes match its pinned SHA256, and their copyright file."""
    for name, sha in DEJAVU:
        for base in DEJAVU_FROM:
            try:
                data = get(base + name)
            except OSError:
                continue
            if hashlib.sha256(data).hexdigest() == sha:
                write(os.path.join("dejavu", name), data)
                break
        else:
            raise SystemExit("dejavu: no source gave %s with SHA256 %s" % (name, sha))
    import subprocess, tempfile
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["dpkg-deb", "-x", os.path.join(HERE, "dejavu", DEJAVU[0][0]), t], check=True)
        write(os.path.join("licences", "dejavu-copyright.txt"),
              open(os.path.join(t, "usr", "share", "doc", "fonts-dejavu-core", "copyright"), "rb").read())
    return len(DEJAVU)


def site_css2_urls():
    urls = set()
    for d, dirs, files in os.walk(ROOT):
        dirs[:] = [x for x in dirs if not x.startswith(".") and x != "node_modules" and
                   os.path.join(d, x) != os.path.join(ROOT, "scripts", "fonts")]
        for f in files:
            if f.endswith((".html", ".js", ".css")):
                txt = open(os.path.join(d, f), encoding="utf-8", errors="replace").read()
                urls.update(u.replace("&amp;", "&") for u in CSS2.findall(txt))
    return sorted(urls)


def google():
    manifest, files = {}, set()
    for url in site_css2_urls():
        query = url.split("?", 1)[1]
        css = get(url).decode("utf-8")
        name = "css/%s.css" % hashlib.sha1(query.encode()).hexdigest()[:16]
        write(os.path.join("google", name), css.encode("utf-8"))
        manifest[query] = name
        files.update(re.findall(r"url\((https://fonts\.gstatic\.com/[^)]+)\)", css))
    for u in sorted(files):
        write(os.path.join("google", "gstatic", u.split("fonts.gstatic.com/", 1)[1]), get(u))
    write(os.path.join("google", "manifest.json"),
          (json.dumps(manifest, indent=1, sort_keys=True) + "\n").encode("utf-8"))
    return len(manifest), len(files)


# Each Google family's licence, from Google's own fonts repository (the file a family ships with). Every family the
# site loads is SIL OFL 1.1 except Special Elite (Apache 2.0); confirmed from the fonts' own name table (ID 14).
LICENCES = {f: "https://raw.githubusercontent.com/google/fonts/main/ofl/%s/OFL.txt" % f for f in (
    "outfit", "jetbrainsmono", "nunito", "pressstart2p", "sharetechmono", "bebasneue", "playfairdisplay",
    "courierprime", "patrickhand")}


def licences():
    for fam, url in LICENCES.items():
        write(os.path.join("licences", fam + "-OFL.txt"), get(url))
    write(os.path.join("licences", "specialelite-LICENSE.txt"),
          get("https://raw.githubusercontent.com/google/fonts/main/apache/specialelite/LICENSE.txt"))
    # KaTeX's fonts carry the SIL OFL (their name table, ID 14; MathJax-derived), its code the MIT LICENSE in katex/.
    ofl = open(os.path.join(HERE, "licences", "outfit-OFL.txt"), encoding="utf-8").read()
    body = ofl[ofl.index("This Font Software is licensed"):]
    # The copyright notice exactly as KaTeX_Main-Regular carries it (name table, ID 0).
    from fontTools.ttLib import TTFont
    notice = TTFont(os.path.join(HERE, "katex", "dist", "fonts", "KaTeX_Main-Regular.woff2"))["name"].getDebugName(0)
    write(os.path.join("licences", "katex-fonts-OFL.txt"),
          (notice + "\n\n" + body).encode("utf-8"))
    return len(LICENCES) + 2


def sums():
    lines = []
    for d, _, files in os.walk(HERE):
        for f in files:
            p = os.path.join(d, f)
            rel = os.path.relpath(p, HERE).replace(os.sep, "/")
            if rel in ("SHA256SUMS", "fetch-fonts.py", "README.md") or rel.startswith("licences/"):
                continue
            lines.append("%s  %s" % (hashlib.sha256(open(p, "rb").read()).hexdigest(), rel))
    write("SHA256SUMS", ("\n".join(sorted(lines, key=lambda l: l.split("  ", 1)[1])) + "\n").encode())
    return len(lines)


# ---------------------------------------------------------------------------------------------------------------------
# Kept current (TEST-ASSETS-LOCAL, Jon, 21 Dec 2026: "we need to ensure that file is kept current"). The copies above are
# what every browser check loads in place of the CDNs, so a CDN file that changes must show up here, not as a page
# measured against bytes no student gets. Three checks keep them current: test-real-fonts.py fails a page that loads a KaTeX
# version other than the copy's, or asks Google for a family or weight the copy does not hold (both in every PR's
# checks); and this --compare, in the nightly full run, fetches every file a CDN serves from the copy's own list
# (SHA256SUMS) and compares hashes. A file that differs is fetched up to 4 more times, a few seconds apart: one that
# matches its pin on a later fetch is a WARN (Google sometimes words a stylesheet differently; the diff is printed), one
# that differs on every fetch fails, naming the file, its URL and the one command that refreshes
# the copies (this script, no argument). An upstream that cannot be reached is a WARN, never a failure: the nightly
# must not go red on GitHub's or Google's bad night, only on a file that really changed.
# Not compared: katex/LICENSE and google/manifest.json (no CDN serves them to a page) and dejavu/ (Ubuntu's packages).
# ---------------------------------------------------------------------------------------------------------------------
REFRESH = "python scripts/fonts/fetch-fonts.py"


def pinned_sums():
    out = {}
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as fh:
        for line in fh:
            digest, rel = line.rstrip("\n").split("  ", 1)
            out[rel] = digest
    return out


def upstream_urls(sums):
    """{rel: URL} for every pinned file a CDN serves a page (KaTeX's dist files, each Google stylesheet by its css2
    query, each font file by its gstatic path)."""
    sys.path.insert(0, os.path.dirname(HERE))
    import bank_common as bc
    with open(os.path.join(HERE, "google", "manifest.json"), encoding="utf-8") as fh:
        by_css = {"google/" + name: bc.GOOGLE_CSS + q for q, name in json.load(fh).items()}
    urls = {}
    for rel in sums:
        if rel.startswith("katex/dist/"):
            urls[rel] = bc.KATEX_CDN + rel[len("katex/dist/"):]
        elif rel.startswith("google/css/"):
            urls[rel] = by_css[rel]
        elif rel.startswith("google/gstatic/"):
            urls[rel] = bc.GOOGLE_STATIC + rel[len("google/gstatic/"):]
    return urls


RETRIES = 4          # a file whose bytes differ is fetched again this many times (FONT-PIN-FLAKE, 27 Dec 2026)
PAUSE = 3            # seconds between those fetches


def stylesheet_diff(rel, data):
    """The first 20 lines of a unified diff of a pinned Google stylesheet against what was served, so the next odd
    answer can be explained; "" for any other file."""
    if not rel.startswith("google/css/"):
        return ""
    with open(os.path.join(HERE, rel), "rb") as fh:
        old = fh.read().decode("utf-8", "replace").splitlines()
    new = data.decode("utf-8", "replace").splitlines()
    lines = list(difflib.unified_diff(old, new, "pinned", "served", lineterm="", n=1))
    return "\n".join("      | " + ln for ln in lines[:20])


def compare(sums=None, fetch=None, sleep=time.sleep):
    """(differ, unreachable, checked, flaky): [(rel, url, why)] for a file that changed upstream or is gone (HTTP 403,
    404, 410), and for one that could not be fetched (a timeout, a refused connection, HTTP 429 or 5xx); how many
    files were looked at; and [(rel, url, why)] for a file that differed once but matched its pin on a later fetch
    (Google sometimes words a stylesheet differently; a WARN, not a failure). `sums`, `fetch` and `sleep` are
    injectable for the self-test."""
    sums = pinned_sums() if sums is None else sums
    fetch = fetch or get
    urls = upstream_urls(sums)
    differ, unreachable, flaky = [], [], []
    for rel in sorted(urls):
        try:
            data = fetch(urls[rel])
        except urllib.error.HTTPError as e:
            (differ if e.code in (403, 404, 410) else unreachable).append((rel, urls[rel], "HTTP %d" % e.code))
            continue
        except Exception as e:                      # URLError, a timeout, a reset, TLS: the network's night, not the file's
            unreachable.append((rel, urls[rel], type(e).__name__))
            continue
        if hashlib.sha256(data).hexdigest() == sums[rel]:
            continue
        shown, differed, fetches = stylesheet_diff(rel, data), 1, 1      # counted: fetches that returned bytes
        tail = ("\n" + shown) if shown else ""
        for _ in range(RETRIES):
            sleep(PAUSE)
            try:
                again = fetch(urls[rel])
            except urllib.error.HTTPError as e:
                if e.code in (403, 404, 410):               # gone on the re-fetch: as on a first fetch, a failure
                    differ.append((rel, urls[rel], "HTTP %d on a re-fetch after its bytes differed once" % e.code + tail))
                    break
                continue                                    # 429, 5xx: the network's moment, not a fetch
            except Exception:
                continue                                    # a timeout, a reset: not a fetch that returned bytes
            fetches += 1
            if hashlib.sha256(again).hexdigest() == sums[rel]:
                flaky.append((rel, urls[rel], "%d of %d fetches differed, a later one matched the pin" % (differed, fetches) + tail))
                break
            differed += 1
        else:
            if fetches == 1:                                # nothing came back to confirm it: unreachable, not changed
                unreachable.append((rel, urls[rel], "its first fetch differed and every re-fetch failed on the network" + tail))
            else:
                differ.append((rel, urls[rel], "its bytes differ from its SHA256SUMS entry on all %d fetches" % fetches + tail))
    return differ, unreachable, len(urls), flaky


def report(differ, unreachable, checked, flaky=()):
    """Print the result; the exit status: 1 when a file changed upstream, else 0 (unreachable ones are a WARN)."""
    for rel, url, why in unreachable[:20]:
        print("WARN  could not fetch %s (%s): %s" % (rel, why, url))
    if len(unreachable) > 20:
        print("WARN  ... and %d more could not be fetched" % (len(unreachable) - 20))
    for rel, url, why in flaky:
        print("WARN  scripts/fonts/%s: %s\n      upstream: %s" % (rel, why, url))
    for rel, url, why in differ:
        print("FAIL  scripts/fonts/%s: %s\n      upstream: %s" % (rel, why, url))
    if differ:
        print("FAIL  %d of %d pinned file(s) changed upstream. Refresh the copies with one command, then commit "
              "scripts/fonts/:\n      %s" % (len(differ), checked, REFRESH))
    else:
        print("OK  %d pinned file(s) compared with upstream, none changed%s" % (
            checked - len(unreachable),
            "; %d could not be fetched (WARN above, not a failure)" % len(unreachable) if unreachable else ""))
    if flaky and not differ:
        print("OK  %d file(s) differed on a fetch but matched their pin on a later one (WARN above, not a failure)" % len(flaky))
    return 1 if differ else 0


def selftest():
    """--compare's plants, no network: a fetch that returns the pinned bytes (nothing differs), a SHA256SUMS entry
    altered (caught, naming the file and the command), a file gone upstream (caught), an upstream that cannot be
    reached (a WARN, exit 0, never a failure)."""
    sums = pinned_sums()
    urls = upstream_urls(sums)
    by_url = {u: rel for rel, u in urls.items()}

    def serve(url):
        with open(os.path.join(HERE, by_url[url]), "rb") as fh:
            return fh.read()

    def down(url):
        raise urllib.error.URLError("planted: no route to host")

    def gone(url):
        raise urllib.error.HTTPError(url, 404, "Not Found", None, None)

    css_victim = next(rel for rel in sorted(urls) if rel.startswith("google/css/"))
    seen = {}

    def odd_bytes(url):
        return serve(url) + b"\n/* planted odd answer */"

    def odd_once(url):          # the first fetch of one stylesheet differs, every later one matches
        if url == urls[css_victim]:
            seen[url] = seen.get(url, 0) + 1
            if seen[url] == 1:
                return odd_bytes(url)
        return serve(url)

    def odd_always(url):
        return odd_bytes(url) if url == urls[css_victim] else serve(url)

    victim = next(rel for rel in sorted(urls) if rel.startswith("katex/dist/") and rel.endswith(".woff2"))
    altered = dict(sums)
    altered[victim] = "0" * 64
    cases = (
        ("every file as pinned: nothing differs", sums, serve, lambda d, u, n: not d and not u and n == len(urls)),
        ("planted: one SHA256SUMS entry altered", altered, serve,
         lambda d, u, n: [x[0] for x in d] == [victim] and not u),
        ("planted: a file gone upstream (404)", sums, lambda url: gone(url) if url == urls[victim] else serve(url),
         lambda d, u, n: [x[0] for x in d] == [victim] and not u),
        ("planted: upstream unreachable", sums, down, lambda d, u, n: not d and len(u) == len(urls)),
    )
    seen.clear()
    d, u, n, f = compare(sums, odd_once, sleep=lambda s: None)
    seen.clear()
    d2, u2, n2, f2 = compare(sums, odd_always, sleep=lambda s: None)
    pauses = []
    compare(sums, odd_always, sleep=pauses.append)
    def odd_then(err):          # the first fetch of one stylesheet differs, every re-fetch raises err
        def f(url):
            if url == urls[css_victim]:
                seen[url] = seen.get(url, 0) + 1
                if seen[url] == 1:
                    return odd_bytes(url)
                raise err(url)
            return serve(url)
        return f

    seen.clear()
    d3, u3, n3, f3 = compare(sums, odd_then(down), sleep=lambda s: None)
    seen.clear()
    d4, u4, n4, f4 = compare(sums, odd_then(gone), sleep=lambda s: None)
    extra = (
        ("planted: differs once, then network errors (WARN, unreachable, exit 0)",
         not d3 and not f3 and [x[0] for x in u3] == [css_victim]),
        ("planted: differs once, then 404s (FAIL naming the file)", [x[0] for x in d4] == [css_victim] and not u4),
        ("planted: differs once then matches (a flaky file, WARN)", not d and not u and [x[0] for x in f] == [css_victim]),
        ("planted: differs on every fetch (FAIL naming the file)", [x[0] for x in d2] == [css_victim] and not f2),
        ("the self-test's pauses are injected, never slept", len(pauses) == RETRIES),
    )
    failures = []
    for name, sm, fetch, want in cases:
        d, u, n, _ = compare(sm, fetch, sleep=lambda s: None)
        ok = want(d, u, n)
        print("  %-6s %s (%d differ, %d unreachable, of %d)" % ("OK" if ok else "FAILED", name, len(d), len(u), n))
        if not ok:
            failures.append(name)
    code = 0
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()) as out:
        code_altered = report(*compare(altered, serve, sleep=lambda s: None))
        code_down = report(*compare(sums, down, sleep=lambda s: None))
        seen.clear()
        code_flaky = report(*compare(sums, odd_once, sleep=lambda s: None))
        code_odd = report(*compare(sums, odd_always, sleep=lambda s: None))
    text = out.getvalue()
    flaky_text = text[text.index("WARN  scripts/fonts/" + css_victim):] if "WARN  scripts/fonts/" + css_victim in text else ""
    seen.clear()
    for name, ok in extra + (("a flaky file warns, exits 0 and prints a diff", code_flaky == 0 and "planted odd answer" in flaky_text
                                                                              and "WARN" in text),
                     ("a file that differs every time exits 1 with a diff", code_odd == 1 and "FAIL  scripts/fonts/" + css_victim in text),
                     ("an altered entry exits 1 and names the file and the refresh command",
                      code_altered == 1 and victim in text and REFRESH in text),
                     ("an unreachable upstream exits 0 with a WARN", code_down == 0 and "WARN" in text)):
        print("  %-6s %s" % ("OK" if ok else "FAILED", name))
        if not ok:
            failures.append(name)
    print("%s" % ("FAILED: " + "; ".join(failures) if failures else "OK: a changed upstream file fails naming it, an unreachable upstream only warns"))
    return 1 if failures else 0


if __name__ == "__main__" and "--selftest" in sys.argv:
    sys.exit(selftest())

if __name__ == "__main__" and "--compare" in sys.argv:
    code = report(*compare())
    if code and "--warn-only" in sys.argv:
        print("::warning::a pinned KaTeX or font file has changed upstream (see the FAIL lines above): if docs/todo.md has "
              "no ASSET-DRIFT row, add one")
    sys.exit(0 if "--warn-only" in sys.argv else code)

if __name__ == "__main__":
    print("katex: %d files" % katex())
    print("google: %d stylesheets, %d font files" % google())
    print("dejavu: %d packages" % dejavu())
    print("licences: %d files" % licences())
    print("SHA256SUMS: %d files" % sums())
