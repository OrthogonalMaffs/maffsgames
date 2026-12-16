#!/usr/bin/env python3
# ci-line: End-of-task helper (end-task.py: a squash-merged branch is removed; a branch closed and replaced by a merged PR is removed; an unmerged or unreplaced branch, an extra local commit and a dirty worktree each refuse; gh stubbed; costly ignored outputs kept before removal) | --selftest
# ci-deps: scripts/bg.py
"""Remove a finished task's worktree and local branch, only when that is safe (RULINGS-12OCT, 12 Oct 2026).

    python scripts/end-task.py <branch>        # after the PR is merged and main's run is reported
    python scripts/end-task.py --selftest

This repo squash-merges every PR, so a merged branch's tip is never an ancestor of main and `git branch -d`
refuses. This helper checks instead, then deletes. It deletes only when ALL hold:
  1. the branch's PR is MERGED (REST: gh api repos/{owner}/{repo}/pulls?head=<owner>:<branch>&state=all; no GraphQL),
     or CLOSED with a MERGED PR named as its replacement on a line of its body or a comment that has a word like
     "superseded" or "replaced" (END-TASK-CLOSED); a closed PR with no merged replacement still refuses;
  2. the local tip equals the PR's headRefOid (nothing local that was not in the PR);
  3. the branch's worktree, if it has one, is clean (git status --porcelain is empty).
Then, first, it stops what the session registered through scripts/bg.py (<worktree>/.claude/pids.json: each process
and its children, taskkill /T on Windows, the process group on POSIX) and reports any other process whose command line
holds the worktree path without killing it (contract BG-LAUNCHER). Then: git worktree remove (never --force),
git branch -D, git worktree prune. Otherwise it names the failed
condition and deletes nothing. It never touches a remote branch (GitHub deletes a merged head branch itself).

Before the worktree is removed it copies the worktree's costly ignored outputs, data/audit/ (the answer audit's raw
results, from paid API batches) and dist-packs/ (the built printable packs), to ~/maffs-kept/<YYYY-MM-DD>-<branch with
"/" as "-">/, each file at its path under the worktree, checks every copy's size, and prints "kept <n> file(s) in
<folder>" (contract END-TASK-KEEP). Why: git deletes ignored files with a worktree and the "clean" check above cannot
see them; on 29 Nov 2026 an end-task deleted the raw results of an answer-audit run that way. A copy that fails
refuses, and nothing is deleted. data/banks/ is not kept: scripts/extract-banks.py rebuilds it free.
"""
import contextlib, datetime, io, json, os, re, shutil, signal, subprocess, sys, tempfile, time


def run(args, cwd=None):
    return subprocess.run(args, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def real(p):
    return os.path.normcase(os.path.realpath(p))


# --- background processes (contract BG-LAUNCHER) --------------------------------------------------------------------
# scripts/bg.py registers a session's background servers in <worktree>/.claude/pids.json. This file runs from a copy
# in /tmp (so it cannot import bg.py); the registry format is the contract between them, and bg.py's --selftest
# runs the two together.
WIN = os.name == "nt"


def registry(wt):
    try:
        with open(os.path.join(wt, ".claude", "pids.json"), encoding="utf-8", newline="") as fh:
            data = json.load(fh)
        return data if isinstance(data, list) else []
    except (OSError, ValueError):
        return []


def create_time(pid):
    """The OS's creation time for a live pid (None if gone), in bg.py's format: identifies the process, not the number."""
    if WIN:
        ps = "$p=Get-CimInstance Win32_Process -Filter 'ProcessId=%d'; if($p){$p.CreationDate.ToUniversalTime().ToString('o')}" % pid
        r = run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps])
    else:
        try:
            r = run(["ps", "-p", str(pid), "-o", "stat=,lstart="])
            out = r.stdout.strip()
            return None if not out or out.startswith("Z") else out.split(None, 1)[-1]   # a zombie is already dead
        except (FileNotFoundError, OSError):                       # a container without procps: /proc/<pid>/stat, state then start ticks
            try:
                with open("/proc/%d/stat" % pid) as fh:
                    f = fh.read().rsplit(")", 1)[1].split()
                return None if f[0] == "Z" else f[19]
            except (OSError, IndexError):
                return None
    return r.stdout.strip() or None


def alive(pid, create=None):
    """Whether pid is running (and, given its recorded creation time, is still the same process)."""
    now = create_time(pid)
    return bool(now) and (create is None or now == create)


def kill_tree(pid):
    """Stop pid and its children: taskkill /T /F on Windows (the process is one this session registered), the process
    group on POSIX (bg.py starts each in its own session): TERM, then KILL after a grace period."""
    if WIN:
        run(["taskkill", "/PID", str(pid), "/T", "/F"])
        return
    for sig in (signal.SIGTERM, signal.SIGKILL):
        try:
            os.killpg(os.getpgid(pid), sig)
        except (ProcessLookupError, PermissionError):
            return
        for _ in range(20):
            if not alive(pid):
                return
            time.sleep(0.1)


def stop_registered(wt):
    """Stop every process registered under wt, report each, clear the registry. Returns [(pid, cmd, what happened)]."""
    done = []
    for e in registry(wt):
        pid, create = e.get("pid"), e.get("create")
        if not isinstance(pid, int):
            continue
        if not alive(pid, create):
            done.append((pid, e.get("cmd"), "already gone (or the pid was reused: left alone)"))
            continue
        kill_tree(pid)
        for _ in range(30):
            if not alive(pid, create):
                break
            time.sleep(0.1)
        done.append((pid, e.get("cmd"), "stopped" if not alive(pid, create) else "STILL RUNNING"))
    reg = os.path.join(wt, ".claude", "pids.json")
    if not any(d[2] == "STILL RUNNING" for d in done):
        try:
            os.remove(reg)
            os.rmdir(os.path.dirname(reg))                  # only if nothing else is in .claude
        except OSError:
            pass
    return done


def unregistered(wt, exclude=()):
    """[(pid, command line)] of running processes whose command line holds the worktree path and that are not registered.
    Reported only, never killed. The process list is read whole and filtered here, so this scan's own command line
    does not hold the path."""
    if WIN:
        ps = "Get-CimInstance Win32_Process | ForEach-Object { \"$($_.ProcessId)`t$($_.CommandLine)\" }"
        out = run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps]).stdout or ""
    else:
        try:
            out = run(["ps", "-eo", "pid=,args="]).stdout
        except OSError:                                   # a container without procps: read /proc directly
            rows = []
            for d in os.listdir("/proc"):
                if d.isdigit():
                    try:
                        with open("/proc/%s/cmdline" % d, "rb") as fh:
                            rows.append("%s %s" % (d, fh.read().replace(b"\x00", b" ").decode("utf-8", "replace")))
                    except OSError:
                        pass
            out = "\n".join(rows)
    needle = real(wt).replace("\\", "/").lower()
    mine = {os.getpid()} | set(exclude)
    registered = {e.get("pid") for e in registry(wt)}
    found = []
    for line in out.splitlines():
        pid_s, _, cmd = line.strip().replace("\t", " ").partition(" ")
        if not pid_s.isdigit() or not cmd:
            continue
        if int(pid_s) in mine or int(pid_s) in registered:
            continue
        if needle in cmd.replace("\\", "/").lower():
            found.append((int(pid_s), cmd.strip()[:200]))
    return found


# --- costly ignored outputs (contract END-TASK-KEEP) -----------------------------------------------------------------
# Ignored outputs that cost money or time to remake: copied out of the worktree before it is removed. data/banks/ is
# left out because extract-banks.py rebuilds it free.
KEEP = ("data/audit/", "dist-packs/")
KEEP_ROOT = os.path.join("~", "maffs-kept")


class KeepError(Exception):
    """A KEEP output could not be listed, copied or verified: .path is what failed, .reason is why."""
    def __init__(self, path, reason):
        Exception.__init__(self, "%s: %s" % (path, reason))
        self.path, self.reason = path, reason


def keep_outputs(wt, branch, keep_root=None):
    """Copy the worktree's ignored files under each KEEP entry to <keep_root>/<YYYY-MM-DD>-<branch, "/" as "-">/ (a
    folder of that name that already exists gets "-2", "-3" and so on), each file at its path under the worktree, and
    check every copy's size against its source. Returns (folder, file count, [(KEEP entry, its file count)]), or
    (None, 0, []) when there is nothing to keep (no folder is made). Raises KeepError(path, reason) otherwise."""
    r = subprocess.run(["git", "-C", wt, "ls-files", "--others", "--ignored", "--exclude-standard", "-z"], capture_output=True)
    if r.returncode != 0:
        raise KeepError(wt, "git ls-files failed: %s" % r.stderr.decode("utf-8", "replace").strip())
    paths = [q for q in r.stdout.decode("utf-8", "surrogateescape").split("\0") if q]
    found = [(k, [q for q in paths if q.startswith(k)]) for k in KEEP]
    found = [(k, qs) for k, qs in found if qs]
    if not found:
        return None, 0, []
    base = os.path.join(os.path.expanduser(keep_root or KEEP_ROOT),
                        "%s-%s" % (datetime.date.today().isoformat(), branch.replace("/", "-")))
    folder, n = base, 1
    while os.path.lexists(folder):
        n += 1
        folder = "%s-%d" % (base, n)
    try:
        os.makedirs(folder)
    except OSError as e:
        raise KeepError(folder, "%s: %s" % (type(e).__name__, e.strerror or e))
    for k, qs in found:
        for q in qs:
            src, dst = os.path.join(wt, *q.split("/")), os.path.join(folder, *q.split("/"))
            try:
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copy2(src, dst)
                a, b = os.path.getsize(src), os.path.getsize(dst)
            except OSError as e:
                raise KeepError(src, "%s: %s" % (type(e).__name__, e.strerror or e))
            if a != b:
                raise KeepError(src, "the copy %s is %d bytes, the source is %d" % (dst, b, a))
    return folder, sum(len(qs) for k, qs in found), [(k, len(qs)) for k, qs in found]


def pr_from_rest(pulls):
    """{state, headRefOid, mergeCommit} of the newest PR in a REST pulls list (state MERGED, CLOSED or OPEN), or None.
    The REST list has no `merged` flag: a PR is merged when merged_at is set."""
    if not isinstance(pulls, list) or not pulls:
        return None
    pr = max((x for x in pulls if isinstance(x, dict) and isinstance(x.get("number"), int)),
             key=lambda x: x["number"], default=None)
    if pr is None or not isinstance(pr.get("head"), dict) or not pr["head"].get("sha"):
        return None
    state = "MERGED" if pr.get("merged_at") else ("OPEN" if pr.get("state") == "open" else "CLOSED")
    return {"state": state, "headRefOid": pr["head"]["sha"], "mergeCommit": {"oid": pr.get("merge_commit_sha")}}


def gh_pr(branch, cwd=None):
    """The PR's {state, headRefOid, mergeCommit} through the REST API (`gh api`; GraphQL is refused in Claude Code
    sessions), or None if gh cannot say."""
    r = run(["gh", "api", "repos/{owner}/{repo}/pulls?head={owner}:%s&state=all&per_page=30" % branch], cwd)
    if r.returncode != 0:
        return None
    try:
        return pr_from_rest(json.loads(r.stdout))
    except ValueError:
        return None


REPLACED_WORDS = re.compile(r"supersed|replac|redone|rebuilt|carried (?:in)?to|moved to|instead", re.I)


def replacement_from(texts, own, is_merged):
    """The number of a merged PR that a closed PR's body or comments name as its replacement, or None.
    Only a line with a replacement word ("Superseded by #1068", "replaced by #12") counts, so a PR the text merely
    mentions ("built on #1064") never does. is_merged(n) says whether PR n is merged."""
    for text in texts:
        for line in str(text or "").splitlines():
            if REPLACED_WORDS.search(line):
                for m in re.findall(r"(?<![\w/])#(\d+)", line):
                    n = int(m)
                    if n != own and is_merged(n):
                        return n
    return None


def gh_merged_replacement(branch, cwd=None):
    """The merged PR that replaced the branch's closed PR, read through the REST API, or None."""
    def api(path):
        r = run(["gh", "api", path], cwd)
        try:
            return json.loads(r.stdout) if r.returncode == 0 else None
        except ValueError:
            return None
    pulls = api("repos/{owner}/{repo}/pulls?head={owner}:%s&state=all&per_page=30" % branch)
    nums = [x["number"] for x in pulls if isinstance(x, dict) and isinstance(x.get("number"), int)] if isinstance(pulls, list) else []
    if not nums:
        return None
    own = max(nums)
    pr = api("repos/{owner}/{repo}/pulls/%d" % own) or {}
    comments = api("repos/{owner}/{repo}/issues/%d/comments" % own)
    texts = [pr.get("body")] + [c.get("body") for c in (comments if isinstance(comments, list) else []) if isinstance(c, dict)]

    def is_merged(n):
        other = api("repos/{owner}/{repo}/pulls/%d" % n)
        return bool(isinstance(other, dict) and other.get("merged_at"))
    return replacement_from(texts, own, is_merged)


def worktrees(repo):
    """[(path, branch or None)] from git worktree list --porcelain; the first is the primary checkout."""
    out, cur = [], None
    for line in run(["git", "worktree", "list", "--porcelain"], repo).stdout.splitlines():
        if line.startswith("worktree "):
            cur = [line[9:], None]
            out.append(cur)
        elif line.startswith("branch ") and cur:
            cur[1] = line[7:].replace("refs/heads/", "", 1)
    return [tuple(w) for w in out]


def plan(branch, repo, gh=gh_pr, cwd=None, replaced=gh_merged_replacement):
    """(None, worktree path or None) if safe to remove, else (the failed condition, None)."""
    tip = run(["git", "rev-parse", "--verify", "-q", "refs/heads/" + branch], repo)
    if tip.returncode != 0:
        return "no local branch %s" % branch, None
    tip = tip.stdout.strip()
    pr = gh(branch)
    if not pr or "state" not in pr or "headRefOid" not in pr:
        return "gh cannot report a PR for %s (state and headRefOid)" % branch, None
    if pr["state"] == "CLOSED":                # closed unmerged: fine only if a merged PR is named as its replacement
        n = replaced(branch)
        if not n:
            return "the PR for %s is CLOSED, not MERGED, and no merged PR is named as its replacement" % branch, None
        print("the PR for %s was closed and replaced by merged PR #%d" % (branch, n))
    elif pr["state"] != "MERGED":
        return "the PR for %s is %s, not MERGED" % (branch, pr["state"]), None
    if pr["headRefOid"] != tip:
        return ("the local tip %s is not the PR's head %s: there is a local commit the PR does not have"
                % (tip[:9], pr["headRefOid"][:9])), None
    wts = worktrees(repo)
    wt = next((p for p, b in wts if b == branch), None)
    if wt:
        if real(wt) == real(wts[0][0]):
            return "%s is checked out in the primary checkout; switch it to another branch first" % branch, None
        here = real(cwd or os.getcwd())
        if here == real(wt) or here.startswith(real(wt) + os.sep):
            return "you are inside the worktree %s; run this from the primary checkout" % wt, None
        dirty = run(["git", "status", "--porcelain"], wt).stdout.strip()
        if dirty:
            return "the worktree %s is not clean:\n%s" % (wt, dirty), None
    return None, wt


def end_task(branch, repo, gh=gh_pr, cwd=None, keep_root=None, replaced=gh_merged_replacement):
    fail, wt = plan(branch, repo, gh, cwd, replaced)
    if fail:
        print("REFUSED: %s\nNothing was deleted." % fail)
        return 1
    if wt:                                     # the checks passed: stop what the session registered before removing its folder
        for pid, cmd, what in stop_registered(wt):
            print("process %s %s  %s" % (pid, what, " ".join(cmd) if isinstance(cmd, list) else cmd))
        for pid, cmd in unregistered(wt):
            print("NOT REGISTERED, NOT STOPPED: process %s holds this worktree's path: %s" % (pid, cmd))
        try:                                   # git deletes ignored files with the worktree: copy the costly ones out first
            folder, _, per = keep_outputs(wt, branch, keep_root)
        except KeepError as e:
            print("REFUSED: could not keep %s: %s\nNothing was deleted." % (e.path, e.reason))
            return 1
        for k, n in per:
            print("kept %d file(s) in %s" % (n, os.path.join(folder, *k.rstrip("/").split("/"))))
    steps = ([["git", "worktree", "remove", wt]] if wt else []) + [["git", "branch", "-D", branch], ["git", "worktree", "prune"]]
    for s in steps:
        r = run(s, repo)
        if r.returncode != 0:
            print("FAILED: %s\n%s%s" % (" ".join(s), r.stdout, r.stderr))
            return 1
        print("ok  " + " ".join(s))
    print("Removed %s%s. The remote branch is GitHub's to delete; this script never touches it." % (branch, " and its worktree" if wt else ""))
    return 0


def selftest():
    fails = []

    def check(name, ok):
        print("  %s  %s" % ("PASS" if ok else "FAIL", name))
        if not ok:
            fails.append(name)

    with tempfile.TemporaryDirectory() as td:
        repo = os.path.join(td, "repo")
        os.makedirs(repo)
        g = lambda *a, cwd=repo: run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false"] + list(a), cwd)
        g("init", "-q", "-b", "main")
        open(os.path.join(repo, "a.txt"), "w", newline='').write("a\n")
        open(os.path.join(repo, ".gitignore"), "w", newline='').write(".claude/pids.json\n.claude/bg-*.log\ndata/audit/\ndist-packs/\ndata/banks/\n")
        g("add", "."), g("commit", "-qm", "base")
        exists = lambda b: g("rev-parse", "--verify", "-q", "refs/heads/" + b).returncode == 0

        def make(branch):
            """A task branch in its own worktree with one commit; returns (worktree path, tip)."""
            wt = os.path.join(td, "wt-" + branch)
            g("worktree", "add", "-q", "-b", branch, wt, "main")
            open(os.path.join(wt, branch + ".txt"), "w", newline='').write(branch + "\n")
            g("add", ".", cwd=wt), g("commit", "-qm", branch, cwd=wt)
            return wt, g("rev-parse", branch).stdout.strip()

        stub = lambda state, oid: (lambda b: {"state": state, "headRefOid": oid, "mergeCommit": {"oid": "x"}})

        # A squash-merged branch: main gets the change as a NEW commit, so the branch is not an ancestor.
        wt, tip = make("squashed")
        g("merge", "--squash", "squashed"), g("commit", "-qm", "squash of squashed")
        check("premise: git branch -d refuses a squash-merged branch", g("branch", "-d", "squashed").returncode != 0)
        check("squash-merged, clean, tip = PR head: removed",
              end_task("squashed", repo, stub("MERGED", tip), cwd=td) == 0 and not exists("squashed") and not os.path.exists(wt))

        # A session's registered background process is stopped before its worktree is removed (contract BG-LAUNCHER).
        import importlib.util
        spec = importlib.util.spec_from_file_location("bg", os.path.join(os.path.dirname(os.path.abspath(__file__)), "bg.py"))
        bg = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(bg)
        wt, tip = make("served")
        entry = bg.start([sys.executable, "-c", "import time; time.sleep(300)"], wt)
        check("premise: the registered server is running", alive(entry["pid"], entry["create"]))
        ok = end_task("served", repo, stub("MERGED", tip), cwd=td) == 0
        check("a registered server is stopped, then the worktree and branch are removed",
              ok and not alive(entry["pid"], entry["create"]) and not exists("served") and not os.path.exists(wt))
        wt, tip = make("served-open")
        entry = bg.start([sys.executable, "-c", "import time; time.sleep(300)"], wt)
        check("a refused removal (PR not merged) leaves the server running",
              end_task("served-open", repo, stub("OPEN", tip), cwd=td) == 1 and alive(entry["pid"], entry["create"]))
        kill_tree(entry["pid"])

        # Costly ignored outputs are copied out before the worktree goes (contract END-TASK-KEEP).
        def plant(wt, rel, data):
            path = os.path.join(wt, *rel.split("/"))
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as fh:
                fh.write(data)

        def read(path):
            try:
                with open(path, "rb") as fh:
                    return fh.read()
            except OSError:
                return None

        def captured(*a, **kw):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = end_task(*a, **kw)
            print(buf.getvalue(), end="")
            return rc, buf.getvalue()

        today = datetime.date.today().isoformat()
        kr = os.path.join(td, "kept-root")
        results, pdf = b'{"id": 1}\n{"id": 2}\n', b"%PDF-1.7\n" + bytes(range(256)) * 40
        wt, tip = make("kept")
        plant(wt, "data/audit/run/results.jsonl", results), plant(wt, "dist-packs/p.pdf", pdf), plant(wt, "data/banks/x.json", b"{}\n")
        check("premise: the planted outputs are ignored, so the worktree reads clean", g("status", "--porcelain", cwd=wt).stdout.strip() == "")
        f1, n1, _ = keep_outputs(wt, "claude/a-task", os.path.join(td, "kr-direct"))
        f2, n2, _ = keep_outputs(wt, "claude/a-task", os.path.join(td, "kr-direct"))
        check("git ls-files lists the two planted KEEP files; the folder is <date>-<branch, / as ->, and a second one gets -2",
              (n1, n2) == (2, 2) and os.path.basename(f1) == today + "-claude-a-task" and os.path.basename(f2) == today + "-claude-a-task-2")
        rc, out = captured("kept", repo, stub("MERGED", tip), cwd=td, keep_root=kr)
        folder = os.path.join(kr, today + "-kept")
        check("data/audit/ and dist-packs/ are kept byte-identical, the output names the folder, then the worktree and branch are removed",
              rc == 0 and not exists("kept") and not os.path.exists(wt)
              and read(os.path.join(folder, "data", "audit", "run", "results.jsonl")) == results
              and read(os.path.join(folder, "dist-packs", "p.pdf")) == pdf
              and "kept 1 file(s) in " + os.path.join(folder, "data", "audit") in out
              and "kept 1 file(s) in " + os.path.join(folder, "dist-packs") in out)
        check("an ignored data/banks/x.json beside them is not kept", not os.path.exists(os.path.join(folder, "data", "banks")))

        wt, tip = make("keep-refused")
        plant(wt, "data/audit/run/results.jsonl", results), plant(wt, "dist-packs/p.pdf", pdf)
        blocked = os.path.join(td, "blocked")
        open(blocked, "w", newline='').write("a file where the folder should be\n")
        rc, out = captured("keep-refused", repo, stub("MERGED", tip), cwd=td, keep_root=blocked)
        check("the keep folder cannot be written: REFUSED, the worktree, its outputs and the branch still exist",
              rc == 1 and "REFUSED: could not keep " in out and "Nothing was deleted." in out and exists("keep-refused")
              and read(os.path.join(wt, "data", "audit", "run", "results.jsonl")) == results
              and read(os.path.join(wt, "dist-packs", "p.pdf")) == pdf and os.path.isfile(blocked))

        kr2 = os.path.join(td, "kept-root-2")
        wt, tip = make("banks-only")
        plant(wt, "data/banks/x.json", b"{}\n")
        rc, out = captured("banks-only", repo, stub("MERGED", tip), cwd=td, keep_root=kr2)
        check("only an ignored data/banks/x.json: removed, nothing kept",
              rc == 0 and not exists("banks-only") and not os.path.exists(wt) and "file(s) in" not in out and not os.path.exists(kr2))
        wt, tip = make("plain")
        rc, out = captured("plain", repo, stub("MERGED", tip), cwd=td, keep_root=kr2)
        check("no KEEP outputs: removed as before, nothing printed about keeping",
              rc == 0 and not exists("plain") and not os.path.exists(wt) and "file(s) in" not in out and not os.path.exists(kr2))

        wt, tip = make("open-pr")
        check("PR not merged: refuses, nothing deleted",
              end_task("open-pr", repo, stub("OPEN", tip), cwd=td) == 1 and exists("open-pr") and os.path.isdir(wt))

        wt, tip = make("closed-replaced")
        check("closed, replaced by a merged PR: cleaned up",
              end_task("closed-replaced", repo, stub("CLOSED", tip), cwd=td, replaced=lambda b: 1068) == 0
              and not exists("closed-replaced") and not os.path.exists(wt))
        wt, tip = make("closed-alone")
        check("closed, no replacement: refuses, nothing deleted",
              end_task("closed-alone", repo, stub("CLOSED", tip), cwd=td, replaced=lambda b: None) == 1
              and exists("closed-alone") and os.path.isdir(wt))
        wt, tip = make("closed-extra")
        open(os.path.join(wt, "more.txt"), "w", newline='').write("m\n")
        g("add", ".", cwd=wt), g("commit", "-qm", "local only", cwd=wt)
        check("closed and replaced but with an extra local commit: still refuses",
              end_task("closed-extra", repo, stub("CLOSED", tip), cwd=td, replaced=lambda b: 1068) == 1 and exists("closed-extra"))
        isz = lambda n: n == 1068
        check("replacement text: 'Superseded by #1068' with #1068 merged names it",
              replacement_from(["Superseded by #1068, redone from fresh origin/main."], 1066, isz) == 1068)
        check("replacement text: a merely mentioned merged PR is not a replacement",
              replacement_from(["Built on #1068, as the plan says."], 1066, isz) is None)
        check("replacement text: an unmerged or own-number replacement does not count",
              replacement_from(["replaced by #1069"], 1066, isz) is None and replacement_from(["replaced by #1068"], 1068, isz) is None)
        check("replacement text: found in a later comment; empty and None texts are fine",
              replacement_from([None, "", "nothing here", "Replaced by #1068"], 1066, isz) == 1068)

        wt, tip = make("extra")
        open(os.path.join(wt, "more.txt"), "w", newline='').write("m\n")
        g("add", ".", cwd=wt), g("commit", "-qm", "local only", cwd=wt)
        check("an extra local commit: refuses, nothing deleted",
              end_task("extra", repo, stub("MERGED", tip), cwd=td) == 1 and exists("extra") and os.path.isdir(wt))

        wt, tip = make("dirty")
        open(os.path.join(wt, "scratch.txt"), "w", newline='').write("s\n")
        check("a dirty worktree: refuses, nothing deleted",
              end_task("dirty", repo, stub("MERGED", tip), cwd=td) == 1 and exists("dirty") and os.path.isdir(wt))

        wt, tip = make("inside")
        check("run from inside the worktree: refuses",
              end_task("inside", repo, stub("MERGED", tip), cwd=wt) == 1 and exists("inside") and os.path.isdir(wt))

        check("gh cannot report: refuses", end_task("dirty", repo, lambda b: None, cwd=td) == 1 and exists("dirty"))
        sha = "a" * 40
        pr = lambda n, state, merged, s=sha: {"number": n, "state": state, "merged_at": merged, "head": {"sha": s}, "merge_commit_sha": "m" * 40}
        check("REST: a merged PR reads MERGED with its head", pr_from_rest([pr(5, "closed", "2026-10-25T00:00:00Z")]) == {"state": "MERGED", "headRefOid": sha, "mergeCommit": {"oid": "m" * 40}})
        check("REST: closed unmerged reads CLOSED", pr_from_rest([pr(5, "closed", None)])["state"] == "CLOSED")
        check("REST: open reads OPEN", pr_from_rest([pr(5, "open", None)])["state"] == "OPEN")
        check("REST: the newest PR for a branch wins", pr_from_rest([pr(5, "closed", "x"), pr(9, "open", None)])["state"] == "OPEN")
        check("REST: no PR, a malformed list or a missing head reads None",
              pr_from_rest([]) is None and pr_from_rest({"message": "Not Found"}) is None and pr_from_rest([{"number": 1, "state": "open", "head": {}}]) is None)
        check("no such branch: refuses", end_task("nope", repo, stub("MERGED", "0" * 40), cwd=td) == 1)

        g("worktree", "add", "-q", "--detach", os.path.join(td, "det"), "main")
        g("branch", "bare", "main")
        check("a merged branch with no worktree: its branch is removed",
              end_task("bare", repo, stub("MERGED", g("rev-parse", "bare").stdout.strip()), cwd=td) == 0 and not exists("bare"))
        check("the primary checkout's branch is never removed", end_task("main", repo, stub("MERGED", g("rev-parse", "main").stdout.strip()), cwd=td) == 1
              and exists("main"))
        g("worktree", "prune")
    print("selftest: %s" % ("FAILED: " + ", ".join(fails) if fails else "PASS"))
    return 1 if fails else 0


def main(argv):
    if argv == ["--selftest"]:
        return selftest()
    if len(argv) != 1 or argv[0].startswith("-"):
        print(__doc__)
        return 2
    wts = worktrees(os.getcwd())          # the first entry is the primary checkout, from any worktree
    if not wts:
        print("not in a git repository")
        return 2
    repo = wts[0][0]
    return end_task(argv[0], repo)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
