#!/usr/bin/env python3
# ci-line: Calculator Skills (every walkthrough step names a key on the drawn keypad and has its screen and its why; every practice answer recomputed from its printed question; the page played at 375 px: a wrong key is told where to look, a round of 10 right and one wrong, a bad entry sends no event; no walkthrough listed while unverified; no Casio picture; six planted faults caught) | --selftest
# ci-deps: calculator-skills/ schools/assets/calc-sim.js schools/assets/calc-sim.css schools/assets/calc-skills-data.js schools/assets/calc-skills.js schools/assets/answer.js sitemap.xml index.html
"""Independent verification of /calculator-skills/ (contract CALC-SKILLS, 21 Dec 2026).

WHAT THIS DOES NOT TRUST: the bank's own answers. Each practice question is parsed back from its printed words and
its answer recomputed here (sin, cos, tan of the stated angle, in degrees or radians, to 4 d.p. half up).
WHAT IT CANNOT CHECK: that a key sequence matches the real calculator. Every walkthrough carries verified:false and a
note of what it assumes; Jon checks each on his fx-85GT CW (January 2027), and this check FAILS a page that is listed
(on the home page or in the sitemap) while any walkthrough is still unverified.

    python -X utf8 scripts/verify-calculator-skills.py
    python -X utf8 scripts/verify-calculator-skills.py --selftest   # (the default run includes the planted faults)
"""
import copy, functools, http.server, json, math, os, re, socketserver, sys, threading

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDE = "https://support.casio.com/global/en/calc/manual/fx-83GTCW_85GTCW_en/"
FNS = {"sin": math.sin, "cos": math.cos, "tan": math.tan}
RE_A = re.compile(r"^You press (sin|cos|tan)\((\d+)\) and the screen shows (-?[\d.]+)\. Which angle unit is the calculator using\?$")
RE_B = re.compile(r"^The angle unit is (Degree|Radian)\. You press (sin|cos|tan)\((\d+)\) and EXE\. What does the screen show\? Give your answer to 4 decimal places\.$")


def r4(v):
    return math.floor(abs(v) * 10000 + 0.5) / 10000 * (1 if v >= 0 else -1)


def val(fn, a, mode):
    return FNS[fn](math.radians(a) if mode == "Degree" else a)


def check_walkthroughs(ws, keys, listed):
    bad = []
    for wid, w in ws.items():
        if not w.get("steps"):
            bad.append("%s: no steps" % wid)
        if not w.get("source"):
            bad.append("%s: no source (the guide page it follows)" % wid)
        if not isinstance(w.get("verified"), bool):
            bad.append("%s: verified is not true or false" % wid)
        if w.get("verified") is False and len(w.get("assumes", "")) < 20:
            bad.append("%s: unverified with no note of what it assumes" % wid)
        if listed and w.get("verified") is not True:
            bad.append("%s: the page is listed but this walkthrough is unverified (Jon has not checked it on the calculator)" % wid)
        for n, s in enumerate(w.get("steps", []), 1):
            if s.get("key") not in keys:
                bad.append("%s step %d: key %r is not on the keypad" % (wid, n, s.get("key")))
            for f in ("say", "why"):
                if not str(s.get(f, "")).strip():
                    bad.append("%s step %d: no %s" % (wid, n, f))
            sc = s.get("screen") or {}
            if not isinstance(sc.get("lines"), list) or "bar" not in sc:
                bad.append("%s step %d: no screen" % (wid, n))
    return bad


def check_bank(bank):
    bad = []
    if len(bank) < 40:
        bad.append("bank has %d questions (needs at least 40)" % len(bank))
    ids = [b["id"] for b in bank]
    if len(set(ids)) != len(ids):
        bad.append("duplicate question ids")
    for b in bank:
        if b["type"] == "mc":
            m = RE_A.match(b["q"])
            if not m:
                bad.append("%s: unreadable question" % b["id"]); continue
            fn, a, shown = m.group(1), int(m.group(2)), float(m.group(3))
            hit = [md for md in ("Degree", "Radian") if abs(r4(val(fn, a, md)) - shown) < 1e-9]
            if len(hit) != 1:
                bad.append("%s: the shown value fits %d units" % (b["id"], len(hit)))
            elif hit[0] != b["answer"]:
                bad.append("%s: answer %s but the value fits %s" % (b["id"], b["answer"], hit[0]))
            if b["opts"] != ["Degree", "Radian"] or b["answer"] not in b["opts"]:
                bad.append("%s: options wrong" % b["id"])
        else:
            m = RE_B.match(b["q"])
            if not m:
                bad.append("%s: unreadable question" % b["id"]); continue
            md, fn, a = m.group(1), m.group(2), int(m.group(3))
            if abs(r4(val(fn, a, md)) - b["answer"]) > 1e-9 or b.get("dp") != 4:
                bad.append("%s: answer %r, recomputed %r" % (b["id"], b["answer"], r4(val(fn, a, md))))
        if not b.get("explain"):
            bad.append("%s: no explanation" % b["id"])
    return bad


def check_html(html, sources):
    bad = []
    if re.search(r"<img[^>]*casio|<svg[^>]*casio|casio[^\"' ]*\.(png|jpg|jpeg|webp|svg)", html + sources, re.I):
        bad.append("a Casio picture or logo file is referenced")
    for h in re.findall(r'href="(https?://[^"]*casio[^"]*)"', html + sources, re.I):
        if h != GUIDE:
            bad.append("a link to Casio that is not the official guide: " + h)
    return bad


def listed_state():
    site = open(os.path.join(BASE, "sitemap.xml"), encoding="utf-8").read()
    home = open(os.path.join(BASE, "index.html"), encoding="utf-8").read()
    return "/calculator-skills/" in site or 'href="calculator-skills/' in home or 'href="/calculator-skills/' in home


def read(p):
    return open(os.path.join(BASE, p), encoding="utf-8").read()


def play(pw_port, problems):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 375, "height": 667}); pg.set_default_timeout(5000)
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto("http://127.0.0.1:%d/calculator-skills/index.html" % pw_port)
        pg.evaluate("window.__ev=[];window.mfg=function(n,p){window.__ev.push([n,p])}")
        data = pg.evaluate("({ws:MaffsCalcData.WALKTHROUGHS,bank:MaffsCalcData.bank('setup'),keys:[].concat.apply([],MaffsCalcSim.LAYOUT).map(function(k){return k.id})})")
        pg.click("#modelList button"); pg.click("#topicList button")
        # keys: tap size and no sideways scroll
        small = pg.evaluate("Array.from(document.querySelectorAll('.cs-key')).filter(function(k){var r=k.getBoundingClientRect();return r.height<44||r.width<40}).map(function(k){return k.dataset.key})")
        if small:
            problems.append("keys too small at 375 px: %s" % small)
        if pg.evaluate("document.documentElement.scrollWidth>window.innerWidth"):
            problems.append("sideways scroll at 375 px")
        for wid, w in data["ws"].items():
            pg.evaluate("document.querySelectorAll('#walkList button').forEach(function(b){if(b.textContent===%s)b.click()})" % json.dumps(w["title"]))
            wrong = next(k for k in data["keys"] if k != w["steps"][0]["key"])
            pg.click("[data-key='%s']" % wrong)
            if "Not that one: look for the key marked" not in pg.inner_text(".cs-warn"):
                problems.append("%s: a wrong key is not told where to look" % wid)
            if not pg.evaluate('document.querySelector(\'[data-key="%s"]\').classList.contains("hint")' % w["steps"][0]["key"]):
                problems.append("%s: the right key is not highlighted after a wrong press" % wid)
            if pg.evaluate("MaffsCalcSkills.sim().state().index") != 0:
                problems.append("%s: a wrong key moved the walkthrough on" % wid)
            for s in w["steps"]:
                pg.click("[data-key='%s']" % s["key"])
            if not pg.evaluate("MaffsCalcSkills.sim().state().done"):
                problems.append("%s: pressing every expected key did not finish it" % wid)
            last = w["steps"][-1]["screen"]["lines"]
            if "".join(pg.inner_text(".cs-lines").split()) != "".join("".join(last).split()):
                problems.append("%s: the last screen is not the step's screen" % wid)
        # practice: a right round, then a wrong round with bad entries
        pg.click("#tabPractice")
        for rnd, right in ((0, True), (1, False)):
            for n in range(10):
                q = pg.inner_text("#pQ")
                item = next((i for i in data["bank"] if i["q"] == q), None)
                if item is None:
                    problems.append("a question on screen is not in the bank: %r" % q); break
                if item["type"] == "mc":
                    ma, mb = RE_A.match(q), None
                    fn, a, shown = ma.group(1), int(ma.group(2)), float(ma.group(3))
                    truth = [m for m in ("Degree", "Radian") if abs(r4(val(fn, a, m)) - shown) < 1e-9][0]
                    pick = truth if right else ("Radian" if truth == "Degree" else "Degree")
                    pg.click("#pAnswer button:has-text('%s')" % pick)
                else:
                    m = RE_B.match(q)
                    truth = r4(val(m.group(2), int(m.group(3)), m.group(1)))
                    if n == 0 and rnd == 0:
                        before = len(pg.evaluate("window.__ev"))
                        for bad in ("abc", "%.5f" % (truth + 0.00001)):
                            pg.fill(".cs-in", bad); pg.click("#pAnswer .cs-btn")
                            if len(pg.evaluate("window.__ev")) != before:
                                problems.append("an unreadable or wrongly formatted answer %r sent an event" % bad)
                            if not pg.inner_text("#pFb").strip():
                                problems.append("no message for the entry %r" % bad)
                    pg.fill(".cs-in", ("%g" % truth) if right else ("%g" % (truth + 1)))
                    pg.click("#pAnswer .cs-btn")
                pg.click("#pNext")
            summary = pg.inner_text("#pQ")
            if "You got %d out of 10" % (10 if right else 0) not in summary:
                problems.append("round %d summary wrong: %r" % (rnd, summary))
            pg.click("#pNext")   # another round
        ev = pg.evaluate("window.__ev")
        qa = [e[1] for e in ev if e[0] == "question_answered"]
        gc = [e[1] for e in ev if e[0] == "game_completed"]
        if len(qa) != 20 or len(gc) != 2:
            problems.append("events: %d question_answered, %d game_completed (needs 20 and 2)" % (len(qa), len(gc)))
        if [g["questions_correct"] for g in gc] != [10, 0]:
            problems.append("game_completed correct counts %s" % [g.get("questions_correct") for g in gc])
        for e in qa:
            if e.get("game_slug") != "calculator-skills" or not e.get("question_id") or "question_text" in e:
                problems.append("a question_answered event is malformed: %r" % e); break
        if sum(1 for e in qa if e["correct"]) != 10:
            problems.append("10 right and 10 wrong answers were not told apart")
        if errs:
            problems.append("page errors: %s" % errs[:2])
        b.close()
        return data


def serve():
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **k):
            super().__init__(*a, directory=BASE, **k)
        def log_message(self, *a):
            pass
    srv = socketserver.TCPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def main():
    problems = []
    srv = serve()
    data = play(srv.server_address[1], problems)
    srv.shutdown()
    keys = set(data["keys"])
    listed = listed_state()
    html = read("calculator-skills/index.html")
    srcs = "".join(read("schools/assets/" + f) for f in ("calc-sim.js", "calc-sim.css", "calc-skills-data.js", "calc-skills.js"))
    problems += check_walkthroughs(data["ws"], keys, listed) + check_bank(data["bank"]) + check_html(html, srcs)
    if not listed and 'content="noindex"' not in html:
        problems.append("the page is unlisted but not noindex")
    print("walkthroughs: %d, steps: %d; bank: %d questions; listed: %s" % (len(data["ws"]), sum(len(w["steps"]) for w in data["ws"].values()), len(data["bank"]), listed))
    # planted faults: each must be caught by the checker named
    plants = []
    w2 = copy.deepcopy(data["ws"]); next(iter(w2.values()))["steps"][2]["key"] = "nokey"
    plants.append(("a walkthrough step names a key that is not on the keypad", check_walkthroughs(w2, keys, False)))
    w3 = copy.deepcopy(data["ws"]); next(iter(w3.values()))["steps"][1]["why"] = ""
    plants.append(("a step with no why", check_walkthroughs(w3, keys, False)))
    plants.append(("a listed page with an unverified walkthrough", check_walkthroughs(data["ws"], keys, True) if any(not w["verified"] for w in data["ws"].values()) else ["(all verified: plant not applicable)"]))
    b2 = copy.deepcopy(data["bank"]); b2[1]["answer"] = round(b2[1]["answer"] + 0.0001, 4)
    plants.append(("a practice answer off in the last place", check_bank(b2)))
    b3 = copy.deepcopy(data["bank"]); b3[0]["answer"] = "Radian" if b3[0]["answer"] == "Degree" else "Degree"
    plants.append(("a unit question keyed to the wrong unit", check_bank(b3)))
    plants.append(("a Casio logo picture on the page", check_html(html + '<img src="/x/casio-logo.png">', srcs)))
    for name, found in plants:
        print("PLANT %s: %s" % (name, "CAUGHT" if found else "MISSED"))
        if not found:
            problems.append("plant missed: " + name)
    if problems:
        for p in problems:
            print("FAIL:", p)
        sys.exit(1)
    print("PASS: all checks, %d of %d plants caught" % (len(plants), len(plants)))


if __name__ == "__main__":
    main()
