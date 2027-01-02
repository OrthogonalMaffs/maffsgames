#!/usr/bin/env python3
# ci-line: Merge guard (scripts/merge-pr.py: green Gate and green main or no merge; override only for main; recorded API fixtures) | --selftest
"""The one way either lane merges a PR (CLAUDE.md "Neither lane merges while main's last full run is red", canon §7.8.3).

    python scripts/merge-pr.py <number>                      # merge if the guard passes, else refuse (exit 1)
    python scripts/merge-pr.py <number> --wait 600           # while a check is still running, poll up to 600 s, then refuse
    python scripts/merge-pr.py <number> --override "<Jon's ruling and date>"
    python scripts/merge-pr.py <number> --watch --wait 3600  # merge, then watch main's run on the squash commit
    python scripts/merge-pr.py <number> --head <sha> ...     # judge nothing until GitHub reports <sha> as the PR's head
    python scripts/merge-pr.py <number> --await-approval --watch --wait 14400   # a Shared PR: wait for "#N approved", then merge
    python scripts/merge-pr.py --watch-main [<sha>] [--wait <s>]   # watch main's run on <sha> (default: main's newest merge)
    python scripts/merge-pr.py --selftest                    # recorded API fixtures; no network

The guard, from the GitHub REST API through `gh api` (the credentials the lanes already use):

  (a) the PR is open, and its Gate ("Gate (every job passed)") is a completed success on the PR's head commit;
  (a-conflict) a PR that conflicts with main (MERGE-RUNS-DIRECT, 2 Dec 2026): GitHub starts no pull_request workflow on
      a PR it cannot merge, so its Gate never comes (#974 waited about 45 minutes for one on 2 Dec). When the head has no
      Gate check and the PR record, read on every pass, has `mergeable` false, the guard refuses on that pass, naming
      mergeable_state, and does not wait out --wait. `mergeable` null (GitHub still computing it) is waited on as before
      and read again on the next pass. When the head has a Gate check, `mergeable` changes nothing: a Gate that ran is
      judged as (a) says. --override never waives it.
  (a')the PR head's phone-fit run (PHONE-FIT-CHANGED-GAMES, 22 Nov 2026): .github/workflows/phone-fit-full.yml runs on
      every pull request and measures the games the PR changes (all of them for a shared path, none when it changes
      neither). The newest pull_request run of it on the head commit must be a completed success, judged as the Gate
      is, by its own status and conclusion. Every push to a PR starts one, so no run on the head means not started yet:
      waited for within --wait, then refused (a head pushed before that workflow change has none: merge main in, which
      AGENTS.md asks for anyway once main has gained checks). A run that measured nothing is a success like any other.
      --override never waives it.
  (a'') the runs (a) and (a') judge tested main's newest merge (MERGE-GUARD, 27 Nov 2026). A pull_request run tests the PR
      merged onto main as main stood when the run was triggered; a PR merged to main after that is untested with this
      one. #930 merged so on 26 Nov: its Gate's run was created at 17:16:26Z, #927 (the large-screen layer) landed on
      main at 17:35:08Z, and #930 merged at 17:52:57Z on that Gate. M is main's newest merge as (b') picks it, the bot's
      skip-marker commits passed over. If M is the PR's head or an ancestor of it (compare M...head reads "ahead" or
      "identical"), main was merged in and this passes. Otherwise each judged run must have been created after M's
      committer date (GitHub's squash merge writes the merge time there): for the Gate, the check-site.yml pull_request
      run on the head whose check suite is the judged Gate check's (the run's created_at; the Gate check's own
      started_at is the END of the run, the Gate being its last job, and is never used); for phone-fit, the judged
      run's created_at. A run created at or before M's time is refused, naming M: merge main into the branch and let
      the checks re-run (AGENTS.md:58). It is red, never "not finished": --wait does not wait on it (a stale run never
      freshens), and it is judged while a run is still going. --override never waives it. A Gate check that cannot be
      tied to its run, or a compare or commit that cannot be read, is refused, never guessed. If M itself cannot be
      read, (b') refuses and this adds nothing (under --override, which waives (b'), it refuses itself). GitHub's
      "require branches to be up to date" setting is not used: the bots commit to main with a skip marker several times
      a day (daily.json, answer counts, CI timings, REGISTER, handover archives) and it would force a re-run after each.
  (b) main's check-site runs: the push run of the commit judged (b'), or its manual run on main only when it has no
      push run (MERGE-GUARD-NIGHT, 27 Dec 2026; a red or running full run beside a push run is (b'')'s to judge; a pull
      request run is not main's run): the newest completed one is a success, AND every job of that run has finished and none failed (a run can read "completed success" in the
      list while GitHub's job records are still open, so the run's own status is not trusted alone): jobs are read
      from actions/runs/<id>/jobs, all pages, latest attempt; success, skipped and neutral pass; a job queued or in
      progress means "not finished" (--wait polls for it, and --wait is the ceiling: a job record GitHub never closes
      ends in a refusal naming the job, not a hang); failure, cancelled, timed_out, action_required or anything else is
      red; no jobs at all, or a jobs call that fails, is a refusal.
      PROCESS-JAN 2 (1 Jan 2027): a run still going is not green, but it no longer holds the next merge. That merge goes
      ahead when the newest finished run behind the going one is green, every merge still going is a PR's merge commit
      whose head had a green Gate, and fewer than 3 are unjudged. A red run stops merging for everyone, also with newer
      green merges on top that landed while it was going; a green merge made after the red run finished, or a re-run that
      passes, clears it. (a'') is unchanged: a merge that touched what this PR's checks read still sends it back.

  (b') the run judged is main's newest MERGE's own (GATE-FIX, Jon 2 Nov 2026): the newest commit on main that is not a
      bot skip-marker commit (github-actions[bot]'s REGISTER, timings and answer-counts commits) must have its own
      check-site run (its push run; a manual one only when it has no push run), completed and green as above. A merge with no run is NOT green: #631's squash
      message carried a skip marker, GitHub started no run on main, and the guard went on judging the run before it.
      MERGE-GUARD-QUEUE (14 Dec 2026): LANE-FLOW lets either lane commit to docs/queue/ on main with a skip marker, so
      such a commit by a person has no run either. (b') and (a'') pass over a skip-marker commit whose files, read from
      commits/<sha>, are all under docs/queue/, or under docs/ and named by no check's dependencies (scripts/ci-deps.py's
      map, PROCESS-JAN 1); a commit that touches any other path, one whose files cannot be read or
      are cut off, and a person's skip-marker commit anywhere else are judged as before (no run: refused).
  (b'') the nightly (CI-SPEED, 15 Dec 2026, Amendment 1): a push to main now checks only what it changed, so the full run is
      the nightly (the 01:47 UTC schedule, and optionally a workflow_dispatch on main from Project Claude's scheduled task; each counts the
      same). Refused while main's newest COMPLETED full run is failure, cancelled or timed out and no newer one passed,
      naming its failed jobs; a newer green full run clears it (it is then the newest). The full runs are those the filtered
      listing shows plus the manual runs on main's newest merge, read directly (MERGE-GUARD-NIGHT: the listing can lag,
      and (b) no longer judges a manual run that has a push run beside it). A full run being re-run (attempt 2,
      not finished) is waited on. The one start-up rerun applies to it as to a PR's run. If no full run has completed in the
      last 36 hours (or ever) it prints "warning: ..." naming the newest, and merges. --override waives it with (b).
  (c) the squash message it builds has GitHub's skip markers disarmed (GATE-FIX): the PR's title and body become the
      commit's title and message, and a body that quotes "[skip ci]" (#631's did) would stop main's run. Each bracketed
      marker keeps its words in round brackets; "skip-checks: true" loses its colon.

Where the runs are found (MERGE-RUNS-DIRECT, 2 Dec 2026) changes none of the rules above. Every run lookup ((a')'s
phone-fit run, (a'')'s Gate run and phone-fit run, (b)'s and the watch's main runs) goes through runs_on(): the commit's
own check runs (commits/<sha>/check-runs, every page, filter=all), the run id in each GitHub Actions check run's
details_url (/actions/runs/<id>/), and each distinct run's own record (actions/runs/<id>), kept when its path is the
workflow's file, its head_sha the commit and its event one asked for. GitHub writes both as the runs happen; the
filtered workflow-run listing read before lagged by up to two hours on 2 Dec 2026 (#972's heads 535925b and a52992f). A
run that has created no check run yet is not seen, as a run not yet listed was not: "not finished", never green. If an
Actions check run's details_url carries no run id, that one lookup reads the workflow-run listing as before and says so
on stderr. (b) reads the runs on main's newest merge as (b') picks it, the watch the runs on the commit it watches.

The one rerun (CI-IMAGE, 14 Dec 2026): when the run being waited on (a PR's Gate or phone-fit run, or main's run after a merge) ends
red and EVERY failed or cancelled job (the Gate and "Every mode passed" aside) died in "Set up job", "Initialize containers" or the
pinned pip install (the first step of the job that did not succeed is one of them, so no check step started), or in "Run
actions/checkout@v4" when that step was CANCELLED (CHECKOUT-STALL, 27 Dec 2026: a hung checkout stopped at the job limit; a
checkout that FAILED can be the PR's own doing and stays red), or in the checkout's second try when the job's log says it
timed out (GATE-CHECKOUT-TIMEOUT, 29 Dec 2026), and the run is on
run_attempt 1, the failed jobs are re-run once (POST actions/runs/<id>/rerun-failed-jobs), "flake: re-ran <jobs> on run <id> (died in
<step>)" is printed, and the wait goes on. The same when the first step that did not succeed is an artifact upload ("Save this group's
timings", "Upload the full report", FLAKE-UPLOAD): every step before it, the checks included, passed. Any other failure, or a second start-up failure, is red as before. A refused request (403, the
home lane's token) prints "needs Jon: click Re-run failed jobs on run <id>" and stays red. Rerunner and startup_failure() hold it.

--override "<ruling>" waives (b) and only (b): it writes the ruling, with the run and any unfinished or red jobs it
overrode, as a comment on the
PR first, then merges. An empty ruling is refused. (a), (a') and (a'') are never waived. The merge is a squash pinned to the head
commit that (a) judged, so a later push cannot ride in on an earlier green. GitHub deletes the head branch itself
(canon §7.8.2). On success it prints main's head and the run it judged. end-task.py runs after, unchanged.

The watch (CLOUD-LEAN, Jon, 3 Nov 2026) is additive and changes nothing above. --watch-main [<sha>] waits up to --wait
seconds for main's check-site run (push or manual) on that commit to finish, read and judged as (b) reads and judges a
run, and prints ONE line, exit 0 for GREEN and 1 for anything else. With no <sha> it watches main's newest merge as
(b') picks it (newest_merge(): the bot's skip-marker commits have no run and are passed over, and so is a person's
skip-marker commit that touches only docs/queue/, MERGE-GUARD-QUEUE):

    main <sha7> run <id>: GREEN
    main <sha7> run <id>: RED: <failed job names>
    main <sha7>: NOT FINISHED after <n>s
    main <sha7>: NO RUN FOUND

A run or job still going, or one that cannot be read yet, is NOT FINISHED, never green; a red run is never waited out; a
commit with no run is waited for (a new merge's run takes seconds to register), then NO RUN FOUND. A merge given --watch
runs the same watch on its squash commit, prints its line last and exits with its status.

GitHub's timing (MERGE-PR-ROBUST, 17 Nov 2026) changes none of the rules above; it stops a lane being refused by GitHub
rather than by a red Gate or red main:

  Retries. A read (GET) that fails with an HTTP 5xx, gh's "Server Error" or a connection reset is tried 4 times in all,
      5, 15 and 45 s apart (RETRY_BACKOFF_S), then raised as Transient, naming the status. A 4xx is never retried. A PUT
      or POST is never re-sent (a 502 on the merge PUT can come back after GitHub merged): it is refused, saying so. A
      jobs page that still fails is asked for at 25, then 13 a page (JOBS_SIZES), and paging goes on at that size.
      The guard counts a Transient as not finished: it waits within --wait ("waiting: GitHub <status> reading <what>"),
      and refuses, naming it, when --wait runs out. A Transient is never judged red or green.
  --head SHA. The commit expected at the PR's head. Until GitHub reports it nothing is judged (a stale head's Gate, red
      or green, never counts): the guard waits within --wait ("waiting: PR head <old7> has not caught up with <new7>"),
      then refuses. Without --head, when this checkout's branch is the PR's head branch, its `git rev-parse HEAD` is the
      expected head, said in the first log line; on any other branch nothing is expected, as before.
  Registration grace. After a merge with --watch, the watch waits at least REGISTER_GRACE_S (180 s) for main's run on
      the squash commit to register, whatever --wait is; NO RUN FOUND only after both. Once the run exists, --wait alone
      bounds the wait for it to finish. --watch-main has no grace.
"""
import argparse
import base64
import calendar
import json
import os
import re
import subprocess
import sys
import time

GATE = "Gate (every job passed)"
WORKFLOW = "check-site.yml"
PHONE_FIT = "phone-fit-full.yml"     # (a'): its pull_request run on the PR's head
MAIN_EVENTS = ("push", "workflow_dispatch")
POLL_S = 30
JOB_OK = ("success", "skipped", "neutral")
BOT = "github-actions[bot]"
# GitHub's skip markers (docs: "Skipping workflow runs"), matched loosely: case and inner spacing ignored.
SKIP_BRACKETS = re.compile(r"\[\s*(skip\s+ci|ci\s+skip|no\s+ci|skip\s+actions|actions\s+skip)\s*\]", re.I)
SKIP_CHECKS = re.compile(r"(skip-checks)\s*:\s*(true)", re.I)


def has_skip_marker(text):
    return bool(SKIP_BRACKETS.search(text or "") or SKIP_CHECKS.search(text or ""))


def disarm(text):
    """The text with every GitHub skip marker made inert, its words kept: "[skip ci]" -> "(skip ci)",
    "skip-checks: true" -> "skip-checks true"."""
    text = SKIP_BRACKETS.sub(lambda m: "(%s)" % m.group(1), text or "")
    return SKIP_CHECKS.sub(lambda m: "%s %s" % (m.group(1), m.group(2)), text)


class Refused(Exception):
    pass


class Transient(Refused):
    """GitHub failed in a way that says nothing about the PR or main: an HTTP 5xx, gh's "Server Error", a connection
    reset, a malformed (cut-off) reply. A Refused, so every caller that stops on Refused still stops; the guard alone
    treats it as "not finished"."""
    def __init__(self, msg, status="", what=""):
        Refused.__init__(self, msg)
        self.status, self.what = status, what


# MERGE-PR-ROBUST (17 Nov 2026): a read (GET) that fails transiently is tried 4 times in all, these seconds apart.
# PUT and POST are never re-sent: a 502 on the merge PUT can come back after GitHub has merged.
# MERGE-PR-JSON (8 Dec 2026): a reply that is not JSON (gh exits 0 with a cut-off body) is transient too (parse_reply()).
RETRY_BACKOFF_S = (5, 15, 45)
_HTTP4 = re.compile(r"HTTP 4\d\d")
_HTTP5 = re.compile(r"HTTP (5\d\d)")
_TRANSIENT = re.compile(r"server error|connection reset", re.I)


def classify(method, path, text):
    """-> the exception for a failed gh call: Transient for a 5xx/Server Error/connection reset, else Refused.
    A 4xx is never transient."""
    text = (text or "").strip()[:300]
    msg = "gh api %s %s failed: %s" % (method, path, text)
    if _HTTP4.search(text):
        return Refused(msg)
    m5, mt = _HTTP5.search(text), _TRANSIENT.search(text)
    if not (m5 or mt):
        return Refused(msg)
    return Transient(msg, ("HTTP " + m5.group(1)) if m5 else mt.group(0).lower(), "%s %s" % (method, path))


def parse_reply(method, path, text):
    """-> the parsed JSON of a successful gh call's stdout; {} for an empty reply. A reply that does not parse is
    Transient, status "malformed reply": it says nothing about the PR or main."""
    if not (text or "").strip():
        return {}
    try:
        return json.loads(text)
    except ValueError:
        raise Transient("gh api %s %s gave a malformed reply: %s" % (method, path, text.strip()[:300]),
                        "malformed reply", "%s %s" % (method, path))


def gh_raw(method, path, **fields):
    """One `gh api` call, no retry. Raises Transient or Refused (classify()), or Transient for a malformed reply
    (parse_reply())."""
    cmd = ["gh", "api", "-X", method, path]
    for k, v in fields.items():
        cmd += ["-f", "%s=%s" % (k, v)]
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if p.returncode != 0:
        raise classify(method, path, p.stderr or p.stdout)
    return parse_reply(method, path, p.stdout)


def with_retry(call, sleep=time.sleep, log=None):
    """`call` with GETs retried on Transient (RETRY_BACKOFF_S between tries). After the last try, Transient again, its
    message naming the status and the attempts. A Transient on a PUT or POST is not retried and becomes a plain
    Refused, so nothing downstream waits on it or sends it again."""
    def api(method, path, **fields):
        attempt = 0
        while True:
            try:
                return call(method, path, **fields)
            except Transient as e:
                if method != "GET":
                    raise Refused("%s (not retried: a %s is never re-sent; check the PR on GitHub before running again)"
                                  % (e, method))
                if attempt >= len(RETRY_BACKOFF_S):
                    raise Transient("GitHub %s reading %s after %d attempts: %s" % (e.status, path, attempt + 1, e),
                                    e.status, path)
                if log:
                    log("retrying in %ds: GitHub %s reading %s" % (RETRY_BACKOFF_S[attempt], e.status, path))
                sleep(RETRY_BACKOFF_S[attempt])
                attempt += 1
    return api


gh_api = with_retry(gh_raw)


R = "repos/{owner}/{repo}"   # gh fills these from the current checkout

RUN_ID = re.compile(r"/actions/runs/(\d+)(?:[/?#]|$)")


def _stderr(msg):
    print(msg, file=sys.stderr)


def _same_sha(run, sha):
    return (run.get("head_sha") or "").lower().startswith(sha.lower())


def runs_on(api, sha, workflow, events, listing, say=None, on_sha=_same_sha):
    """(MERGE-RUNS-DIRECT) The runs of `workflow` (a file in .github/workflows/) on commit `sha` whose event is in `events`,
    found where GitHub writes them as they happen: the commit's check runs (every page, filter=all), the run id in each
    GitHub Actions check run's details_url, and each distinct run's own record, kept when its path is the workflow's file,
    its head_sha `sha` and its event in `events`. A run with no check run yet is not seen. If an Actions check run's
    details_url carries no run id, this one lookup reads `listing` (the workflow-run listing read before) instead, keeping
    the runs on `sha` whose event is in `events`, and says so through `say` (default: stderr). `on_sha` is the head_sha
    test (a short sha matches as a prefix); the selftest plants a fault through it."""
    checks, page, total = [], 1, None
    while page <= 50:
        d = api("GET", "%s/commits/%s/check-runs?per_page=100&filter=all&page=%d" % (R, sha, page))
        got = d.get("check_runs", [])
        checks += got
        total = d.get("total_count", len(checks)) if total is None else total
        if not got or len(checks) >= total:
            break
        page += 1
    ids, blind = [], []
    for c in checks:
        if ((c.get("app") or {}).get("slug") or "github-actions") != "github-actions":
            continue   # another app's check run has no workflow run behind it
        m = RUN_ID.search(c.get("details_url") or "")
        if not m:
            blind.append(c)
        elif int(m.group(1)) not in ids:
            ids.append(int(m.group(1)))
    if blind:
        (say or _stderr)("note: check run %s (%r) on %s carries no run id in its details_url (%r); %s's runs on it are read "
                         "from the workflow-run listing for this lookup" % (blind[0].get("id"), blind[0].get("name"),
                                                                             sha[:7], blind[0].get("details_url"), workflow))
        d = api("GET", listing)
        return [r for r in d.get("workflow_runs", []) if on_sha(r, sha) and r.get("event") in events]
    path, runs = ".github/workflows/" + workflow, []
    for i in ids:
        r = api("GET", "%s/actions/runs/%d" % (R, i))
        if (r.get("path") or "").split("@", 1)[0] == path and on_sha(r, sha) and r.get("event") in events:
            runs.append(r)
    return runs


def check_conflict(number, pr, ok_a, why_a):
    """(a-conflict) -> the refusal, or None. Only when the head has no Gate check: a PR GitHub reports as unmergeable
    (`mergeable` false) gets no pull_request workflow, so its Gate will never come. `mergeable` null (still being
    computed) is None here: the guard waits on and reads the PR again next pass. A Gate that ran is (a)'s to judge."""
    if ok_a or ("no %r check on head" % GATE) not in why_a or pr.get("mergeable") is not False:
        return None
    return ("PR #%d conflicts with main (mergeable_state %s): GitHub runs no pull_request workflows on a PR it cannot merge. "
            "Merge origin/main into the branch, keep both sides, push, and run merge-pr.py again."
            % (number, pr.get("mergeable_state")))


def check_gate(api, pr):
    """(a) -> (ok, why). The Gate on the head commit; the newest Gate check wins (a rerun replaces a failure)."""
    sha = pr["head"]["sha"]
    runs = api("GET", "%s/commits/%s/check-runs?per_page=100" % (R, sha)).get("check_runs", [])
    gates = sorted((c for c in runs if c["name"] == GATE), key=lambda c: c["id"])
    if not gates:
        return False, "no %r check on head %s yet" % (GATE, sha[:7])
    g = gates[-1]
    if g["status"] != "completed":
        return False, "the Gate on head %s is %s, not finished" % (sha[:7], g["status"])
    if g["conclusion"] != "success":
        return False, "the Gate on head %s is %s" % (sha[:7], g["conclusion"])
    return True, "Gate green on head %s" % sha[:7]


def check_phone_fit(api, pr):
    """(a') -> (ok, why). The newest pull_request run of phone-fit-full.yml on the head commit, judged as the Gate is: by
    its own status and conclusion. No run yet is "not finished" (every PR push starts one), never green."""
    sha = pr["head"]["sha"]
    found = runs_on(api, sha, PHONE_FIT, ("pull_request",),
                    "%s/actions/workflows/%s/runs?event=pull_request&head_sha=%s&per_page=20" % (R, PHONE_FIT, sha))
    runs = sorted((r for r in found if r.get("head_sha") == sha and r.get("event") == "pull_request"), key=lambda r: r["id"])
    if not runs:
        return False, ("no phone-fit run on head %s yet, not finished (every push to a PR starts one; a head pushed before "
                       "PHONE-FIT-CHANGED-GAMES has none: merge main into the branch)" % sha[:7])
    r = runs[-1]
    if r["status"] != "completed":
        return False, "phone-fit run %s on head %s is %s, not finished" % (r["id"], sha[:7], r["status"])
    if r["conclusion"] != "success":
        return False, "phone-fit run %s on head %s is %s" % (r["id"], sha[:7], r["conclusion"])
    return True, "phone-fit run %s green on head %s" % (r["id"], sha[:7])


def main_runs(api, sha):
    """main's check-site runs (push or manual) on commit `sha`, newest first (MERGE-RUNS-DIRECT: found by runs_on())."""
    found = runs_on(api, sha, WORKFLOW, MAIN_EVENTS, "%s/actions/workflows/%s/runs?per_page=50" % (R, WORKFLOW))
    runs = [r for r in found if r["event"] in MAIN_EVENTS and r["head_branch"] == "main"]
    return sorted(runs, key=lambda r: r["created_at"], reverse=True)


JOBS_PER_PAGE = 50   # GitHub answered 502 at 100 a page for a re-run main run of 71 jobs, every time (27 Oct 2026); 50 read it.
# 16-17 Nov 2026: 502 again at 50 a page on a re-run main run of 92 jobs (43961875130), three merge-pr.py runs on #805, while
# the same request by hand answered 8 of 8. So a page that still fails after gh_api's retries is asked for at half the size.
JOBS_SIZES = (JOBS_PER_PAGE, 25, 13)   # never lower than 13 (contract MERGE-PR-ROBUST)


def run_jobs(api, run_id, sizes=JOBS_SIZES):
    """Every job of the run's latest attempt, all pages. A page that fails with Transient is asked for again at the next
    smaller size in `sizes`, and paging goes on at that size; Transient at the smallest size, or any Refused, is raised."""
    jobs, page, total, i = [], 1, None, 0
    while page <= 200:
        per = sizes[i]
        try:
            d = api("GET", "%s/actions/runs/%s/jobs?per_page=%d&page=%d" % (R, run_id, per, page))
        except Transient:
            if i + 1 >= len(sizes):
                raise
            i += 1
            # go on from the same job at the smaller size; if that offset is not a whole page of it, start again
            if len(jobs) % sizes[i] == 0:
                page = len(jobs) // sizes[i] + 1
            else:
                jobs, page = [], 1
            continue
        got = d.get("jobs", [])
        jobs += got
        total = d.get("total_count", len(jobs)) if total is None else total
        if not got or len(jobs) >= total:
            break
        page += 1
    return jobs


def _named(jobs):
    names = ["%s (%s)" % (j["name"], j["status"] if j["status"] != "completed" else j["conclusion"]) for j in jobs]
    return ", ".join(names[:5]) + (" and %d more" % (len(names) - 5) if len(names) > 5 else "")


QUEUE_DIR = "docs/queue/"


_DOCS_READ = None


def unread_doc(path, deps=None):
    """True for a path a skip-marker commit may touch and still need no run of its own (PROCESS-JAN 1): under docs/queue/,
    or under docs/ and named by no check's dependencies (scripts/ci-deps.py's map; this script's own literals are not a
    read of the file). Anything that cannot be worked out is False."""
    global _DOCS_READ
    if path.startswith(QUEUE_DIR):
        return True
    if not path.startswith("docs/"):
        return False
    try:
        deps = ci_deps() if deps is None else deps
        if _DOCS_READ is None:
            _DOCS_READ = set()
            for script, info in deps.dependency_map().items():
                if not script.endswith("/merge-pr.py"):
                    _DOCS_READ |= set(info["deps"])
        return not deps.in_deps(path, _DOCS_READ)
    except Exception:   # never passed over on a guess
        return False


def queue_only(api, sha):
    """True when commits/<sha> lists its files and every one is one unread_doc() allows (MERGE-GUARD-QUEUE, widened by
    PROCESS-JAN 1). Unreadable, no files listed, a list GitHub cut off (it lists 300 at most) or any other path is False:
    never passed over on a guess. A Transient read is raised, for the guard to wait on."""
    try:
        files = api("GET", "%s/commits/%s" % (R, sha)).get("files")
    except Transient:
        raise
    except Refused:
        return False
    if not isinstance(files, list) or not files or len(files) >= 300:
        return False
    return all(unread_doc(str(f.get("filename") or "")) and
               (not f.get("previous_filename") or unread_doc(str(f["previous_filename"]))) for f in files)


def merges(api, queue=True):
    """(commits, why): main's last 50 commits, newest first, without the skip-marker commits that have no run to judge;
    (None, why) if they cannot be read. Passed over: a bot's skip-marker commit (REGISTER, timings, answer counts), and a
    person's that touches only docs no check reads (queue_only()). `queue=False` is the planted fault: the bots only."""
    try:
        commits = api("GET", "%s/commits?sha=main&per_page=50" % R)
    except Transient:
        raise   # not "unreadable, so red": the guard waits on it (MERGE-PR-ROBUST)
    except Refused as e:
        return None, "main's commits could not be read (%s)" % e
    return (c for c in (commits if isinstance(commits, list) else [])
            if not _passed_over(api, c, queue)), None


def _passed_over(api, c, queue):
    if not has_skip_marker((c.get("commit") or {}).get("message")):
        return False
    login = (c.get("author") or {}).get("login") or ""
    name = ((c.get("commit") or {}).get("author") or {}).get("name") or ""
    return BOT in (login, name) or (queue and queue_only(api, c["sha"]))


def newest_merge(api, runs=None, queue=True):
    """(sha, why): the newest of merges(), or (None, why)."""
    found, why = merges(api, queue)
    if found is None:
        return None, why
    for c in found:
        return c["sha"], None
    return None, "no commit on main in the last 50 that is not a bot skip-marker commit"


def _committed(c):
    return _when(((c.get("commit") or {}).get("committer") or {}).get("date"))


def judge_run(api, r, jobs_of=run_jobs):
    """("green"|"going"|"red", why) for one of main's check-site runs: the run AND every job."""
    if r["status"] != "completed":
        return "going", "main's run %s (%s, %s) is %s, not finished" % (r["id"], r["event"], r["head_sha"][:7], r["status"])
    if r["conclusion"] != "success":
        return "red", "main's last full run %s (%s, %s, finished %s) is %s" % (
            r["id"], r["event"], r["head_sha"][:7], r["updated_at"], r["conclusion"])
    try:
        jobs = jobs_of(api, r["id"])
    except Transient:
        raise
    except Refused as e:
        return "red", "main's run %s reads success but its jobs could not be read (%s)" % (r["id"], e)
    if not jobs:
        return "red", "main's run %s reads success but lists no jobs" % r["id"]
    open_ = [j for j in jobs if j["status"] != "completed"]
    if open_:
        return "red", ("main's run %s reads completed but %d of %d jobs are not finished: %s "
                       "(GitHub can leave a job record open; --wait ends the wait, then rerun or --override)"
                       % (r["id"], len(open_), len(jobs), _named(open_)))
    bad = [j for j in jobs if j["conclusion"] not in JOB_OK]
    if bad:
        return "red", "main's run %s reads success but %d of %d jobs did not pass: %s" % (
            r["id"], len(bad), len(jobs), _named(bad))
    return "green", "main's last full run %s is green: %d jobs, all finished, none failed (%s, finished %s)" % (
        r["id"], len(jobs), r["head_sha"][:7], r["updated_at"])


def merged_green(api, sha):
    """True when `sha` on main is a PR's merge commit and that PR's head has a green Gate (PROCESS-JAN 2)."""
    try:
        prs = api("GET", "%s/commits/%s/pulls" % (R, sha))
        own = [p for p in prs if p.get("merge_commit_sha") == sha and p.get("merged_at")]
        return bool(own) and check_gate(api, own[0])[0]
    except Transient:
        raise
    except Refused:
        return False


MAX_UNJUDGED = 3        # merges on main without a finished run, the one being made included (PROCESS-JAN 2)
LOOK_BACK_S = 3 * 3600  # how far behind the newest merge a red run is still looked for
LOOK_BACK_N = 10


def check_main(api, merge_of=newest_merge, jobs_of=run_jobs, push_first=True, older=True, gate_of=merged_green,
               clears_after_red=True):
    """(b) -> (ok, why, run). Never guesses. Each merge is judged by its push run, and by a manual run only when it has
    none (MERGE-GUARD-NIGHT: a red nightly on the same commit is check_nightly()'s, which a newer green full run clears).

    PROCESS-JAN 2: a run still going no longer holds the next merge. It passes when the newest finished run behind it is
    green, every merge still going was a PR merged on its own green Gate, and no more than MAX_UNJUDGED merges would then
    be unjudged. A red run stops merging for everyone, also when newer merges that landed while it was going are green:
    only a green merge made after the red run finished clears it. With nothing finished and green to stand on, a going run
    is "not finished", as before. check_fresh() is unchanged.
    A Transient read is raised, not judged: the guard counts it as not finished. Planted faults: push_first=False,
    older=False (only the newest merge judged, a going one allowed), gate_of always True, clears_after_red=False."""
    sha, why = merge_of(api)
    if sha is None:
        return False, why, None
    found, why = merges(api)
    if found is None:
        return False, why, None
    going, seen, green, newest_at = [], [], [], None
    first = {"sha": sha}
    for c in found:              # from merge_of's commit back
        if first and c["sha"] != sha:
            continue
        first = None
        own = main_runs(api, c["sha"])   # MERGE-RUNS-DIRECT: the runs on that merge, from its check runs
        at = _committed(c)
        if not seen:
            newest_at = at
            if not own:
                return False, ("main's newest merge %s has no check-site run of its own (push or manual): not green. A skip "
                               "marker in its message stops the push run, and a run started by hand goes on main's head only. "
                               "Push an unmarked commit to main that touches a file outside docs/queue/ (a handover line): "
                               "its push run is then the one judged" % sha[:7]), None
        seen.append(c)
        if push_first:
            own = [r for r in own if r["event"] == "push"] or own
        if own:
            going_runs = [r for r in own if r["status"] != "completed"]
            r = going_runs[0] if going_runs else own[0]
            state, said = judge_run(api, r, jobs_of)
            if state == "going":
                going.append((c, r, said))
            elif state == "red":
                cleared = any(g_at is not None and _when(r.get("updated_at")) is not None
                              and (g_at > _when(r["updated_at"]) or not clears_after_red) for g_at in green)
                if not cleared:
                    since = [x["sha"][:7] for x in seen]
                    if len(since) > 1:
                        said += "; merges on main since the last green run: %s" % ", ".join(since)
                    return False, said, r
            else:
                green.append(at)
                if len(green) == 1:          # the newest green one is the run named; older ones only clear earlier reds
                    ok_why, ok_run = said, r
        if green and (not older or at is None or newest_at is None or newest_at - at > LOOK_BACK_S):
            break
        if len(seen) >= LOOK_BACK_N:
            break
    if not seen:
        return False, "main's newest merge %s is not among main's last 50 commits" % sha[:7], None
    if not going:
        if not green:
            return False, "no check-site run on main's newest %d merge(s) could be judged" % len(seen), None
        return True, ok_why, ok_run
    c, r, said = going[0]
    if not green:
        return False, said, r
    if len(going) >= MAX_UNJUDGED:
        return False, "%s; %d merges on main are not finished, and no more than %d may be" % (
            said, len(going), MAX_UNJUDGED), r
    for x, xr, xsaid in going:
        if not gate_of(api, x["sha"]):
            return False, "%s, and %s was not merged from a PR with a green Gate" % (xsaid, x["sha"][:7]), xr
    return True, "%s; %d newer merge(s) still running, each merged on a green Gate (%s)" % (
        ok_why, len(going), ", ".join(x["sha"][:7] for x, _, _ in going)), ok_run


def full_runs(api, event):
    """main's check-site runs of one `event` ("schedule" or "workflow_dispatch"), newest first (CI-SPEED)."""
    d = api("GET", "%s/actions/workflows/%s/runs?branch=main&event=%s&per_page=10" % (R, WORKFLOW, event))
    runs = [r for r in d.get("workflow_runs", []) if r.get("event") == event and r.get("head_branch") == "main"]
    return sorted(runs, key=lambda r: _when(r.get("created_at")) or 0, reverse=True)


def check_nightly(api, jobs_of=run_jobs, now=None, direct=True):
    """(b'') -> (ok, why, run). CI-SPEED, 15 Dec 2026 (Amendment 1): a push to main now checks only what it changed, so the
    nightly full run is what catches the rest (started at 01:47 UK by Project Claude's scheduled task, a workflow_dispatch on
    main; a schedule run counts the same), and a red one must not be missed. Refused while main's newest COMPLETED full
    check-site run (workflow_dispatch or schedule) failed (failure, cancelled or timed out): a newer green full run is then the
    newest, so it clears it. A full run being re-run (attempt 2 not finished) is waited on. Green: passes. If no full run has
    completed in the last 36 hours (or ever), it passes and `why` starts "warning:", for the guard to print. A Transient read
    is raised, not judged. `run` is the red run, for the guard's one start-up rerun. The manual runs on main's newest
    merge are read through its check runs as well as the listing, which can lag by hours (MERGE-GUARD-NIGHT);
    direct=False is the planted fault: the listing alone."""
    now = time.time() if now is None else now
    full = full_runs(api, "schedule") + full_runs(api, "workflow_dispatch")
    merge = newest_merge(api)[0] if direct else None
    if merge:
        own = {r["id"]: r for r in main_runs(api, merge) if r["event"] == "workflow_dispatch"}
        full = list(own.values()) + [r for r in full if r["id"] not in own]   # the run's own record beats the listing's
    full = sorted(full, key=lambda r: _when(r.get("created_at")) or 0, reverse=True)
    if full and full[0].get("status") != "completed" and int(full[0].get("run_attempt") or 1) > 1:
        return False, "main's full run %s is being re-run (attempt %s), not finished" % (full[0]["id"], full[0].get("run_attempt")), None
    done = [r for r in full if r.get("status") == "completed"]
    if not done:
        return True, "warning: no full check-site run on main has completed (the nightly full run is started at 01:47 UK)", None
    n = done[0]
    if n.get("conclusion") not in RED_RUN:
        age = now - (_when(n.get("updated_at")) or _when(n.get("created_at")) or 0)
        if age > 36 * 3600:
            return True, ("warning: no full check-site run on main has completed in the last 36 hours; the newest, %s (%s), ended %s"
                          % (n["id"], n.get("conclusion"), n.get("updated_at") or n.get("created_at"))), None
        return True, "main's newest full run %s is %s" % (n["id"], n.get("conclusion")), None
    try:
        failed = [j["name"] for j in jobs_of(api, n["id"]) if j.get("status") == "completed" and j.get("conclusion") not in JOB_OK]
        what = ", ".join(failed[:8]) + (" and %d more" % (len(failed) - 8) if len(failed) > 8 else "") if failed else "no failed job listed"
    except Transient:
        raise
    except Refused as e:
        what = "its jobs could not be read (%s)" % e
    return False, ("main's newest full run %s (%s, %s, finished %s) is %s, and no newer full run on main has passed: %s. Fix it, "
                   "then start a full run by hand (workflow_dispatch on main)" % (
                       n["id"], n["head_sha"][:7], n.get("event"), n.get("updated_at"), n["conclusion"], what)), n


def _when(stamp):
    """GitHub's UTC time ("2026-11-26T17:35:08Z") in seconds, or None if it is not one."""
    try:
        return calendar.timegm(time.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ"))
    except (TypeError, ValueError):
        return None


def _iso(seconds):
    """_when()'s inverse: seconds since the epoch as GitHub's UTC stamp."""
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(seconds))


def in_branch(api, base, head):
    """True if commit `base` is `head` or an ancestor of it: compare base...head reads "ahead" or "identical"."""
    if base == head:
        return True
    st = api("GET", "%s/compare/%s...%s?per_page=1" % (R, base, head)).get("status")
    if st not in ("ahead", "identical", "behind", "diverged"):
        raise Refused("compare %s...%s gave status %r" % (base[:7], head[:7], st))
    return st in ("ahead", "identical")


def gate_run_created(api, sha, gate):
    """(run id, created_at) of the check-site.yml pull_request run on `sha` that the Gate check `gate` belongs to: the run
    whose check_suite_id is the check's check suite. created_at is when the run was triggered, and so what main held in
    the merge it tested. The Gate check's own started_at is the end of that run and is never used."""
    suite = (gate.get("check_suite") or {}).get("id")
    if suite is None:
        raise Refused("the Gate check %s names no check suite" % gate.get("id"))
    found = runs_on(api, sha, WORKFLOW, ("pull_request",),
                    "%s/actions/workflows/%s/runs?event=pull_request&head_sha=%s&per_page=100" % (R, WORKFLOW, sha))
    own = [r for r in found
           if r.get("check_suite_id") == suite and r.get("head_sha") == sha and r.get("event") == "pull_request"]
    if not own:
        raise Refused("no check-site pull_request run on head %s is in the Gate check's check suite %s" % (sha[:7], suite))
    return own[0]["id"], own[0].get("created_at")


def check_fresh(api, pr, waived=False, merge_of=newest_merge, inside=in_branch, gate_when=gate_run_created, overlap=None):
    """(a'') -> (ok, why). The runs (a) and (a') judge tested main's newest merge M: M is in the PR's branch, or each run
    was created after M's committer date. Red when it fails, never "not finished". A run that does not exist yet is
    (a)'s or (a')'s to wait for; one that exists is judged whether or not it has finished. `waived`: (b) is waived by
    --override, so an unreadable M, which (b') would refuse, is refused here. A Transient read is raised, not judged.
    SMART-GUARD (16 Dec 2026): `overlap` (check_overlap in production) is asked about a run that began before M, and the
    run stands unless a merge since it began changed something its checks read. None: the strict rule, any later merge."""
    sha = pr["head"]["sha"]
    m, why = merge_of(api)
    if m is None:
        if waived:
            return False, "the PR's runs cannot be judged against main's newest merge: %s (--override does not waive this)" % why
        return True, "main's newest merge could not be read; (b') refuses"
    try:
        if inside(api, m, sha):
            return True, "main's newest merge %s is in the branch" % m[:7]
        c = api("GET", "%s/commits/%s" % (R, m)).get("commit") or {}
        at = (c.get("committer") or {}).get("date")
        if _when(at) is None:
            raise Refused("its committer date reads %r" % (at,))
        title = ((c.get("message") or "").split("\n") or [""])[0][:60]
        judged = []   # (what, created_at) for each run that exists
        checks = api("GET", "%s/commits/%s/check-runs?per_page=100" % (R, sha)).get("check_runs", [])
        gates = sorted((x for x in checks if x["name"] == GATE), key=lambda x: x["id"])
        if gates:   # the Gate check (a) judges: the newest
            judged.append(("Gate", gate_when(api, sha, gates[-1])[1]))
        found = runs_on(api, sha, PHONE_FIT, ("pull_request",),
                        "%s/actions/workflows/%s/runs?event=pull_request&head_sha=%s&per_page=20" % (R, PHONE_FIT, sha))
        runs = sorted((r for r in found if r.get("head_sha") == sha and r.get("event") == "pull_request"),
                      key=lambda r: r["id"])
        if runs:    # the run (a') judges: the newest
            judged.append(("phone-fit run", runs[-1].get("created_at")))
        for what, t in judged:
            if _when(t) is None:
                raise Refused("the %s on head %s has no readable start time (%r)" % (what, sha[:7], t))
    except Transient:
        raise
    except Refused as e:
        return False, ("cannot tell whether this PR's checks ran against main's newest merge %s: %s. Not guessed: merge main "
                       "into the branch and let the checks re-run (AGENTS.md:58)" % (m[:7], e))
    stale = [(what, t) for what, t in judged if _when(t) <= _when(at)]
    if stale and overlap is not None:
        return overlap(api, pr, stale)
    if stale:
        return False, ("main gained %s (%s) at %s after this PR's %s: merge main into the branch and let the checks re-run "
                       "(AGENTS.md:58)" % (m[:7], title, at, " and ".join("%s started at %s" % x for x in stale)))
    return True, "the PR's runs were created after main's newest merge %s" % m[:7]


# ---------------------------------------------------------------------------------------------------------------
# SMART-GUARD (16 Dec 2026): (a'') refused a PR whenever main gained any merge after its checks began, so two lanes merging
# sent each other's PRs back for a full re-run (#1078 five times on 15 Dec 2026). A check's result changes only if a file
# it reads changed. So a run that began before a merge stands unless that merge, or any since, changed (a) a file the PR
# itself changes, (b) a CI file or a path in no known area, (c) anything at all when the PR's Gate ran everything, or (d) a
# file a check the PR ran reads (ci-deps.py's dependency map: the verifiers its Gate selected, and the site checks that
# run on every PR). A phone-fit run stands unless a merge changed a path the whole library's phone fit reads or a game it
# measured. Unreadable anything is stale, as before. ci-deps.py's rules are read here, never changed.

MAX_SINCE = 100          # main commits the branch lacks that are judged one by one: GitHub's page, and more is not "a few merges"
MAX_FILES = 300          # a file list GitHub cuts off at this is not a list
_CI_DEPS = None


def ci_deps():
    """scripts/ci-deps.py, loaded from beside this script (the checkout being merged from), once."""
    global _CI_DEPS
    if _CI_DEPS is None:
        import importlib.util
        import os
        spec = importlib.util.spec_from_file_location("ci_deps", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ci-deps.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _CI_DEPS = mod
    return _CI_DEPS


def git_head():
    """`git rev-parse HEAD` of the checkout this script is in, or None."""
    try:
        import os
        out = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, encoding="utf-8",
                             cwd=os.path.dirname(os.path.abspath(__file__)))
        return out.stdout.strip().lower() if out.returncode == 0 and out.stdout.strip() else None
    except OSError:
        return None


def _file_names(files, what):
    """The paths a GitHub files list names (a rename names both), or Refused for a list it cut off or did not give."""
    if not isinstance(files, list) or not files or len(files) >= MAX_FILES:
        raise Refused("%s lists %s" % (what, "no files" if not files else "%d files, as many as GitHub lists" % len(files)
                                       if isinstance(files, list) else "no file list"))
    out = set()
    for f in files:
        out.add(str(f.get("filename") or ""))
        if f.get("previous_filename"):
            out.add(str(f["previous_filename"]))
    return out - {""}


def main_since(api, head):
    """[{sha, title, at, files}], main's commits that the branch at `head` lacks, newest first, skip-marker commits that
    newest_merge() passes over left out. Refused: a compare that cannot be read, or that gives fewer commits than main has
    beyond the branch; a commit whose file list is cut off. A Transient read is raised."""
    try:
        cmp_ = api("GET", "%s/compare/%s...main?per_page=%d" % (R, head, MAX_SINCE))
    except Transient:
        raise
    except Refused as e:
        raise Refused("main's commits since the head could not be read (%s)" % e)
    commits = cmp_.get("commits")
    total = cmp_.get("total_commits", len(commits) if isinstance(commits, list) else None)
    if not isinstance(commits, list) or total is None or total > len(commits) or total > MAX_SINCE:
        raise Refused("main has %s commit(s) the branch lacks and the compare listed %s: too many to judge one by one"
                      % (total, len(commits) if isinstance(commits, list) else "none"))
    out = []
    for c in reversed(commits):
        login = (c.get("author") or {}).get("login") or ""
        name = ((c.get("commit") or {}).get("author") or {}).get("name") or ""
        if has_skip_marker((c.get("commit") or {}).get("message")) and (BOT in (login, name) or queue_only(api, c["sha"])):
            continue
        at = ((c.get("commit") or {}).get("committer") or {}).get("date")
        if _when(at) is None:
            raise Refused("main's commit %s has no readable date (%r)" % (c["sha"][:7], at))
        try:
            files = api("GET", "%s/commits/%s" % (R, c["sha"])).get("files")
        except Transient:
            raise
        except Refused as e:
            raise Refused("commit %s could not be read (%s)" % (c["sha"][:7], e))
        out.append({"sha": c["sha"], "title": ((c.get("commit") or {}).get("message") or "").split("\n")[0][:60],
                    "at": _when(at), "files": _file_names(files, "commit %s" % c["sha"][:7])})
    return out


def pr_files(api, pr):
    """The paths the PR changes, as GitHub lists them against its base (a rename names both)."""
    number, got, page = pr.get("number"), [], 1
    if not number:
        raise Refused("the PR record names no number")
    while True:
        part = api("GET", "%s/pulls/%d/files?per_page=100&page=%d" % (R, number, page))
        if not isinstance(part, list):
            raise Refused("the PR's file list could not be read")
        got += part
        if len(part) < 100:
            break
        page += 1
        if page * 100 > MAX_FILES:
            raise Refused("the PR changes %d or more files: too many to judge" % MAX_FILES)
    return _file_names(got, "the PR") if got else set()


def own_page(path):
    """('games', slug) or ('escape-rooms', room) for a file in that game's or room's own folder, else None (a shared asset,
    escape-rooms/assets, a file directly under games/, a doc, a CI file)."""
    parts = path.split("/")
    if len(parts) >= 3 and parts[0] in ("games", "escape-rooms") and parts[1] != "assets":
        return parts[0], parts[1]
    return None


def _other_pages_dropped(real, mine_p):
    """PER-PAGE-DEPS: for a check that judges each page by itself, main's files (`real`) left after dropping those in another
    game's or room's own folder, provided every file of the PR that the check reads (`mine_p`) is itself in a game's or
    room's own folder. A PR that also changes a shared file the check reads stays strict: the new shared file meets
    the other page's new version nowhere else."""
    pages = {own_page(f) for f in mine_p}
    if None in pages:
        return list(real)
    return [f for f in real if own_page(f) is None or own_page(f) in pages]


def overlap_gate(deps, dmap, P, M, strict=False):
    """None when nothing in M (the files main's merges changed since the Gate's run began) is read by a check the PR's
    Gate ran, else the reason. P: the paths the PR changes. Pure, apart from deps' own reads. A check whose header declares
    "# ci-deps: per-page" ignores another game's or room's own files (PER-PAGE-DEPS); `strict` turns that off."""
    both = sorted(set(P) & set(M))
    if both:
        return "both change %s" % ", ".join(both[:3])
    run_all_p, _, picked_p = deps.select(sorted(P), dmap)
    if run_all_p:
        return "this PR's Gate ran every verifier and main changed %s" % ", ".join(sorted(M)[:3])
    run_all_m, why_m, picked_m = deps.select(sorted(M), dmap)
    if run_all_m:
        return (why_m or ["a CI file or a path in no known area changed"])[0]
    for s in sorted(set(picked_p) & set(picked_m)):
        real = [x for x in picked_m[s] if not x.startswith("always runs: ")]
        mine_p = [x for x in picked_p[s] if not x.startswith("always runs: ")]
        if real and mine_p and dmap[s].get("per_page") and not strict:
            real = _other_pages_dropped(real, mine_p)
        if real and mine_p:   # a check can only find something new where it reads a file of the PR and a file of main
            return "%s ran in this Gate and reads %s" % (s.replace("scripts/", ""), ", ".join(real[:3]))
    for s, info in sorted(dmap.items()):
        mine_p = [p for p in P if deps.in_deps(p, info["deps"])]
        if info["selective"] or not mine_p:
            continue
        hit = [f for f in sorted(M) if deps.in_deps(f, info["deps"])]
        if hit and info.get("per_page") and not strict:
            hit = _other_pages_dropped(hit, mine_p)
        if hit:
            return "%s runs on every PR and reads %s" % (s.replace("scripts/", ""), ", ".join(hit[:3]))
    return None


def overlap_phone(deps, P, M):
    """None when nothing in M changes what the PR's phone-fit run measured, else the reason."""
    shared_p = any(deps.is_shared(p) for p in P)
    measured = set(deps.phone_fit_games()) if shared_p else set(deps.measured_pages(sorted(P)))
    if not measured:
        return None
    shared_m = [f for f in sorted(M) if deps.is_shared(f)]
    if shared_m:
        return "the whole library's phone fit reads %s" % ", ".join(shared_m[:3])
    for f in sorted(M):
        parts = f.split("/")
        if len(parts) >= 3 and parts[0] == "games" and parts[1] in measured:
            return "its run measured %s and main changed %s" % (parts[1], f)
    return None


def check_overlap(api, pr, stale, deps=None, since=None, files_of=None, head_now=None, dmap=None):
    """(ok, why) for the runs (a'') found older than main's newest merge: they stand unless a merge since each began
    changed something that run's checks read. `stale` is [(what, created_at)], what "Gate" or "phone-fit run". The
    checkout must be at the PR's head (its ci-deps map is the one the Plan used). Anything unreadable is stale."""
    sha = pr["head"]["sha"]
    try:
        deps = ci_deps() if deps is None else deps
        here = (git_head if head_now is None else head_now)()
        if here != sha.lower():
            raise Refused("this checkout is at %s, not the PR's head %s, so what the Gate's checks read cannot be recomputed"
                          % ((here or "?")[:7], sha[:7]))
        commits = (main_since if since is None else since)(api, sha)
        P = (pr_files if files_of is None else files_of)(api, pr)
        dmap = deps.dependency_map() if dmap is None else dmap
        for what, t in stale:
            mine = [c for c in commits if c["at"] >= _when(t)]
            M = sorted({f for c in mine for f in c["files"]})
            if not mine:
                continue
            why = overlap_gate(deps, dmap, P, M) if what == "Gate" else overlap_phone(deps, P, M)
            if why:
                judge = (lambda F: overlap_gate(deps, dmap, P, F)) if what == "Gate" else (lambda F: overlap_phone(deps, P, F))
                culprits = [c for c in mine if judge(sorted(c["files"]))] or mine
                names = ", ".join("%s (%s)" % (c["sha"][:7], c["title"]) for c in culprits[:3])
                return False, ("main gained %s after this PR's %s started, and %s: merge main into the branch and let the "
                               "checks re-run (AGENTS.md:58)" % (names, what, why))
    except Transient:
        raise
    except Refused as e:
        return False, ("cannot tell whether main's newer merges touch what this PR's checks read: %s. Not guessed: merge main "
                       "into the branch and let the checks re-run (AGENTS.md:58)" % e)
    n = len({c["sha"] for c in commits})
    passed = []
    for what, t in stale:
        if what == "Gate":
            passed += [c for c in commits if c["at"] >= _when(t) and overlap_gate(deps, dmap, P, sorted(c["files"]), strict=True)]
    note = ""
    if passed:
        note = ("; passed over because every check that reads them judges each page by itself (PER-PAGE-DEPS): %s"
                % ", ".join("%s (%s)" % (c["sha"][:7], c["title"]) for c in passed[:5]))
    return True, ("main gained %d merge(s) since this PR's checks began (%s); none touches what its checks read%s"
                  % (n, ", ".join(c["sha"][:7] for c in commits[:5]), note))


_SMART_MEMO = {}


def smart_cases(newest_only=False, cross_declared=False):
    """SMART-GUARD: -> list of (name, ok, detail, plants). Real ci-deps map, injected merges and PR files, so the verdicts are
    the ones production gives. `newest_only` is the planted fault: only main's newest merge is read; `cross_declared` is the
    planted fault of a check that compares pages (check-levels) wrongly declared per-page."""
    out, deps = [], ci_deps()
    if "dmap" not in _SMART_MEMO:   # the map is the slow part: built once for the cases and both plants
        _SMART_MEMO["dmap"] = deps.dependency_map()
    dmap = _SMART_MEMO["dmap"]
    T0, T1 = 1000.0, 2000.0
    pr = {"number": 1, "head": {"sha": "a" * 40}}

    def case(name, ok, detail, *plants):
        out.append((name, bool(ok), detail, set(plants)))

    def commit(sha, *files, at=T1):
        return {"sha": sha * 40, "title": "merge " + sha, "at": at, "files": list(files)}

    def run(P, merges, stale=(("Gate", T0),), head="a" * 40, since=None, dm=None):
        def got(api, h):
            if since is not None:
                raise since
            return merges[:1] if newest_only else merges
        return check_overlap(None, pr, [(w, _iso(t)) for w, t in stale], deps=deps, since=got,
                             files_of=lambda api, p: set(P), head_now=lambda: head, dmap=dm or dmap)

    # Built at run time: ci-deps.py reads a path written in a script as that script's input, and this script must not
    # become a verifier that every PR touching these games has to run.
    g1, g2 = sorted(g for g in deps.game_slugs() if "/" not in g)[:2]
    game, other = "/".join(("games", g1, "index.html")), "/".join(("games", g2, "index.html"))
    docs, shared = "/".join(("docs", "canon.md")), "/".join(("schools", "assets", "theme.css"))
    ok, why = run([game], [commit("b", docs)])
    case("(SMART-GUARD) a one-game PR and a docs-only merge: the Gate stands, the log line says none touches what it read",
         ok and "none touches what its checks read" in why, why)
    ok, why = run([game], [commit("b", other)])
    case("(PER-PAGE-DEPS) a one-game PR and a merge to another game's page: stale while any shared check that reads both is "
         "not declared per-page (the real map's check-levels, check-question-id and others compare pages)",
         not ok and "ran in this Gate and reads" in why, why, "perpage")
    allpp = {k: dict(v, per_page=True) for k, v in dmap.items()}
    ok, why = run([game], [commit("b", other)], dm=allpp)
    case("(PER-PAGE-DEPS) every check per-page: another game's page does not stale the Gate, and the log names the merge passed over",
         ok and ("b" * 7) in why and "judges each page by itself" in why, why)
    cross = "scripts/check-levels.py"
    one_cross = dict(allpp, **{cross: dict(dmap[cross], per_page=cross_declared)})
    ok, why = run([game], [commit("b", other)], dm=one_cross)
    case("(PER-PAGE-DEPS) every check per-page but check-levels, which compares pages: stale, naming it",
         not ok and "check-levels" in why, why, "cross")
    ok, why = run([game], [commit("b", game)], dm=allpp)
    case("(PER-PAGE-DEPS) every check per-page and a merge to the PR's own game: stale", not ok, why, "overlap")
    ok, why = run([game], [commit("b", shared)], dm=allpp)
    case("(PER-PAGE-DEPS) every check per-page and a shared asset: stale", not ok, why, "overlap")
    ok, why = run([game, shared], [commit("b", other)], dm=allpp)
    case("(PER-PAGE-DEPS) a PR that also changes a shared file its checks read stays strict against another game's page: stale",
         not ok, why, "sharedpr")
    ok, why = run([game], [commit("b", "/".join(("games", g1, "questions.js")))])
    case("(SMART-GUARD) two PRs on the same game: stale", not ok and g1 in why, why, "overlap")
    ok, why = run([game], [commit("b", shared)])
    case("(SMART-GUARD) a shared asset the PR's checks read: stale", not ok, why, "overlap")
    ok, why = run([game], [commit("b", ".github/workflows/check-site.yml")])
    case("(SMART-GUARD) a CI file: stale", not ok, why, "overlap")
    ok, why = run([game], [commit("b", "scripts/ci-deps.py")])
    case("(SMART-GUARD) scripts/ci-*: stale", not ok, why, "overlap")
    ok, why = run([game], [commit("b", "no-such-area/whatever.bin")])
    case("(SMART-GUARD) a path in no known area: stale", not ok, why, "overlap")
    ok, why = run([".github/workflows/check-site.yml"], [commit("b", docs)])
    case("(SMART-GUARD) the PR ran everything and main changed anything: stale", not ok, why, "overlap")
    ok, why = run([game], [commit("b", docs), commit("c", docs), commit("d", other), commit("e", game)])
    case("(SMART-GUARD) four merges, the oldest one overlapping: stale, naming it",
         not ok and ("e" * 7) in why, why, "newest")
    ok, why = run([game], [commit("b", docs), commit("c", docs)], since=Refused("compare failed"))
    case("(SMART-GUARD) a compare that cannot be read: stale", not ok and "cannot tell" in why, why)
    ok, why = run([game], [commit("b", docs)], head="c" * 40)
    case("(SMART-GUARD) a checkout that is not at the PR's head: stale", not ok and "not the PR's head" in why, why)
    ok, why = run([game], [commit("b", game, at=T0 - 50), commit("c", docs)])
    case("(SMART-GUARD) a merge older than the Gate's run is not counted against it", ok, why)
    ok, why = run([game], [commit("b", docs)], stale=(("Gate", T0), ("phone-fit run", T0)))
    case("(SMART-GUARD) docs only: the phone-fit run stands too", ok, why)
    ok, why = run([game], [commit("b", other)], stale=(("phone-fit run", T0),))
    case("(SMART-GUARD) phone-fit: another game's page is not measured by this run", ok, why)
    ok, why = run([game], [commit("b", "/".join(("games", g1, "questions.js")))], stale=(("phone-fit run", T0),))
    case("(SMART-GUARD) phone-fit: a game the run measured changed: stale", not ok, why, "overlap")
    ok, why = run([game], [commit("b", shared)], stale=(("phone-fit run", T0),))
    case("(SMART-GUARD) phone-fit: a shared path changed: stale", not ok, why, "overlap")
    return out


def smart_fresh(api, pr, waived=False):
    """(a'') as the guard judges it: check_fresh() with SMART-GUARD's overlap rule."""
    return check_fresh(api, pr, waived, overlap=check_overlap)


# ---------------------------------------------------------------------------------------------------------------
# CI-IMAGE (14 Dec 2026): the one rerun, made here. On 13-14 Dec three of four runs had jobs that died before any check ran
# (the Playwright image's pull stalled in "Initialize containers" until the hang guard cancelled the job). Each lane read the
# logs and re-ran by hand; the home lane's token gets 403 on a rerun. So: when the run being waited on (a PR's Gate or
# phone-fit run, or main's run after a merge) ends red, and EVERY job that failed or was cancelled died in "Set up job",
# "Initialize containers" or the pinned pip install, with no check step started, and the run has had no rerun (run_attempt
# 1), the failed jobs are re-run once and the wait goes on. Anything else is red as before, and a second start-up failure is
# red. A refused rerun (403) prints one line for Jon and stops as before. Rerunner is built by main() and passed in; a caller
# that passes none (the selftests of the rules above) never reruns.

PIP_STEP = "Python packages (pinned, requirements-ci.txt)"
CHECKOUT_STEP = "Run actions/checkout@v4"   # the name GitHub gives an unnamed `uses:` step, as every workflow here writes it
# GATE-CHECKOUT-TIMEOUT (29 Dec 2026): every checkout in the workflows has its own step limit and one retry under this name.
# The first try never shows as failed (continue-on-error). The second FAILS either because it timed out too, which is GitHub's
# fault, or for the PR's own reasons; only the job's log says which, so the log is read (timed_out()).
SECOND_CHECKOUT_STEP = "Checkout, second try (GATE-CHECKOUT-TIMEOUT)"
TIMED_OUT_LINE = "The action '%s' has timed out after " % SECOND_CHECKOUT_STEP     # the runner's own words (StepsRunner.cs)
STARTUP_STEPS = ("Set up job", "Initialize containers", CHECKOUT_STEP, SECOND_CHECKOUT_STEP, PIP_STEP)
# FLAKE-UPLOAD (16 Dec 2026): the workflows' actions/upload-artifact steps (check-site.yml, phone-fit-full.yml), by the name the
# workflow gives them. A job whose first unsuccessful step is one of these ran every check before it and passed: its upload
# timed out, which says nothing about the page, so it is re-run once like a start-up death.
UPLOAD_STEPS = ("Save this group's timings", "Upload the full report")
REDO_STEPS = STARTUP_STEPS + UPLOAD_STEPS
AGGREGATES = (GATE, "Every mode passed")   # the jobs that only report the others; they fail when another job does
RED_RUN = ("failure", "cancelled", "timed_out")
RERUN_GRACE_POLLS = 4   # polls to wait for GitHub to show the new attempt before the old result is believed
_ENDED_RED = re.compile(r" is (failure|cancelled|timed_out|action_required|startup_failure|stale)$")


def job_log(job_id, sleep=time.sleep):
    """The plain-text log of a job, or "" if GitHub will not give it (the run then stays red)."""
    for wait in RETRY_BACKOFF_S + (None,):
        p = subprocess.run(["gh", "api", "%s/actions/jobs/%s/logs" % (R, job_id)], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        if p.returncode == 0:
            return p.stdout
        if wait is None or _HTTP4.search(p.stderr or ""):
            return ""
        sleep(wait)
    return ""


def startup_failure(api, run_id, jobs_of=None, log_of=None):
    """-> (names of the failed jobs, the steps they died in), or None. Only when every failed or cancelled job (the
    aggregate jobs excepted) has a step list whose first step that did not succeed is one of STARTUP_STEPS (the steps after
    it did not run, so no check started; CHECKOUT_STEP only when cancelled, never when it failed; SECOND_CHECKOUT_STEP when
    cancelled, or failed with the runner's timeout line in the job's log) or UPLOAD_STEPS (every step before it, the checks, succeeded). A failed job with no step list, or that died in any other step, gives None."""
    jobs = (jobs_of or run_jobs)(api, run_id)
    failed = [j for j in jobs if j.get("status") == "completed" and j.get("conclusion") not in JOB_OK
              and j.get("name") not in AGGREGATES]
    if not failed:
        return None
    names, steps = [], []
    for j in failed:
        bad = next((st for st in (j.get("steps") or []) if st.get("conclusion") not in JOB_OK), None)
        if bad is None or bad.get("name") not in REDO_STEPS:
            return None
        if bad.get("name") == CHECKOUT_STEP and bad.get("conclusion") != "cancelled":
            return None    # a checkout that failed, not hung: a bad ref is the PR's to fix
        if (bad.get("name") == SECOND_CHECKOUT_STEP and bad.get("conclusion") != "cancelled"
                and TIMED_OUT_LINE not in (log_of or job_log)(j.get("id"))):
            return None    # both tries failed for a reason that was not the clock: the PR's to fix
        names.append(j["name"])
        steps.append(bad["name"])
    return names, sorted(set(steps))


def checkout_faults(files=None):
    """-> every workflow checkout that is not the guarded pair: a first try with a step limit and continue-on-error, then
    SECOND_CHECKOUT_STEP, run only if the first failed, with the same limit and the same `with:` block."""
    if files is None:
        d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".github", "workflows")
        files = {}
        for n in sorted(os.listdir(d)):
            with open(os.path.join(d, n), encoding="utf-8") as fh:
                files[n] = fh.read()
    pair = re.compile(
        r"^( +)- uses: actions/checkout@v4\n\1  id: checkout\n\1  timeout-minutes: (\d+)\n\1  continue-on-error: true\n"
        r"((?:\1  with:\n(?:\1    .*\n)+)?)"
        r"\1- name: %s\n\1  if: steps\.checkout\.outcome == 'failure'\n\1  uses: actions/checkout@v4\n"
        r"\1  timeout-minutes: \2\n\3(?!\1  )" % re.escape(SECOND_CHECKOUT_STEP), re.M)
    out = []
    for name, text in files.items():
        uses = len(re.findall(r"uses: actions/checkout@", text))
        good = 2 * len(pair.findall(text if text.endswith("\n") else text + "\n"))
        if uses != good:
            out.append("%s: %d checkout step(s), %d in the guarded pair" % (name, uses, good))
    return out


class Rerunner:
    """decide(run) -> "wait" (an attempt is running, or the rerun was just requested), "jon" (the rerun was refused; the
    line for Jon is printed) or None (not a start-up-only first failure: red as now). `run` is a workflow run's record."""
    def __init__(self, api, log=print, jobs_of=None, startup=None, first_only=True):
        self.api, self.log, self.jobs_of, self.tried = api, log, jobs_of, {}
        self.startup, self.first_only = startup or startup_failure, first_only   # the selftest plants faults through these

    def decide(self, run):
        if run.get("status") != "completed":
            return "wait"           # an attempt is running, ours or Jon's: its result is not in yet
        if self.first_only and int(run.get("run_attempt") or 1) > 1:
            return None             # the rerun's own result: judged as it stands
        rid = run["id"]
        if rid in self.tried:       # asked already: GitHub may still show the old attempt for a poll or two
            self.tried[rid] -= 1
            return "wait" if self.tried[rid] > 0 else None
        if run.get("conclusion") not in RED_RUN:
            return None
        try:
            found = self.startup(self.api, rid, self.jobs_of)
        except Transient:
            raise
        except Refused:
            return None
        if not found:
            return None
        names, steps = found
        try:
            self.api("POST", "%s/actions/runs/%s/rerun-failed-jobs" % (R, rid))
        except Refused:
            self.log("needs Jon: click Re-run failed jobs on run %s" % rid)
            return "jon"
        self.tried[rid] = RERUN_GRACE_POLLS
        self.log("flake: re-ran %s on run %s (died in %s)" % (", ".join(names), rid, ", ".join(steps)))
        return "wait"


def pr_run(api, sha, workflow, listing):
    """The newest pull_request run of `workflow` on `sha` (by id), or None."""
    found = runs_on(api, sha, workflow, ("pull_request",), listing)
    runs = sorted((r for r in found if (r.get("head_sha") or "").lower() == sha.lower()), key=lambda r: r["id"])
    return runs[-1] if runs else None


def rerun_wait(api, pr, why_a, why_p, rerun):
    """True when a red Gate or phone-fit run on the head is being re-run (or was just), so the guard waits instead of
    refusing. Reads each red run once; a "jon" or None answer leaves the refusal as it was."""
    sha = pr["head"]["sha"]
    waiting = False
    for why, wf in ((why_a, WORKFLOW), (why_p, PHONE_FIT)):
        if not _ENDED_RED.search(why or ""):
            continue
        r = pr_run(api, sha, wf, "%s/actions/workflows/%s/runs?event=pull_request&head_sha=%s&per_page=100" % (R, wf, sha))
        if r is not None and rerun.decide(r) == "wait":
            waiting = True
    return waiting


def no_local(ref):
    """The default for guard()'s `local`: no checkout to compare with."""
    return None


def git_local(ref):
    """`git rev-parse HEAD` if the checkout's current branch is `ref` (the PR's head branch), else None."""
    try:
        br = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, text=True, encoding="utf-8")
        if br.returncode != 0 or br.stdout.strip() != ref:
            return None
        sha = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, encoding="utf-8")
        return sha.stdout.strip().lower() if sha.returncode == 0 and sha.stdout.strip() else None
    except OSError:
        return None


def guard(api, number, override=None, wait=0, main_check=check_main, sleep=time.sleep, log=print, clean=disarm,
          head=None, local=no_local, clock=time.time, phone_check=check_phone_fit, fresh_check=smart_fresh,
          conflict_check=check_conflict, rerun=None, nightly_check=check_nightly):
    """Merge or raise Refused. Returns (merge_response, judged_run).

    MERGE-PR-ROBUST: `head` is the commit expected at the PR's head (--head, or `local(<the PR's head ref>)`, the
    checkout's HEAD when it is on that branch). Until GitHub reports it, nothing is judged: a stale head's Gate, red or
    green, never counts; the guard waits within `wait`, then refuses. A Transient read is waited on the same way."""
    if override is not None and not override.strip():
        raise Refused("--override needs Jon's ruling and its date as text")
    deadline = clock() + wait
    head = head.strip().lower() if head else None
    asked = head is not None
    while True:
        try:
            pr = api("GET", "%s/pulls/%d" % (R, number))
            if pr["state"] != "open" or pr.get("merged"):
                raise Refused("PR #%d is not open (%s)" % (number, "merged" if pr.get("merged") else pr["state"]))
            if pr["base"]["ref"] != "main":
                raise Refused("PR #%d targets %s, not main" % (number, pr["base"]["ref"]))
            if not asked:
                asked, head = True, local(pr["head"].get("ref"))
                if head:
                    log("expected head %s: this checkout's HEAD on %s (--head names another)" % (head[:7], pr["head"]["ref"]))
            got = pr["head"]["sha"]
            if head and not got.lower().startswith(head):
                stale = "PR head %s has not caught up with %s" % (got[:7], head[:7])
                if clock() >= deadline:
                    raise Refused(stale + (" after %ds" % wait if wait else "") + "; nothing judged")
                log("waiting: " + stale)
                sleep(POLL_S)
                continue
            ok_a, why_a = check_gate(api, pr)
            conflict = conflict_check(number, pr, ok_a, why_a)   # (a-conflict), never waived, never waited on
            if conflict:
                raise Refused(conflict)
            ok_p, why_p = phone_check(api, pr)          # (a'), never waived
            ok_b, why_b, run = main_check(api) if override is None else (True, "waived by --override", None)
            nightly_red = None
            if ok_b and override is None:   # (b'') CI-SPEED: a red full run (nightly) is main's red too, until a full run passes
                ok_n, why_n, n_run = nightly_check(api)
                if ok_n and why_n.startswith("warning:"):
                    log(why_n)
                if not ok_n:
                    ok_b, why_b, nightly_red = False, why_n, n_run
            ok_f, why_f = fresh_check(api, pr, waived=override is not None)   # (a''), never waived, never waited on
            if ok_f and "none touches what its checks read" in why_f:
                log(why_f)       # SMART-GUARD: the merges passed over, named in the merge log
        except Transient as e:
            what = "GitHub %s reading %s" % (e.status, e.what)
            if clock() >= deadline:
                raise   # its message names the status, the read and the attempts
            log("waiting: " + what)
            sleep(POLL_S)
            continue
        if ok_a and ok_p and ok_b and ok_f:
            break
        # a thing that is merely unfinished may be waited for; a red one never is
        unfinished = ("not finished" in why_a or "no %r" % GATE in why_a or "not finished" in why_b)
        red = ((not ok_a and not unfinished) or (not ok_b and "not finished" not in why_b)
               or (not ok_p and "not finished" not in why_p) or not ok_f)
        if red and rerun is not None and nightly_red is not None and ok_a and ok_p and ok_f:
            try:   # CI-SPEED: the red nightly's one start-up rerun, as for a PR's run
                if rerun.decide(nightly_red) == "wait":
                    red, why_b = False, "main's full run %s is being re-run (died before any check ran), not finished" % nightly_red["id"]
            except Transient:
                pass
        if red and rerun is not None and ok_f and (ok_b or "not finished" in why_b):
            try:   # CI-IMAGE: a red run that died in start-up is re-run once, and waited on
                if rerun_wait(api, pr, why_a, why_p, rerun):
                    red, why_a = False, "a run on head %s is being re-run (died before any check ran)" % pr["head"]["sha"][:7]
            except Transient:
                pass   # unreadable now: red as before, never a guess
        said = "; ".join(w for ok, w in ((ok_a, why_a), (ok_p, why_p), (ok_f, why_f), (ok_b, why_b)) if not ok)
        if red or clock() >= deadline:
            raise Refused(said)
        log("waiting: " + said)
        sleep(POLL_S)
    if override is not None:
        _, why, run = main_check(api)
        api("POST", "%s/issues/%d/comments" % (R, number),
            body="Merge guard override (scripts/merge-pr.py), main's rule waived on this ruling:\n\n> %s\n\nWhat it overrode: %s.\n"
                 "The Gate was green on head %s." % (override.strip(), why, pr["head"]["sha"][:7]))
    res = api("PUT", "%s/pulls/%d/merge" % (R, number), merge_method="squash", sha=pr["head"]["sha"],
              commit_title=clean("%s (#%d)" % (pr["title"], number)), commit_message=clean(pr.get("body") or ""))
    if not res.get("merged"):
        raise Refused("GitHub did not merge #%d: %s" % (number, res.get("message")))
    return res, run


# ---------------------------------------------------------------------------------------------------------------
# The watch (CLOUD-LEAN, Jon, 3 Nov 2026): main's run on one commit, after a merge, in one line. It reads through (b)'s
# own reader, main_runs() and run_jobs(), and judges by JOB_OK; the guard above is not changed by it.

def watch_state(api, sha):
    """-> (state, run, detail): "green", "red", "going" (unfinished, or not readable yet) or "none" (main has no check-site
    run, push or manual, on this commit). Green as (b) means it: the run completed success, and its latest attempt has at
    least one job, every one finished, each in JOB_OK. A failed job, or a run that completed anything but success, is red."""
    try:
        own = [r for r in main_runs(api, sha) if r["head_sha"].startswith(sha)]
    except Refused as e:
        return "going", None, "main's runs could not be read (%s)" % e
    if not own:
        return "none", None, "no check-site run on main for this commit yet"
    r = own[0]
    if r["status"] != "completed":
        return "going", r, "run %s is %s" % (r["id"], r["status"])
    try:
        jobs = run_jobs(api, r["id"])
    except Refused as e:
        if r["conclusion"] != "success":
            return "red", r, "run %s (its jobs could not be read)" % r["conclusion"]
        return "going", r, "run %s's jobs could not be read (%s)" % (r["id"], e)
    failed = [j["name"] for j in jobs if j["status"] == "completed" and j["conclusion"] not in JOB_OK]
    if failed:
        return "red", r, ", ".join(failed[:8]) + (" and %d more" % (len(failed) - 8) if len(failed) > 8 else "")
    if r["conclusion"] != "success":
        return "red", r, "run %s" % r["conclusion"]
    open_ = [j for j in jobs if j["status"] != "completed"]
    if not jobs or open_:
        return "going", r, ("run %s lists no jobs yet" % r["id"]) if not jobs else (
            "run %s: %d of %d jobs not finished: %s" % (r["id"], len(open_), len(jobs), _named(open_)))
    return "green", r, "%d jobs, all finished, none failed" % len(jobs)


REGISTER_GRACE_S = 180   # a fresh merge's push runs register within seconds to a minute (#803: NO RUN FOUND at --wait 0)


def watch_main(api, sha, wait=0, state=watch_state, sleep=time.sleep, clock=time.time, log=None, grace=0, rerun=None):
    """-> (exit code, the one line). Polls every POLL_S while the run is missing or unfinished, up to `wait` seconds;
    while no run has registered, up to max(wait, grace) (the post-merge watch passes REGISTER_GRACE_S)."""
    start = clock()
    while True:
        st, r, detail = state(api, sha)
        if st == "green":
            return 0, "main %s run %s: GREEN" % (sha[:7], r["id"])
        if st == "red" and rerun is not None and rerun.decide(r) == "wait":
            st, detail = "going", "run %s is being re-run (CI-IMAGE: its failed jobs died before any check ran)" % r["id"]
        if st == "red":
            return 1, "main %s run %s: RED: %s" % (sha[:7], r["id"], detail)
        elapsed = clock() - start
        limit = max(wait, grace) if st == "none" else wait
        if elapsed >= limit:
            if st == "none":
                return 1, "main %s: NO RUN FOUND" % sha[:7]
            return 1, "main %s: NOT FINISHED after %ds" % (sha[:7], int(round(elapsed)))
        if log:
            log("waiting: main %s: %s" % (sha[:7], detail))
        sleep(min(POLL_S, limit - elapsed))


APPROVAL_POLL_S = 600           # AWAIT-APPROVAL: how often docs/queue/decisions.md is read
APPROVAL_WAIT_S = 4 * 3600      # ... and for how long when --wait is not given
DECISIONS = "docs/queue/decisions.md"
_NUM_AFTER = re.compile(r"#\d+")


def approval_verdict(text, number, head, carries=None):
    """AWAIT-APPROVAL (Jon, 23 Dec 2026). -> ("approved" | "stop" | None, the line) for PR `number` at `head`, read from
    decisions.md as Project Claude writes it: newest entry first, so the first line that rules on the PR is the verdict.
    Only a section whose heading names Project Claude rules (a lane's "awaiting #N approved" is a request, not a ruling).
    A ruling is "#N approved" (also "#N (NAME) approved") or "#N: stop" / "#N stops" / "#N not approved" at the start of
    its sentence: not inside quotation marks, not after awaiting/until/once/when/if, and "#N" never matches "#NN".
    "approved at <sha>" counts only if <sha> is the head's (an approval for an older head is no approval for this one);
    "for the head that merges main in" counts at any head; a bare "#N approved" counts.
    APPROVAL-CARRY (27 Dec 2026): an older head's approval also counts when carries(<sha>) says nothing has changed since
    but merges of main (approval_carries()). Rulings are read newest first, so a newer stop still wins."""
    n = r"#%d(?!\d)" % number
    ruling = False
    for line in text.splitlines():
        if line.startswith("## "):
            ruling = "Project Claude" in line
        if not ruling:
            continue
        for m in re.finditer(n, line):
            before = line[max(0, m.start() - 60):m.start()]
            if re.search(r"[\"\u201c\u2018'`]\s*$", before) or re.search(
                    r"\b(awaiting|await|until|once|when|if|before|after)\b[^.;:]*$", before, re.I):
                continue
            rest = line[m.start():]
            nxt = _NUM_AFTER.search(rest, 1)
            seg = rest[:nxt.start()] if nxt else rest
            if re.match(n + r"\)?\s*[:,;-]?\s*(\([^)]*\)\s*)?(stop\b|stops\b|stopped\b|not approved|is not approved|rejected)",
                        seg, re.I):
                return "stop", line.strip()
            ap = re.match(n + r"[^;.\n]{0,60}?\bapproved\b", seg)
            if not ap or re.search(r"\b(not|never|until|if|when)\b", ap.group(0)):
                continue
            after = seg[ap.end():]
            if re.search(r"head that merges main in", after, re.I):
                return "approved", line.strip()
            sha = re.search(r"\b(?:at|head|sha)\s+([0-9a-f]{7,40})\b", after)
            if sha and head and not (head.lower().startswith(sha.group(1)) or sha.group(1).startswith(head.lower())):
                if carries is None or not carries(sha.group(1)):
                    continue   # an older head's approval
                return "approved", "%s (carried from %s to head %s: only merges of main since)" % (
                    line.strip(), sha.group(1)[:8], head[:8])
            return "approved", line.strip()
    return None, ""


def decisions_text(api):
    """decisions.md as it stands on main, by the REST contents API (never GraphQL)."""
    r = api("GET", "%s/contents/%s?ref=main" % (R, DECISIONS))
    if r.get("encoding") != "base64" or "content" not in r:
        raise Refused("%s could not be read from main (no base64 content)" % DECISIONS)
    return base64.b64decode(r["content"]).decode("utf-8")


CARRY_EXEMPT = ("docs/handover/", "docs/queue/")   # APPROVAL-CARRY: entries that change in every merge of main
CARRY_MAX_FILES = 300                               # the compare API lists no more; a longer list cannot be read whole


def approval_carries(api, approved, head, skip=()):
    """APPROVAL-CARRY (Project Claude, 27 Dec 2026; `skip` is the self-test's planted faults only). -> True when an approval given at `approved` still covers `head`.
    All of these must hold, and anything that cannot be read is False (a fresh ruling is needed):
    1. every commit from `head` back along its first parents to `approved` is a two-parent merge whose second parent is
       on main: the lane added nothing of its own (a rebase or unrelated head never reaches `approved`);
    2. the PR changes no file at `head` that it did not change at `approved` (outside docs/handover/ and docs/queue/);
    3. each of those files has the same blob and mode at both, and
    4. main itself has not changed it between the two merge bases, so a merge that kept the branch's old copy cannot
       undo main's change unreviewed."""
    try:
        old = api("GET", "%s/commits/%s" % (R, approved))["sha"]
        since = api("GET", "%s/compare/%s...%s?per_page=250" % (R, old, head))
        if since["status"] != "ahead" or since["total_commits"] != len(since["commits"]):
            return False
        parents = {c["sha"]: [p["sha"] for p in c["parents"]] for c in since["commits"]}
        at = head
        while at != old:
            ps = parents[at]
            if "merges" not in skip and (len(ps) != 2 or api("GET", "%s/compare/%s...main?per_page=1" % (R, ps[1]))
                                         ["status"] not in ("ahead", "identical")):
                return False
            at = ps[0]
        changed, bases = {}, {}
        for sha in (old, head):
            diff = api("GET", "%s/compare/main...%s?per_page=1" % (R, sha))
            files = diff["files"]
            if len(files) >= CARRY_MAX_FILES:
                return False
            bases[sha] = diff["merge_base_commit"]["sha"]
            changed[sha] = {n for f in files for n in (f["filename"], f.get("previous_filename"))
                            if n and not n.startswith(CARRY_EXEMPT)}
        if "files" not in skip and not changed[head] <= changed[old]:
            return False

        def blobs(sha):
            tree = api("GET", "%s/git/trees/%s?recursive=1" % (R, sha))
            if tree["truncated"]:
                raise Refused("the tree of %s is truncated" % sha[:7])
            return {e["path"]: (e["sha"], e["mode"]) for e in tree["tree"] if e["type"] != "tree"}

        a, b, a0, b0 = blobs(old), blobs(head), blobs(bases[old]), blobs(bases[head])
        return all(("bytes" in skip or a.get(f) == b.get(f)) and ("main" in skip or a0.get(f) == b0.get(f))
                   for f in changed[old])
    except (Refused, KeyError, TypeError):
        return False


def await_approval(api, number, wait=APPROVAL_WAIT_S, verdict=approval_verdict, sleep=time.sleep, clock=time.time,
                   log=print, poll=APPROVAL_POLL_S):
    """Wait for Project Claude's ruling on PR `number`: read decisions.md every `poll` s for up to `wait` s.
    -> (0, the approving line) | (1, "stopped #N: <the line>") | (1, "needs Project Claude: ...") on timeout. A PR that is
    no longer open ends the wait with the guard's own refusal later, so it is returned as (1, ...) here too. A read that
    fails is logged and tried again at the next poll (the timeout still ends it)."""
    deadline = clock() + wait
    while True:
        try:
            pr = api("GET", "%s/pulls/%d" % (R, number))
            if pr["state"] != "open" or pr.get("merged"):
                return 1, "PR #%d is not open (%s): nothing to wait for" % (number, "merged" if pr.get("merged") else pr["state"])
            sha = pr["head"]["sha"]
            kind, line = verdict(decisions_text(api), number, sha, lambda approved: approval_carries(api, approved, sha))
            if kind == "approved":
                return 0, line
            if kind == "stop":
                return 1, "stopped #%d: %s" % (number, line)
            log("waiting for \"#%d approved\" in %s (head %s)" % (number, DECISIONS, pr["head"]["sha"][:7]))
        except Refused as e:
            log("waiting: decisions read failed (%s)" % e)
        if clock() >= deadline:
            return 1, ("needs Project Claude: no \"#%d approved\" for this head in %s on main after %ds; write decisions.md "
                       "and take the next item" % (number, DECISIONS, wait))
        sleep(poll)


def merge_and_report(api, number, override=None, wait=0, watch=False, out=print, note=None, sleep=time.sleep,
                     clock=time.time, state=watch_state, head=None, local=no_local, log=print, grace=REGISTER_GRACE_S,
                     rerun=None):
    """The merge command: guard(), then its report; with `watch`, the watch on the squash commit last, which waits at
    least `grace` seconds for that commit's run to register, whatever `wait` is."""
    try:
        res, run = guard(api, number, override, wait, sleep=sleep, clock=clock, head=head, local=local, log=log, rerun=rerun)
    except Refused as e:
        out("REFUSED #%d: %s" % (number, e))
        return 1
    try:   # the merge has happened: a failed read here must not hide it (no traceback in place of the report)
        main_head = api("GET", "%s/git/ref/heads/main" % R)["object"]["sha"]
        shown = main_head[:7]
    except Refused as e:
        main_head, shown = "", "unread (%s)" % e
    judged = ("run %s (%s)" % (run["id"], run["html_url"] if "html_url" in run else run["conclusion"])) if run else "waived by --override"
    out("MERGED #%d (squash, %s). main head %s. Judged: %s." % (number, res.get("sha", "")[:7], shown, judged))
    if not watch:
        out("Now wait for main's run on that commit and report it (CLAUDE.md), then end-task.py.")
        return 0
    sha = res.get("sha") or main_head
    if not sha:
        out("main: NOT FINISHED after 0s (neither the squash commit nor main's head could be read; use --watch-main)")
        return 1
    code, line = watch_main(api, sha, wait, state=state, sleep=sleep, clock=clock, log=note, grace=grace, rerun=rerun)
    out(line)
    return code


def watch_cmd(api, sha="", wait=0, pick=newest_merge, **kw):
    """--watch-main -> (exit code, line, to_stderr). With no sha, the commit is main's newest merge as (b') picks it,
    newest_merge(): the bot's skip-marker commits (timings, register, answer counts) have no run and are passed over
    (Amendment 2, Jon 3 Nov 2026). If main's commits cannot be read, exit 2 and say why on stderr."""
    if not sha:
        try:
            sha, why = pick(api)
        except Transient as e:   # newest_merge() raises it for the guard to wait on; here it is unreadable, as before
            sha, why = None, "main's commits could not be read (%s)" % e
        if sha is None:
            return 2, "--watch-main: %s" % why, True
    code, line = watch_main(api, sha, wait, **kw)
    return code, line, False


# ---------------------------------------------------------------------------------------------------------------
# Selftest: recorded API shapes (run ids, times and conclusions are 21 Oct 2026's: #473 merged at 07:28:30Z while
# main's newest finished run, 39559284220, was a failure).

def _run(i, event, status, concl, created, branch="main", sha="a" * 40):
    return {"id": i, "event": event, "head_branch": branch, "status": status, "conclusion": concl,
            "created_at": created, "updated_at": created, "head_sha": sha}


HEAD = "0ba5dc1be039d30de01f012835b5be7a09dd4a01"
PR_OPEN = {"state": "open", "merged": False, "base": {"ref": "main"}, "head": {"sha": HEAD},
           "title": "Handover: MATHTEXT-NOWRAP and CTS-SEVEN done", "body": "Docs only.",
           "mergeable": True, "mergeable_state": "clean"}   # MERGE-RUNS-DIRECT: the PR record's mergeable fields
GATE_OK = {"check_runs": [{"id": 9, "name": GATE, "status": "completed", "conclusion": "success"},
                          {"id": 3, "name": "Plan", "status": "completed", "conclusion": "success"}]}
GATE_RED = {"check_runs": [{"id": 9, "name": GATE, "status": "completed", "conclusion": "failure"}]}
GATE_RERUN = {"check_runs": [{"id": 7, "name": GATE, "status": "completed", "conclusion": "failure"},
                             {"id": 9, "name": GATE, "status": "completed", "conclusion": "success"}]}
GATE_GOING = {"check_runs": [{"id": 9, "name": GATE, "status": "in_progress", "conclusion": None}]}
GREEN = [_run(39559008796, "push", "completed", "success", "2026-10-21T07:00:23Z"),
         _run(39558280166, "pull_request", "completed", "success", "2026-10-21T06:53:38Z", "claude/x")]
RED = [_run(39559284220, "push", "completed", "failure", "2026-10-21T07:02:47Z")] + GREEN
GOING = [_run(39559284220, "push", "in_progress", None, "2026-10-21T07:02:47Z")] + GREEN
CANCELLED = [_run(39559284220, "push", "completed", "cancelled", "2026-10-21T07:02:47Z")] + GREEN
# a red pull-request run and a red Monday run are not main's full run
NOISE = [_run(39561331795, "pull_request", "completed", "failure", "2026-10-21T07:20:51Z", "handover-two-fixes"),
         _run(39600000000, "schedule", "completed", "failure", "2026-10-21T07:25:00Z")] + GREEN


def _pfrun(sha, status, concl, i=45000000001, event="pull_request"):
    """A phone-fit-full.yml run on a PR head (PHONE-FIT-CHANGED-GAMES)."""
    return _run(i, event, status, concl, "2026-11-22T10:00:00Z", "claude/x", sha)


def _job(name, status="completed", concl="success"):
    return {"name": name, "status": status, "conclusion": concl}


def _commit(sha, msg, who="Vector52F", when=None, files=None):
    c = {"sha": sha, "author": {"login": who},
         "commit": {"author": {"name": who}, "message": msg, "committer": {"date": when}}}
    if files is not None:
        c["files"] = [{"filename": f} for f in files]
    return c


# main's commits, newest first: the merge the GREEN runs were for ("a" * 40)
COMMITS = [_commit("a" * 40, "Handover: MATHTEXT-NOWRAP and CTS-SEVEN done (#473)")]
BOT_ON_TOP = [_commit("c" * 40, "Record CI timings and repack (run 41428467865) [skip ci]", BOT),
              _commit("d" * 40, "Record the answer counts [skip ci]", BOT)] + COMMITS
# 2 Nov 2026: #631's merge (34bac35) carried "[skip ci]" from its body; no run started; the newest run was the merge before
UNRUN_MERGE = [_commit("b" * 40, "GATE-WARN-THEN-ENFORCE step 5 ... (#631)\n\n... commits what moved ([skip ci]) ...")] + BOT_ON_TOP
PERSON_MARKED = [_commit("e" * 40, "Quick fix [skip ci]")] + COMMITS
# MERGE-GUARD-QUEUE (14 Dec 2026): a person's queue commit with a skip marker (204e2d0 on 14 Dec), by what it touches
QUEUE_MSG = "Queue: home takes FQE-PANEL [skip ci]"
QUEUE_ONLY = [_commit("f" * 40, QUEUE_MSG, files=["docs/queue/next.md", "docs/queue/decisions.md"])] + BOT_ON_TOP
QUEUE_PLUS = [_commit("f" * 40, QUEUE_MSG, files=["docs/queue/next.md", "docs/todo.md"])] + BOT_ON_TOP
QUEUE_BLIND = [_commit("f" * 40, QUEUE_MSG)] + BOT_ON_TOP          # the commit read lists no files
QUEUE_MOVED = [_commit("f" * 40, QUEUE_MSG, files=["docs/queue/next.md"])] + BOT_ON_TOP
QUEUE_MOVED[0]["files"].append({"filename": "docs/queue/x.md", "previous_filename": "games/equatle/index.html"})
MARKED_PR = dict(PR_OPEN, title="Gate [skip ci] notes",
                 body="It commits [skip ci]; also [CI Skip], [ no  ci ], [skip actions], [Actions Skip].\n\nskip-checks: true")

JOBS_OK = [_job("Plan"), _job("Tier 1 (page load) shard 1/4"), _job("Content verifiers 1"), _job(GATE)]
JOBS_SKIPPED = JOBS_OK + [_job("Answer locks 3", concl="skipped"), _job("Leaderboard", concl="neutral")]
JOBS_OPEN = JOBS_OK + [_job("Content verifiers 10", "in_progress", None), _job("Tier 4 layer A", "queued", None)]
JOBS_RED = JOBS_OK + [_job("Content verifiers 4", concl="failure")]


class Fake:
    def __init__(self, pr=PR_OPEN, gate=GATE_OK, runs=GREEN, script=None, jobs=None, jobs_script=None, jobs_error=False,
                 max_per_page=None, commits=None, commits_error=False, faults=None, pr_script=None, gates=None,
                 pf=None, compare=None, gate_runs=None, lag=False, misfile=None, blind=None, checks_per_page=None,
                 nightly=None, dispatched=None):
        self.pr, self.gate, self.runs, self.calls = pr, gate, runs, []
        # MERGE-RUNS-DIRECT: runs_on() reads commits/<sha>/check-runs?...&filter=all and actions/runs/<id>. Both are
        # answered from the run lists the listing answers from (main's runs or script, gate_runs, pf), each run under the
        # commit it ran on, so every older case judges the same runs by the new route. A read on a commit that is not a
        # PR head moves main's script on, as each listing read did. lag: the listing answers no runs (2 Dec 2026).
        # misfile: {sha: [(run, workflow file)]} served under that sha's check runs whatever commit the run is on.
        # blind: {sha: [check run]} whose details_url carries no run id. checks_per_page: the check runs in pages.
        self.lag, self.misfile, self.blind, self.checks_per_page = lag, misfile or {}, blind or {}, checks_per_page
        # CI-SPEED: main's scheduled (nightly) and manual (workflow_dispatch) check-site runs, for (b'')
        self.nightly, self.dispatched = nightly or [], dispatched or []
        self._by_id, self._main_now = {}, None
        self._heads = ({pr["head"]["sha"].lower()} | {p["head"]["sha"].lower() for p in (pr_script or [])}
                       | {s.lower() for s in (gates or {})})
        # MERGE-GUARD (a''): compare is {base sha: status} for GET compare/<base>...<head>; a base not named reads
        # "ahead" (main's newest merge is in the branch), so every fixture older than (a'') passes it unread.
        # gate_runs: check-site.yml's pull_request runs on the head. A phone-fit script (pf) moves on once per poll
        # (per read of the PR), since (a') and (a'') each read the runs in one poll.
        self.compare, self.gate_runs, self._pf_now = compare or {}, gate_runs or [], None
        # pf (PHONE-FIT-CHANGED-GAMES): successive lists of phone-fit-full.yml runs, one per read (the last repeats);
        # None: one completed success pull_request run on whatever head is asked for.
        self.pf = list(pf) if pf is not None else None
        # MERGE-PR-ROBUST: faults are [method, path substring, times (None: every time), gh's text]; each call that
        # matches raises classify()'s exception, as gh_raw would. pr_script: successive PR reads (the last repeats);
        # gates: the Gate's check-runs by head sha.
        self.faults = [list(f) for f in (faults or [])]
        self.pr_script, self.gates = list(pr_script or []), gates
        self.commits = COMMITS if commits is None else commits   # main's commits, newest first (GATE-FIX b')
        self.commits_error = commits_error
        self.max_per_page = max_per_page   # GitHub's 502 for a page too large (27 Oct 2026)
        self.script = script or []   # successive run lists, for the wait case
        # jobs: a list of pages (each a list of jobs); jobs_script: successive such lists, one per poll
        self.jobs = jobs if jobs is not None else [JOBS_OK]
        self.jobs_script, self.jobs_error = jobs_script or [], jobs_error

    def __call__(self, method, path, **fields):
        self.calls.append((method, path, fields))
        for f in self.faults:
            if f[0] == method and f[1] in path and (f[2] is None or f[2] > 0):
                if f[2] is not None:
                    f[2] -= 1
                raise classify(method, path, f[3])
        if method == "GET" and "/check-runs" in path and "filter=all" in path:   # runs_on()
            return self._checks(path.split("/commits/", 1)[1].split("/", 1)[0], int(path.rsplit("page=", 1)[1]))
        if method == "GET" and re.search(r"/actions/runs/\d+$", path):           # runs_on(): one run's own record
            rid = int(path.rsplit("/", 1)[1])
            if rid not in self._by_id:
                raise Refused("gh api GET %s failed: gh: Not Found (HTTP 404)" % path)
            return self._by_id[rid]
        if method == "GET" and "/actions/workflows/%s/runs?branch=main&event=" % WORKFLOW in path:   # check_nightly()
            return {"workflow_runs": self.nightly if "event=schedule" in path else self.dispatched}
        if method == "GET" and "/actions/workflows/" in path and self.lag:
            return {"workflow_runs": []}
        if method == "GET" and "/check-runs" in path:
            if self.gates is not None:
                return self.gates[path.split("/commits/", 1)[1].split("/", 1)[0]]
            return self.gate
        if method == "GET" and "/actions/runs/" in path and "/jobs" in path:
            if self.jobs_error:
                raise Refused("gh api GET %s failed: HTTP 403" % path)
            per = int(path.split("per_page=", 1)[1].split("&", 1)[0])
            if self.max_per_page and per > self.max_per_page:
                raise Refused("gh api GET %s failed: gh: Server Error (HTTP 502)" % path)
            page = int(path.rsplit("page=", 1)[1])
            if self.jobs_script and page == 1:
                self.jobs = self.jobs_script.pop(0) if len(self.jobs_script) > 1 else self.jobs_script[0]
            pages = self.jobs
            return {"total_count": sum(len(x) for x in pages), "jobs": pages[page - 1] if page <= len(pages) else []}
        if method == "GET" and "/compare/" in path:
            return {"status": self.compare.get(path.split("/compare/", 1)[1].split("...", 1)[0], "ahead")}
        if method == "GET" and "/commits/" in path:   # one commit (a check-runs read was answered above)
            for c in self.commits:
                if c["sha"] == path.rsplit("/commits/", 1)[1]:
                    return c
            raise Refused("gh api GET %s failed: gh: Not Found (HTTP 404)" % path)
        if method == "GET" and "/commits?sha=main" in path:
            if self.commits_error:
                raise Refused("gh api GET %s failed: HTTP 502" % path)
            return self.commits
        if method == "GET" and "/actions/workflows/%s/" % PHONE_FIT in path:
            sha = path.split("head_sha=", 1)[1].split("&", 1)[0]
            if self.pf is None:
                return {"workflow_runs": [_pfrun(sha, "completed", "success")]}
            if self._pf_now is None:
                self._pf_now = self.pf.pop(0) if len(self.pf) > 1 else self.pf[0]
            return {"workflow_runs": [r for r in self._pf_now if r["head_sha"] == sha]}
        if method == "GET" and "/actions/workflows/%s/runs?event=pull_request" % WORKFLOW in path:
            return {"workflow_runs": self.gate_runs}
        if method == "GET" and "/actions/workflows/" in path:
            runs = self.script.pop(0) if len(self.script) > 1 else (self.script[0] if self.script else self.runs)
            return {"workflow_runs": runs}
        if method == "GET" and "/pulls/" in path:
            self._pf_now = None   # a new poll
            if self.pr_script:
                return self.pr_script.pop(0) if len(self.pr_script) > 1 else self.pr_script[0]
            return self.pr
        if method == "POST" and path.endswith("/comments"):
            return {"id": 1}
        if method == "PUT" and path.endswith("/merge"):
            return {"merged": True, "sha": "m" * 40}
        if method == "GET" and path.endswith("/git/ref/heads/main"):
            return {"object": {"sha": "m" * 40}}
        raise AssertionError("unexpected call %s %s" % (method, path))

    def _main(self, advance):
        """main's runs as they stand: a read for main moves the script on; a read on a PR head only looks."""
        if advance or self._main_now is None:
            now = self.script[0] if self.script else self.runs
            if advance and len(self.script) > 1:
                now = self.script.pop(0)
            if not advance:
                return now
            self._main_now = now
        return self._main_now

    def _pf_runs(self, sha):
        if self.pf is None:   # one completed success pull_request run on a PR head
            return [_pfrun(sha, "completed", "success")] if sha.lower() in self._heads else []
        if self._pf_now is None:
            self._pf_now = self.pf.pop(0) if len(self.pf) > 1 else self.pf[0]
        return self._pf_now

    def _checks(self, sha, page):
        """commits/<sha>/check-runs: one GitHub Actions check run for each run on `sha`, details_url naming its run."""
        on = [(r, WORKFLOW) for r in self._main(sha.lower() not in self._heads)] + [(r, WORKFLOW) for r in self.gate_runs]
        on += [(r, PHONE_FIT) for r in self._pf_runs(sha)]
        picked = [(r, wf) for r, wf in on if r["head_sha"].lower().startswith(sha.lower())] + self.misfile.get(sha, [])
        checks = []
        for r, wf in picked:
            self._by_id[r["id"]] = dict(r, path=".github/workflows/" + wf)
            checks.append({"id": r["id"] * 10, "name": "a job of " + wf, "status": r["status"], "conclusion": r["conclusion"],
                           "details_url": "https://github.com/o/r/actions/runs/%d/job/%d" % (r["id"], r["id"] * 10),
                           "check_suite": {"id": r.get("check_suite_id", 1)}, "app": {"slug": "github-actions"}})
        checks += self.blind.get(sha, [])
        per = self.checks_per_page or max(len(checks), 1)
        return {"total_count": len(checks), "check_runs": checks[(page - 1) * per:page * per]}

    def merged(self):
        return [c for c in self.calls if c[0] == "PUT"]

    def comments(self):
        return [c for c in self.calls if c[0] == "POST"]


def _try_one(fake, **kw):
    try:
        guard(fake, 473, sleep=lambda s: None, log=lambda *a: None, **kw)
        return None
    except Refused as e:
        return str(e)


def cases(main_check=check_main, clean=disarm):
    """-> list of (name, ok, detail). Every case states what must and must not happen."""
    out = []

    def _try(fake, **kw):
        return _try_one(fake, clean=clean, **kw)

    def case(name, ok, detail=""):
        out.append((name, bool(ok), detail))

    f = Fake()
    err = _try(f, main_check=main_check)
    m = f.merged()
    case("green Gate + green main merges (squash, pinned to the head)",
         err is None and len(m) == 1 and m[0][2]["merge_method"] == "squash" and m[0][2]["sha"] == HEAD
         and m[0][2]["commit_title"].endswith("(#473)") and not f.comments(), err or "")

    f = Fake(runs=RED)
    err = _try(f, main_check=main_check)
    case("red main refuses, and nothing is merged or commented", err and "failure" in err and "39559284220" in err
         and not f.merged() and not f.comments(), err or "MERGED")

    f = Fake(runs=GOING)
    err = _try(f, main_check=main_check)
    case("main in progress refuses (never assumed green)", err and "in_progress" in err and not f.merged(), err or "MERGED")

    f = Fake(runs=CANCELLED)
    err = _try(f, main_check=main_check)
    case("main cancelled refuses", err and "cancelled" in err and not f.merged(), err or "MERGED")

    f = Fake(runs=NOISE)
    err = _try(f, main_check=main_check)
    case("a red PR run and a red scheduled run are not main's full run", err is None and len(f.merged()) == 1, err or "")

    f = Fake(runs=[])
    err = _try(f, main_check=main_check)
    case("no main run at all refuses", err and not f.merged(), err or "MERGED")

    f = Fake(gate=GATE_RED)
    err = _try(f, main_check=main_check)
    case("red Gate refuses", err and "Gate" in err and not f.merged(), err or "MERGED")

    f = Fake(gate=GATE_RED, runs=RED)
    err = _try(f, main_check=main_check, override="Jon, 21 Oct 2026: merge it")
    case("red Gate refuses even with --override (no comment, no merge)", err and "Gate" in err and not f.merged() and not f.comments(), err or "MERGED")

    f = Fake(gate=GATE_GOING)
    err = _try(f, main_check=main_check)
    case("Gate still running refuses", err and not f.merged(), err or "MERGED")

    f = Fake(gate=GATE_RERUN)
    err = _try(f, main_check=main_check)
    case("a rerun Gate that passed counts (newest Gate check wins)", err is None and len(f.merged()) == 1, err or "")

    f = Fake(runs=RED)
    err = _try(f, main_check=main_check, override="Jon, 21 Oct 2026: timings job only")
    c = f.comments()
    case("--override on red main writes the ruling as a PR comment, then merges",
         err is None and len(c) == 1 and "Jon, 21 Oct 2026: timings job only" in c[0][2]["body"] and "39559284220" in c[0][2]["body"]
         and len(f.merged()) == 1 and f.calls.index(c[0]) < f.calls.index(f.merged()[0]), err or "")

    f = Fake(runs=RED)
    err = _try(f, main_check=main_check, override="   ")
    case("an empty --override ruling is refused", err and not f.merged() and not f.comments(), err or "MERGED")

    f = Fake(pr=dict(PR_OPEN, state="closed", merged=True))
    err = _try(f, main_check=main_check)
    case("an already-merged PR is refused", err and not f.merged(), err or "MERGED")

    f = Fake(pr=dict(PR_OPEN, base={"ref": "other"}))
    err = _try(f, main_check=main_check)
    case("a PR not aimed at main is refused", err and not f.merged(), err or "MERGED")

    f = Fake(script=[GOING, GREEN])
    err = _try(f, main_check=main_check, wait=120)
    case("--wait: main in progress, then green, merges", err is None and len(f.merged()) == 1, err or "")

    f = Fake(script=[GOING])
    err = _try(f, main_check=main_check, wait=0)
    case("--wait 0 on a run in progress refuses at once", err and not f.merged(), err or "MERGED")

    f = Fake(script=[RED])
    err = _try(f, main_check=main_check, wait=120)
    case("--wait never waits out a red main", err and "failure" in err and not f.merged(), err or "MERGED")
    # ---- the jobs of main's newest run (22 Oct 2026: a run's own status is not trusted alone) ----
    f = Fake(jobs=[JOBS_OPEN])
    err = _try(f, main_check=main_check)
    case("(i) run completed/success but jobs queued or in progress refuses as not finished, naming them",
         err and "not finished" in err and "Content verifiers 10 (in_progress)" in err and "Tier 4 layer A (queued)" in err
         and not f.merged(), err or "MERGED")

    f = Fake(jobs_script=[[JOBS_OPEN], [JOBS_OK]])
    err = _try(f, main_check=main_check, wait=120)
    case("(i) --wait: jobs still open, then done, merges", err is None and len(f.merged()) == 1, err or "")

    f = Fake(jobs=[JOBS_OPEN])
    err = _try(f, main_check=main_check, wait=0)
    case("(i) --wait 0 on open jobs refuses at once (a job record never closed ends the wait in a refusal, not a hang)",
         err and "not finished" in err and not f.merged(), err or "MERGED")

    f = Fake(jobs_script=[[JOBS_RED]])
    err = _try(f, main_check=main_check, wait=120)
    case("(ii) run completed/success with one job failed refuses red, and --wait does not wait it out",
         err and "Content verifiers 4 (failure)" in err and "not finished" not in err and not f.merged(), err or "MERGED")

    for concl in ("cancelled", "timed_out", "action_required"):
        f = Fake(jobs=[JOBS_OK + [_job("Z", concl=concl)]])
        err = _try(f, main_check=main_check)
        case("(ii) a %s job refuses" % concl, err and concl in err and not f.merged(), err or "MERGED")

    f = Fake(jobs=[JOBS_SKIPPED])
    err = _try(f, main_check=main_check)
    case("(iii) skipped and neutral jobs beside successes pass", err is None and len(f.merged()) == 1, err or "")

    f = Fake(jobs=[[]])
    err = _try(f, main_check=main_check)
    case("(iv) an empty jobs list refuses", err and "no jobs" in err and not f.merged(), err or "MERGED")

    f = Fake(jobs_error=True)
    err = _try(f, main_check=main_check)
    case("(iv) a jobs call that errors refuses (never assumed green)", err and "could not be read" in err and not f.merged(), err or "MERGED")

    f = Fake(jobs=[JOBS_OK[:2], JOBS_OK[2:] + [_job("Page two", concl="failure")]])
    err = _try(f, main_check=main_check)
    case("(v) jobs over two pages are both read (a failure on page 2 is seen)", err and "Page two (failure)" in err and not f.merged(), err or "MERGED")

    f = Fake(jobs=[JOBS_OK[:2], JOBS_OK[2:]])
    err = _try(f, main_check=main_check)
    jobs_calls = [c for c in f.calls if "/jobs" in c[1]]
    case("(v) two pages, all green, merges having read both pages", err is None and len(f.merged()) == 1 and len(jobs_calls) >= 2, err or "")

    f = Fake(jobs=[JOBS_OK], max_per_page=50)
    err = _try(f, main_check=main_check)
    case("(v) jobs read 50 a page: a main run GitHub cannot list 100 a page (502, 27 Oct 2026) is read and merges",
         err is None and len(f.merged()) == 1, err or "")

    f = Fake(jobs=[JOBS_OPEN])
    err = _try(f, main_check=main_check, override="Jon, 22 Oct 2026: job record stuck")
    c = f.comments()
    case("--override on open jobs waives (b) only: the comment names the jobs, then it merges",
         err is None and len(c) == 1 and "Content verifiers 10 (in_progress)" in c[0][2]["body"] and len(f.merged()) == 1, err or "")

    f = Fake(jobs=[JOBS_OPEN], gate=GATE_RED)
    err = _try(f, main_check=main_check, override="Jon, 22 Oct 2026: x")
    case("--override never waives a red Gate (open jobs)", err and "Gate" in err and not f.merged() and not f.comments(), err or "MERGED")
    # ---- GATE-FIX (Jon, 2 Nov 2026) ----
    f = Fake(commits=UNRUN_MERGE)
    err = _try(f, main_check=main_check)
    case("(b') a merge with no run of its own refuses, though the run before it is green (#631, 34bac35)",
         err and "no check-site run of its own" in err and "bbbbbbb" in err and not f.merged(), err or "MERGED")

    f = Fake(commits=BOT_ON_TOP)
    err = _try(f, main_check=main_check)
    case("(b') bot skip-marker commits on top of a green merge: the merge's run is judged, and it merges",
         err is None and len(f.merged()) == 1, err or "")

    f = Fake(commits=PERSON_MARKED)
    err = _try(f, main_check=main_check)
    case("(b') a person's commit with a skip marker is not passed over as a bot commit: no run, refused",
         err and "eeeeeee" in err and not f.merged(), err or "MERGED")

    f = Fake(commits=QUEUE_ONLY)
    err = _try(f, main_check=main_check)
    case("(b') MERGE-GUARD-QUEUE: a person's skip-marker commit touching only docs/queue/ is passed over; the merge's run is judged",
         err is None and len(f.merged()) == 1, err or "")

    f = Fake(commits=QUEUE_PLUS)
    err = _try(f, main_check=main_check)
    case("(b') MERGE-GUARD-QUEUE: a skip-marker commit touching docs/queue/ and another path is not passed over: refused",
         err and "fffffff" in err and not f.merged(), err or "MERGED")

    f = Fake(commits=QUEUE_BLIND)
    err = _try(f, main_check=main_check)
    case("(b') MERGE-GUARD-QUEUE: a skip-marker commit whose files cannot be read is not passed over: refused",
         err and "fffffff" in err and not f.merged(), err or "MERGED")

    f = Fake(commits=QUEUE_MOVED)
    err = _try(f, main_check=main_check)
    case("(b') MERGE-GUARD-QUEUE: a file moved into docs/queue/ from another path is not queue-only: refused",
         err and "fffffff" in err and not f.merged(), err or "MERGED")

    f = Fake(commits_error=True)
    err = _try(f, main_check=main_check)
    case("(b') main's commits unreadable refuses (never assumed green)", err and "could not be read" in err and not f.merged(),
         err or "MERGED")

    f = Fake(pr=MARKED_PR)
    err = _try(f, main_check=main_check)
    m = f.merged()
    put = m[0][2] if m else {}
    case("(a) every skip marker in the PR's title and body is disarmed in the squash title and message, its words kept",
         err is None and len(m) == 1 and not has_skip_marker(put.get("commit_title")) and not has_skip_marker(put.get("commit_message"))
         and "(skip ci)" in put.get("commit_message", "") and "(CI Skip)" in put.get("commit_message", "")
         and "skip-checks true" in put.get("commit_message", "") and put.get("commit_title", "").endswith("(#473)"),
         err or repr(put.get("commit_message")))
    out += phone_fit_cases(main_check)
    return out


def phone_fit_cases(main_check=check_main, phone_check=check_phone_fit):
    """(a') PHONE-FIT-CHANGED-GAMES, 22 Nov 2026: the PR head's phone-fit run, waited for and judged as the Gate is."""
    out = []

    def case(name, ok, detail=""):
        out.append((name, bool(ok), detail))

    def go(fake, wait=0, **kw):
        c, logs = Clock(), []
        try:
            guard(fake, 473, wait=wait, main_check=main_check, sleep=c.sleep, clock=c, log=logs.append,
                  phone_check=phone_check, **kw)
            return None, c, logs
        except Refused as e:
            return str(e), c, logs

    ok, red, going, queued = (_pfrun(HEAD, "completed", "success"), _pfrun(HEAD, "completed", "failure"),
                              _pfrun(HEAD, "in_progress", None), _pfrun(HEAD, "queued", None))
    f = Fake(pf=[[red]])
    err, c, _ = go(f, wait=3600)
    case("(a') a red phone-fit run on the head refuses at once (never waited out), nothing merged",
         err and "phone-fit" in err and "failure" in err and not f.merged() and c.t == 0, err or "MERGED")
    f = Fake(pf=[[red]])
    err, c, _ = go(f, override="Jon, 22 Nov 2026: merge it")
    case("(a') a red phone-fit run refuses even with --override (no comment, no merge)",
         err and "phone-fit" in err and not f.merged() and not f.comments(), err or "MERGED")
    f = Fake(pf=[[]])
    err, c, _ = go(f)
    case("(a') no phone-fit run on the head yet (not started): refused with --wait 0, never green",
         err and "no phone-fit run" in err and "not finished" in err and not f.merged(), err or "MERGED")
    f = Fake(pf=[[], [queued], [going], [ok]])
    err, c, logs = go(f, wait=3600)
    case("(a') not started, then queued, then running, then green: waited for within --wait, then merges",
         err is None and len(f.merged()) == 1 and c.slept == 3 and any("no phone-fit run" in l for l in logs), err or repr(logs))
    f = Fake(pf=[[going]])
    err, c, _ = go(f, wait=120)
    case("(a') a phone-fit run that never finishes: refused when --wait runs out, naming it",
         err and "in_progress" in err and "not finished" in err and not f.merged() and c.t >= 120, err or "MERGED")
    f = Fake(pf=[[ok]])
    err, c, logs = go(f, wait=3600)
    case("(a') a run that measured nothing (no game or shared path changed) is a success: merges with no wait",
         err is None and len(f.merged()) == 1 and c.t == 0 and not [l for l in logs if not l.startswith("warning:")], err or repr(logs))
    f = Fake(pf=[[_pfrun(HEAD, "completed", "success", i=45000000001), _pfrun(HEAD, "completed", "failure", i=45000000009)]])
    err, c, _ = go(f)
    case("(a') the newest run on the head wins: a red rerun after a green one refuses",
         err and "45000000009" in err and not f.merged(), err or "MERGED")
    f = Fake(pf=[[_pfrun(HEAD, "completed", "failure", i=45000000001), _pfrun(HEAD, "completed", "success", i=45000000009)]])
    err, c, _ = go(f)
    case("(a') ... and a green rerun after a red one merges", err is None and len(f.merged()) == 1, err or "")
    f = Fake(pf=[[_pfrun("9" * 40, "completed", "success"), _pfrun(HEAD, "completed", "failure", i=45000000009)]])
    err, c, _ = go(f)
    case("(a') a green run on another commit never counts for this head", err and "failure" in err and not f.merged(), err or "MERGED")
    f = Fake(pf=[[_pfrun(HEAD, "completed", "success", event="push")]])
    err, c, _ = go(f)
    case("(a') a push run on the head commit is not the PR's run: not green", err and "no phone-fit run" in err
         and not f.merged(), err or "MERGED")
    return out


# ---- the watch (CLOUD-LEAN): main's run on one commit. W is the watched commit; GREEN's runs are on another (a * 40). ----
W = "f" * 40
SQUASH = "m" * 40   # Fake's merge answers with this squash commit


def _wrun(status, concl, sha=W, event="push", branch="main"):
    return _run(41615387944, event, status, concl, "2026-11-03T09:40:00Z", branch, sha)


W_GREEN = [_wrun("completed", "success")] + GREEN
W_GOING = [_wrun("in_progress", None)] + GREEN
W_RED = [_wrun("completed", "failure")] + GREEN
W_CANCELLED = [_wrun("completed", "cancelled")] + GREEN
W_NONE = GREEN                                                                   # main has runs, none on W
W_PR_ONLY = [_wrun("completed", "success", event="pull_request", branch="claude/x")] + GREEN   # not main's run
M_GREEN = [_wrun("completed", "success", sha=SQUASH)] + GREEN
M_RED = [_wrun("completed", "failure", sha=SQUASH)] + GREEN


class Clock:
    """A clock that moves only when the code under test sleeps, so a 3600 s wait takes no time."""
    def __init__(self):
        self.t, self.slept = 0.0, 0

    def __call__(self):
        return self.t

    def sleep(self, s):
        self.t += s
        self.slept += 1


def head_literally(api):
    """The planted default (the spec before Amendment 2): main's head as it is, a bot skip-marker commit included.
    Errors are handled as newest_merge() handles them, so only the choice of commit differs."""
    try:
        commits = api("GET", "%s/commits?sha=main&per_page=50" % R)
    except Refused as e:
        return None, "main's commits could not be read (%s)" % e
    return commits[0]["sha"], None


def watch_cases(state=watch_state, pick=newest_merge):
    """-> list of (name, ok, detail): the four outcomes, the waits, the default commit, and merge --watch."""
    out = []

    def case(name, ok, detail=""):
        out.append((name, bool(ok), detail))

    def watch(fake, wait=0, sha=W):
        c = Clock()
        code, line = watch_main(fake, sha, wait, state=state, sleep=c.sleep, clock=c)
        return code, line, c

    code, line, _ = watch(Fake(runs=W_GREEN, jobs=[JOBS_SKIPPED]))
    case("[watch] GREEN: run completed success, every job finished in success/skipped/neutral, exit 0",
         code == 0 and line == "main fffffff run 41615387944: GREEN", "%s %s" % (code, line))

    code, line, c = watch(Fake(script=[W_NONE, W_GOING, W_GREEN]), wait=3600)
    case("[watch] GREEN after waiting: no run registered yet, then running, then green (a fresh squash commit)",
         code == 0 and line.endswith(": GREEN") and c.slept == 2, "%s %s slept %d" % (code, line, c.slept))

    code, line, c = watch(Fake(runs=W_RED, jobs=[JOBS_RED]), wait=3600)
    case("[watch] RED names the failed job, exit 1, and a red run is not waited out",
         code == 1 and line == "main fffffff run 41615387944: RED: Content verifiers 4" and c.slept == 0,
         "%s %s slept %d" % (code, line, c.slept))

    code, line, _ = watch(Fake(runs=W_GREEN, jobs=[JOBS_RED]))
    case("[watch] RED: a run reading success with a failed job is red, not green",
         code == 1 and line.endswith("RED: Content verifiers 4"), "%s %s" % (code, line))

    code, line, _ = watch(Fake(runs=W_CANCELLED, jobs=[JOBS_OK + [_job("Content verifiers 7", concl="cancelled")]]))
    case("[watch] RED: a cancelled run names its cancelled job", code == 1 and line.endswith("RED: Content verifiers 7"),
         "%s %s" % (code, line))

    code, line, _ = watch(Fake(runs=W_CANCELLED, jobs=[JOBS_OK]))
    case("[watch] RED: a run that ended cancelled with no failed job listed still reads red",
         code == 1 and line.endswith("RED: run cancelled"), "%s %s" % (code, line))

    code, line, _ = watch(Fake(runs=W_GOING))
    case("[watch] NOT FINISHED: run in progress, --wait 0, exit 1",
         code == 1 and line == "main fffffff: NOT FINISHED after 0s", "%s %s" % (code, line))

    code, line, c = watch(Fake(runs=W_GREEN, jobs=[JOBS_OPEN]), wait=120)
    case("[watch] NOT FINISHED: run reads success while jobs still run; waits the full --wait, never green",
         code == 1 and line == "main fffffff: NOT FINISHED after 120s" and c.slept == 4, "%s %s slept %d" % (code, line, c.slept))

    code, line, _ = watch(Fake(runs=W_GREEN, jobs_error=True))
    case("[watch] NOT FINISHED: jobs unreadable on a success run (never assumed green)",
         code == 1 and "NOT FINISHED" in line, "%s %s" % (code, line))

    code, line, _ = watch(Fake(runs=W_GREEN, jobs=[[]]))
    case("[watch] NOT FINISHED: a success run that lists no jobs", code == 1 and "NOT FINISHED" in line, "%s %s" % (code, line))

    code, line, _ = watch(Fake(runs=W_NONE))
    case("[watch] NO RUN FOUND: main has runs, none on this commit, exit 1",
         code == 1 and line == "main fffffff: NO RUN FOUND", "%s %s" % (code, line))

    code, line, c = watch(Fake(runs=W_PR_ONLY), wait=60)
    case("[watch] NO RUN FOUND: a pull-request run on the commit is not main's run (after waiting --wait)",
         code == 1 and line == "main fffffff: NO RUN FOUND" and c.slept == 2, "%s %s slept %d" % (code, line, c.slept))

    code, line, _ = watch(Fake(runs=W_GREEN, jobs=[JOBS_OK]), sha="fffffff")
    case("[watch] a short sha (7) is matched", code == 0 and line.endswith(": GREEN"), "%s %s" % (code, line))

    # ---- the default commit (Amendment 2, Jon 3 Nov 2026): main's newest merge, as (b') picks it ----
    def default(fake, wait=0):
        c = Clock()
        return watch_cmd(fake, "", wait, pick=pick, state=state, sleep=c.sleep, clock=c)

    code, line, err = default(Fake(commits=BOT_ON_TOP, runs=GREEN, jobs=[JOBS_OK]))
    case("[watch] default: a head that is a [skip ci] bot commit still reports the merge's run",
         code == 0 and not err and line == "main aaaaaaa run 39559008796: GREEN", "%s %s" % (code, line))

    code, line, err = default(Fake(commits=COMMITS, runs=GREEN, jobs=[JOBS_OK]))
    case("[watch] default: a head that is the merge itself reports its run",
         code == 0 and not err and line == "main aaaaaaa run 39559008796: GREEN", "%s %s" % (code, line))

    code, line, err = default(Fake(commits=UNRUN_MERGE, runs=GREEN, jobs=[JOBS_OK]))
    case("[watch] default: a merge with no run of its own is NO RUN FOUND, never the run before it (#631)",
         code == 1 and line == "main bbbbbbb: NO RUN FOUND", "%s %s" % (code, line))

    code, line, err = default(Fake(commits_error=True, runs=GREEN))
    case("[watch] default: main's commits unreadable exits 2, said on stderr (never a guess)",
         code == 2 and err and "could not be read" in line, "%s %s %s" % (code, err, line))

    for runs, want, label in ((M_GREEN, 0, "GREEN"), (M_RED, 1, "RED: Content verifiers 4")):
        # the guard reads main's green run's jobs first, then the watch reads the squash run's
        f, lines, c = Fake(runs=runs, jobs_script=[[JOBS_OK], [JOBS_RED] if want else [JOBS_OK]]), [], Clock()
        code = merge_and_report(f, 473, wait=600, watch=True, out=lines.append, sleep=c.sleep, clock=c, state=state)
        case("[watch] merge --watch: merged once, then the squash commit's run, %s, is the last line (exit %d)" % (label, want),
             code == want and len(f.merged()) == 1 and lines[0].startswith("MERGED #473")
             and lines[-1] == "main mmmmmmm run 41615387944: %s" % label, "%s %s" % (code, lines))

    f, lines = Fake(runs=M_GREEN), []
    code = merge_and_report(f, 473, out=lines.append)
    case("[watch] merge without --watch prints as before and watches nothing",
         code == 0 and len(lines) == 2 and lines[1].startswith("Now wait for main's run"), "%s %s" % (code, lines))
    return out


# ---- MERGE-PR-ROBUST (17 Nov 2026): GitHub's 5xx, a PR head that has not caught up with a push, a run not registered yet ----
E502 = "gh: Server Error (HTTP 502)"
E404 = "gh: Not Found (HTTP 404)"
OLD = "c08a613" + "0" * 33   # #802: the head GitHub still reported, its Gate failed, after the fix was pushed
PR_OLD = dict(PR_OPEN, head={"sha": OLD, "ref": "claude/x"})
PR_NEW = dict(PR_OPEN, head={"sha": HEAD, "ref": "claude/x"})
M_GOING = [_wrun("in_progress", None, sha=SQUASH)] + GREEN


def old_api(call, sleep=None, log=None):
    """The planted fault: gh_api before MERGE-PR-ROBUST. One try, and every failure a plain Refused."""
    def api(method, path, **fields):
        try:
            return call(method, path, **fields)
        except Refused as e:
            raise Refused(str(e))
    return api


def naive_retry(call, sleep=time.sleep, log=None):
    """The planted fault: a retry that re-sends any call (PUT and POST too) on any failure (4xx too)."""
    def api(method, path, **fields):
        for attempt in range(len(RETRY_BACKOFF_S) + 1):
            try:
                return call(method, path, **fields)
            except Refused:
                if attempt == len(RETRY_BACKOFF_S):
                    raise
                sleep(RETRY_BACKOFF_S[attempt])
    return api


def plain_parse(method, path, text):
    """The planted fault: gh_raw's reply handling before MERGE-PR-JSON. A malformed reply raises ValueError."""
    return json.loads(text) if text.strip() else {}


def robust_cases(retry=with_retry, sizes=JOBS_SIZES, use_head=True, grace=REGISTER_GRACE_S, parse=parse_reply):
    """-> list of (name, ok, detail, plants): `plants` names the planted faults the case must catch (selftest())."""
    out = []

    def case(name, ok, detail, *plants):
        out.append((name, bool(ok), detail, set(plants)))

    def main_check(api):
        return check_main(api, jobs_of=lambda a, rid: run_jobs(a, rid, sizes=sizes))

    def try_guard(fake, wait=0, head=None, local=no_local):
        c, logs = Clock(), []
        if not use_head:
            head, local = None, no_local
        try:
            guard(retry(fake, sleep=c.sleep), 473, wait=wait, main_check=main_check, sleep=c.sleep, clock=c,
                  log=logs.append, head=head, local=local)
            return None, c, logs
        except Refused as e:
            return str(e), c, logs

    def jobs_calls(fake, per=None):
        return [x for x in fake.calls if "/jobs" in x[1] and (per is None or "per_page=%d&" % per in x[1])]

    f = Fake(faults=[["GET", "/jobs?per_page=50&page=1", 1, E502]])
    err, c, _ = try_guard(f)
    case("[robust] one 502 on the jobs' page 1, then success: retried after 5 s, merges", err is None and len(f.merged()) == 1
         and len(jobs_calls(f)) == 2 and c.t == 5, err or "jobs calls %d, t %s" % (len(jobs_calls(f)), c.t), "retry")

    f = Fake(faults=[["GET", "/jobs?per_page=50&", None, E502]])
    err, c, _ = try_guard(f)
    case("[robust] 502 on every try at 50 a page, success at 25: read at 25, merges", err is None and len(f.merged()) == 1
         and len(jobs_calls(f, 50)) == 4 and len(jobs_calls(f, 25)) == 1 and not jobs_calls(f, 13),
         err or "calls %s" % [x[1] for x in jobs_calls(f)], "retry", "sizes")

    f = Fake(faults=[["GET", "/jobs", None, E502]])
    err, c, _ = try_guard(f)
    case("[robust] 502 forever on the jobs: 4 tries at each of 50, 25 and 13, then refused naming the 502, nothing merged",
         err and "HTTP 502" in err and "after 4 attempts" in err and len(jobs_calls(f)) == 12
         and [int(x[1].split("per_page=")[1].split("&")[0]) for x in jobs_calls(f)] == [50] * 4 + [25] * 4 + [13] * 4
         and not f.merged(), err or "MERGED", "retry", "sizes")

    f = Fake(faults=[["GET", "/check-runs", 4, E502]])
    err, c, logs = try_guard(f, wait=600)
    case("[robust] a 502 that outlasts the retries on one poll is waited on within --wait (never red), then merges",
         err is None and len(f.merged()) == 1 and any(l.startswith("waiting: GitHub HTTP 502 reading ") for l in logs),
         err or repr(logs), "retry")

    f = Fake(faults=[["GET", "/check-runs", None, E502]])
    err, c, _ = try_guard(f, wait=0)
    case("[robust] --wait 0 and a 502 that outlasts the retries: refused, naming it", err and "HTTP 502" in err
         and not f.merged(), err or "MERGED")

    f = Fake(faults=[["GET", "/commits/%s/check-runs" % ("a" * 40), 1, E502]], runs=RED)   # main's runs, read by runs_on()
    err, c, _ = try_guard(f, wait=600)
    case("[robust] a 502, then a red main: still refused red, not waited out", err and "failure" in err and not f.merged()
         and c.t == 5, err or "MERGED")

    f = Fake(faults=[["PUT", "/merge", None, E502]])
    err, c, _ = try_guard(f)
    case("[robust] a 502 on the merge PUT: sent once, never retried, refused", err and "not retried" in err
         and len(f.merged()) == 1, err or "MERGED", "naive")

    f = Fake(runs=RED, faults=[["POST", "/comments", None, E502]])
    c = Clock()
    try:
        guard(retry(f, sleep=c.sleep), 473, override="Jon, 17 Nov 2026: x", main_check=main_check, sleep=c.sleep, clock=c,
              log=lambda *a: None)
        err = None
    except Refused as e:
        err = str(e)
    case("[robust] a 502 on the override's POST: sent once, never retried, refused, nothing merged",
         err and len(f.comments()) == 1 and not f.merged(), err or "MERGED", "naive")

    f = Fake(faults=[["GET", "/jobs", None, E404]])
    err, c, _ = try_guard(f, wait=600)
    case("[robust] a 404 on the jobs: never retried, refused at once", err and "HTTP 404" in err and len(jobs_calls(f)) == 1
         and c.t == 0 and not f.merged(), err or "MERGED", "naive")

    f = Fake(pr_script=[PR_OLD, PR_OLD, PR_NEW], gates={OLD: GATE_OK, HEAD: GATE_OK})
    err, c, logs = try_guard(f, wait=600, head=HEAD)
    m = f.merged()
    case("[robust] --head: PR head stale for two polls, then caught up: waits, merges on the new head's green Gate",
         err is None and len(m) == 1 and m[0][2]["sha"] == HEAD and c.slept == 2
         and "waiting: PR head c08a613 has not caught up with 0ba5dc1" in logs
         and not [x for x in f.calls if OLD in x[1]], err or repr(logs), "head")

    f = Fake(pr_script=[PR_OLD, PR_OLD, PR_NEW], gates={OLD: GATE_RED, HEAD: GATE_OK})
    err, c, logs = try_guard(f, wait=600, head=HEAD[:7])
    m = f.merged()
    case("[robust] --head: a red Gate on the stale head is never judged: waits, merges on the new head",
         err is None and len(m) == 1 and m[0][2]["sha"] == HEAD, err or repr(logs), "head")

    f = Fake(pr_script=[PR_OLD], gates={OLD: GATE_OK})
    err, c, _ = try_guard(f, wait=120, head=HEAD)
    case("[robust] --head: a head that never catches up is refused when --wait runs out, nothing judged or merged",
         err and "has not caught up with 0ba5dc1" in err and c.t >= 120 and not f.merged()
         and not [x for x in f.calls if "/check-runs" in x[1]], err or "MERGED", "head")

    f = Fake(pr_script=[PR_OLD, PR_NEW], gates={OLD: GATE_RED, HEAD: GATE_OK})
    err, c, logs = try_guard(f, wait=600, local=lambda ref: HEAD if ref == "claude/x" else None)
    m = f.merged()
    case("[robust] no --head, the checkout on the PR's branch: its HEAD is expected, said in the first log line",
         err is None and len(m) == 1 and m[0][2]["sha"] == HEAD and logs and logs[0].startswith("expected head 0ba5dc1"),
         err or repr(logs), "head")

    f = Fake(pr_script=[PR_NEW])
    err, c, logs = try_guard(f, local=lambda ref: None)
    case("[robust] no --head, the checkout on another branch: nothing expected, as before",
         err is None and len(f.merged()) == 1 and not [l for l in logs if l.startswith("expected head")], err or repr(logs))

    # Each script entry is one read of main's runs: before the merge, check_main() and check_nightly() each read once.
    def watch_merge(script, wait=0):
        f, lines, c = Fake(script=script), [], Clock()
        code = merge_and_report(retry(f, sleep=c.sleep), 473, wait=wait, watch=True, out=lines.append, sleep=c.sleep,
                                clock=c, log=lambda *a: None, grace=grace)
        return code, lines, c, f

    code, lines, c, f = watch_merge([GREEN, GREEN, GREEN, GREEN, M_GREEN])
    case("[robust] merge --watch, --wait 0: the squash commit's run registers after 60 s: GREEN, not NO RUN FOUND",
         code == 0 and len(f.merged()) == 1 and lines[-1] == "main mmmmmmm run 41615387944: GREEN" and c.t == 60,
         "%s %s t %s" % (code, lines, c.t), "grace")

    code, lines, c, f = watch_merge([GREEN])
    case("[robust] merge --watch, --wait 0: no run after the %d s grace: NO RUN FOUND" % REGISTER_GRACE_S,
         code == 1 and lines[-1] == "main mmmmmmm: NO RUN FOUND" and c.t == REGISTER_GRACE_S,
         "%s %s t %s" % (code, lines, c.t), "grace")

    code, lines, c, f = watch_merge([GREEN, GREEN, GREEN, M_GOING])
    case("[robust] the grace waits for a run to register, never for it to finish (--wait governs that)",
         code == 1 and lines[-1] == "main mmmmmmm: NOT FINISHED after 30s", "%s %s t %s" % (code, lines, c.t))

    code, lines, c, f = watch_merge([GREEN, GREEN, GREEN, M_GREEN], wait=3600)
    case("[robust] a --wait longer than the grace is unchanged", code == 0 and c.t == 30, "%s %s t %s" % (code, lines, c.t))

    f = Fake(faults=[["GET", "/git/ref/heads/main", None, E502]], runs=M_GREEN)
    lines, c = [], Clock()
    code = merge_and_report(retry(f, sleep=c.sleep), 473, wait=0, watch=True, out=lines.append, sleep=c.sleep, clock=c,
                            log=lambda *a: None, grace=grace)
    case("[robust] main's head unreadable after the merge: the merge is still reported, then the watch's line",
         code == 0 and lines[0].startswith("MERGED #473") and "unread" in lines[0]
         and lines[-1] == "main mmmmmmm run 41615387944: GREEN", "%s %s" % (code, lines))

    # MERGE-PR-JSON: a malformed reply. Each fake call feeds scripted stdout through `parse`, as gh_raw does; the
    # behaviour before raises ValueError, caught here so the plant fails the case and never the selftest.
    cut, jpath = '{"sha": "abc", "state', R + "/pulls/473"

    def scripted(*replies):
        left = list(replies)

        def call(method, path, **fields):
            call.n += 1
            return parse(method, path, left.pop(0))
        call.n = 0
        return call

    try:
        parse("GET", jpath, cut)
        ok, detail = False, "no exception"
    except Transient as e:
        ok, detail = e.status == "malformed reply", "status %r" % e.status
    except Exception as e:
        ok, detail = False, "%s: %s" % (type(e).__name__, e)
    case("[json] a cut-off reply is Transient, status \"malformed reply\"", ok, detail, "json")

    f, c = scripted(cut, '{"sha": "abc"}'), Clock()
    try:
        got = with_retry(f, sleep=c.sleep)("GET", jpath)
        ok, detail = got == {"sha": "abc"} and f.n == 2 and c.slept == 1 and c.t == 5, "%r, calls %d, t %s" % (got, f.n, c.t)
    except Exception as e:
        ok, detail = False, "%s: %s" % (type(e).__name__, e)
    case("[json] a GET whose first reply is cut off, then a whole one: read again after 5 s, 2 calls", ok, detail, "json")

    f, c = scripted(cut), Clock()
    try:
        with_retry(f, sleep=c.sleep)("PUT", jpath + "/merge")
        ok, detail = False, "no exception"
    except Exception as e:
        ok = (isinstance(e, Refused) and not isinstance(e, Transient) and "never re-sent" in str(e) and f.n == 1
              and c.slept == 0)
        detail = "%s: %s, calls %d, sleeps %d" % (type(e).__name__, e, f.n, c.slept)
    case("[json] a PUT whose reply is cut off: sent once, never re-sent, a Refused that is not Transient", ok, detail,
         "json")

    try:
        got = [parse("GET", jpath, t) for t in ("", "  \n", '{"sha": "abc", "n": [1, 2]}')]
        ok, detail = got == [{}, {}, {"sha": "abc", "n": [1, 2]}], repr(got)
    except Exception as e:
        ok, detail = False, "%s: %s" % (type(e).__name__, e)
    case("[json] an empty or blank reply is {}; a whole reply is returned unchanged", ok, detail)

    for text, want in ((E502, "HTTP 502"), ("gh: HTTP 503: Service Unavailable", "HTTP 503"),
                       ("Post https://api.github.com/x: read tcp: connection reset by peer", "connection reset"),
                       ("gh: Server Error", "server error")):
        e = classify("GET", "p", text)
        case("[robust] classify: %r is Transient (%s)" % (text, want), isinstance(e, Transient) and e.status == want, repr(e))
    for text in (E404, "gh: Forbidden (HTTP 403)", "gh: Validation Failed (HTTP 422)", "unknown flag"):
        e = classify("GET", "p", text)
        case("[robust] classify: %r is not Transient" % text, isinstance(e, Refused) and not isinstance(e, Transient), repr(e))
    return out


# ---- MERGE-GUARD (27 Nov 2026), (a''): the record of 26 Nov 2026. #930's head 8cd19935 had its check-site and phone-fit
# runs created at 17:16:26Z. #927 (the large-screen layer) squash-merged to main as e72faba at 17:35:08Z. The Gate check on
# 8cd19935 started at 17:37:25Z (the Gate is the run's last job) and #930 merged at 17:52:57Z, on a Gate that never held
# #927. Ids, shas and those times are GitHub's; the other times below are set for each case. ----
F_HEAD = "8cd19935f8aed622a802a80c9a86b99e7aee3ad5"
F_M = "e72faba7f2df78c9f168359d3106b1aa45304f62"        # #927's squash commit
F_M_AT = "2026-11-26T17:35:08Z"
F_BEFORE, F_AFTER = "2026-11-26T17:16:26Z", "2026-11-26T17:40:00Z"   # a run created before M, and one after
F_PREV = "a55da6b78947b7ab03623df1db102dd627c1d51f"     # #928's squash commit, the merge before
F_SUITE = 124092601822
F_PR = dict(PR_OPEN, head={"sha": F_HEAD, "ref": "claude/base-60-list"}, title="BASE-60-LIST", body="Listing.")
F_TITLE = ("LARGE-SCREEN-LAYER: the shared large-screen layer, piloted on seven games (Shared tier: review, then Jon's "
           "merge) (#927)")
F_COMMITS = [_commit(F_M, F_TITLE + "\n\nThe layer.", when=F_M_AT),
             _commit(F_PREV, "CANON-PRIORITY: Jon's own classes second in canon 0.2 (#928)", when="2026-11-26T16:41:53Z")]
# main as it stood at 17:00Z: #928 the newest merge, the bot's timings commit (42270b2, 16:58:12Z) on top of it
F_BOTS = [_commit("42270b2f" + "0" * 32, "Record CI timings and repack (run 45861149266) [skip ci]", BOT, "2026-11-26T16:58:12Z"),
          F_COMMITS[1]]
F_MAIN = [_run(45868985623, "push", "completed", "success", "2026-11-26T17:35:12Z", sha=F_M),
          _run(45861149266, "push", "completed", "success", "2026-11-26T16:41:57Z", sha=F_PREV)]
F_DIVERGED = {F_M: "diverged", F_PREV: "diverged", F_BOTS[0]["sha"]: "diverged"}   # main was not merged into the branch


def _fgate(started="2026-11-26T17:37:25Z", status="completed", concl="success", suite=F_SUITE):
    g = {"id": 140080085797, "name": GATE, "status": status, "conclusion": concl, "started_at": started,
         "completed_at": "2026-11-26T17:37:28Z"}
    if suite is not None:
        g["check_suite"] = {"id": suite}
    return {"check_runs": [g, {"id": 140080000001, "name": "Plan", "status": "completed", "conclusion": "success",
                               "started_at": "2026-11-26T17:16:30Z", "check_suite": {"id": suite or 1}}]}


def _ffake(gate_at, pf_at, commits=F_COMMITS, compare=F_DIVERGED, gate=None, runs=F_MAIN, tie=True, **kw):
    """#930's PR with its check-site run created at `gate_at` and its phone-fit run at `pf_at`."""
    gr = dict(_run(45866316754, "pull_request", "completed", "success", gate_at, "claude/base-60-list", F_HEAD),
              check_suite_id=F_SUITE)
    # another run on the same head, in another check suite and created late: never the judged Gate's run
    other = dict(_run(45866999999, "pull_request", "completed", "success", "2026-11-26T17:50:00Z", "claude/base-60-list", F_HEAD),
                 check_suite_id=124099999999)
    pf = dict(_run(45866316762, "pull_request", "completed", "success", pf_at, "claude/base-60-list", F_HEAD),
              check_suite_id=124092601837)
    return Fake(pr=F_PR, gate=gate or _fgate(), runs=runs, commits=commits, compare=compare,
                gate_runs=[other, gr] if tie else [other], pf=[[pf]], **kw)


def fresh_cases(fresh=check_fresh):
    """(a'') MERGE-GUARD -> list of (name, ok, detail, plants): `plants` names the planted faults the case must catch."""
    out = []

    def case(name, ok, detail, *plants):
        out.append((name, bool(ok), detail, set(plants)))

    def go(fake, wait=0, **kw):
        c, logs = Clock(), []
        try:
            guard(fake, 930, wait=wait, sleep=c.sleep, clock=c, log=logs.append, fresh_check=fresh, **kw)
            return None, c
        except Refused as e:
            return str(e), c

    def read(fake, part):
        return [x for x in fake.calls if part in x[1]]

    said = ("main gained e72faba (LARGE-SCREEN-LAYER: the shared large-screen layer, piloted o) at 2026-11-26T17:35:08Z "
            "after this PR's %s: merge main into the branch and let the checks re-run (AGENTS.md:58)")
    gate_said = said % "Gate started at 2026-11-26T17:16:26Z"
    pf_said = said % "phone-fit run started at 2026-11-26T17:16:26Z"

    f = _ffake(F_BEFORE, F_BEFORE, compare={F_M: "ahead"}, tie=False)
    err, c = go(f)
    case("(a'') main's newest merge is an ancestor of the head (main merged in): passes on the compare alone, merges",
         err is None and len(f.merged()) == 1 and len(read(f, "/compare/%s...%s" % (F_M, F_HEAD))) == 1,
         err or "compare not read", "inverted")

    f = _ffake(F_BEFORE, F_BEFORE, commits=[_commit(F_HEAD, "the head itself", when=F_AFTER)] + F_COMMITS, compare={},
               runs=[_run(45869000000, "push", "completed", "success", F_AFTER, sha=F_HEAD)] + F_MAIN, tie=False)
    err, c = go(f)
    case("(a'') main's newest merge is the head commit itself: passes", err is None and len(f.merged()) == 1, err or "")

    f = _ffake(F_AFTER, F_AFTER, gate=_fgate(started="2026-11-26T18:01:00Z"))
    err, c = go(f)
    case("(a'') not an ancestor, both runs created after the merge (the merge ref held it): merges",
         err is None and len(f.merged()) == 1, err or "")

    f = _ffake("2026-11-26T16:50:00Z", "2026-11-26T16:50:00Z", commits=F_BOTS, runs=F_MAIN[1:],
               gate=_fgate(started="2026-11-26T17:11:00Z"))
    err, c = go(f)
    case("(a'') only bot skip-marker commits on main since the runs started (42270b2, 16:58:12Z): merges",
         err is None and len(f.merged()) == 1, err or "", "bots")

    Q_AT = "2026-11-26T17:50:00Z"   # after the Gate's run (F_BEFORE): a queue commit landing while the checks ran
    F_QUEUE = [_commit("9" * 40, QUEUE_MSG, when=Q_AT, files=["docs/queue/next.md"])] + F_COMMITS
    f = _ffake(F_BEFORE, F_BEFORE, commits=F_QUEUE, compare={F_M: "ahead", "9" * 40: "diverged"}, tie=False)
    err, c = go(f)
    case("(a'') MERGE-GUARD-QUEUE: a docs/queue/ skip-marker commit since the runs started is passed over (main's merge is in the branch): merges",
         err is None and len(f.merged()) == 1, err or "", "queue")

    f = _ffake(F_BEFORE, F_BEFORE, commits=F_QUEUE[:1] + [_commit(F_M, F_TITLE + "\n\nThe layer.", when=F_M_AT)],
               compare={F_M: "diverged"})
    err, c = go(f)
    case("(a'') MERGE-GUARD-QUEUE: the same queue commit passed over, and the merge before it judged: its Gate started before that merge, refused naming it",
         err and "17:35:08Z" in err and not f.merged(), err or "MERGED")

    F_QPLUS = [_commit("9" * 40, QUEUE_MSG, when=Q_AT, files=["docs/queue/next.md", "docs/todo.md"])] + F_COMMITS
    f = _ffake(F_BEFORE, F_BEFORE, commits=F_QPLUS, compare={F_M: "diverged"})
    err, c = go(f)
    case("(a'') MERGE-GUARD-QUEUE: a skip-marker commit touching docs/queue/ and another path counts as main's newest merge: refused",
         err and "9999999" in err and not f.merged(), err or "MERGED")

    f = _ffake(F_BEFORE, F_AFTER)
    err, c = go(f)
    case("(a'') not an ancestor, the Gate's run created before the merge, phone-fit after: refused, naming the merge and the Gate",
         err == gate_said and not f.merged(), err or "MERGED", "removed", "started_at", "inverted")

    f = _ffake(F_AFTER, F_BEFORE, gate=_fgate(started="2026-11-26T18:01:00Z"))
    err, c = go(f)
    case("(a'') the same with phone-fit created before the merge and the Gate after: refused, naming the phone-fit run",
         err == pf_said and not f.merged(), err or "MERGED", "removed", "inverted")

    f = _ffake(F_BEFORE, F_BEFORE)
    err, c = go(f)
    case("(a'') #930 as it stood (both runs from 17:16:26Z, #927 on main at 17:35:08Z, the Gate check started 17:37:25Z): refused",
         err == said % "Gate started at 2026-11-26T17:16:26Z and phone-fit run started at 2026-11-26T17:16:26Z"
         and not f.merged(), err or "MERGED", "removed", "started_at", "inverted")

    f = _ffake(F_BEFORE, F_AFTER, runs=[_run(45869999999, "push", "completed", "failure", "2026-11-26T17:36:00Z", sha=F_M)])
    err, c = go(f, override="Jon, 26 Nov 2026: merge it")
    case("(a'') refused under --override, at once, with the same message: no comment, no merge",
         err == gate_said and not f.merged() and not f.comments() and c.t == 0, err or "MERGED", "removed", "started_at", "inverted")

    f = _ffake(F_BEFORE, F_AFTER)
    err, c = go(f, wait=3600)
    case("(a'') refused under --wait 3600 at once (red, never waited on: a stale run never freshens)",
         err == gate_said and not f.merged() and c.t == 0 and c.slept == 0, err or "MERGED", "removed", "started_at", "inverted")

    f = _ffake(F_BEFORE, F_AFTER, gate=_fgate(started=None, status="in_progress", concl=None))
    err, c = go(f, wait=3600)
    case("(a'') a Gate still running on a stale run is refused at once, not waited for and then refused",
         err and gate_said in err and "not finished" in err and not f.merged() and c.t == 0, err or "MERGED", "removed", "inverted")

    f = _ffake(F_M_AT, F_AFTER, gate=_fgate(started="2026-11-26T18:01:00Z"))
    err, c = go(f)
    case("(a'') a run created in the same second as the merge is not after it: refused",
         err and "Gate started at 2026-11-26T17:35:08Z" in err and not f.merged(), err or "MERGED", "removed", "inverted")

    f = _ffake(F_AFTER, F_AFTER, gate=_fgate(suite=None))
    err, c = go(f)
    case("(a'') not an ancestor and the Gate check names no check suite: refused, never guessed from the check's own times",
         err and "names no check suite" in err and "cannot tell" in err and not f.merged(), err or "MERGED", "removed", "inverted")

    f = _ffake(F_AFTER, F_AFTER, tie=False)
    err, c = go(f)
    case("(a'') not an ancestor and no check-site run in the Gate check's suite: refused (a later run in another suite is not it)",
         err and "check suite 124092601822" in err and not f.merged(), err or "MERGED", "removed", "inverted")

    f = _ffake(F_AFTER, F_AFTER, faults=[["GET", "/compare/", None, E404]])
    err, c = go(f, wait=600)
    case("(a'') a compare that cannot be read (404): refused at once, never assumed in the branch",
         err and "HTTP 404" in err and "cannot tell" in err and not f.merged() and c.t == 0, err or "MERGED", "removed")

    f = _ffake(F_BEFORE, F_BEFORE, commits_error=True)
    err, c = go(f, override="Jon, 26 Nov 2026: merge it")
    case("(a'') --override with main's commits unreadable: refused (the override waives (b'), never this)",
         err and "could not be read" in err and "--override does not waive" in err and not f.merged() and not f.comments(),
         err or "MERGED", "removed")

    f = _ffake(F_BEFORE, F_BEFORE, commits_error=True)
    err, c = go(f)
    case("(a'') main's commits unreadable, no override: (b') refuses and (a'') adds nothing",
         err and "could not be read" in err and "--override does not waive" not in err and not f.merged(), err or "MERGED")

    f = _ffake(F_AFTER, F_AFTER, faults=[["GET", "/compare/", 4, E502]])
    c, logs = Clock(), []
    try:
        guard(with_retry(f, sleep=c.sleep), 930, wait=600, sleep=c.sleep, clock=c, log=logs.append, fresh_check=fresh)
        err = None
    except Refused as e:
        err = str(e)
    case("(a'') a 502 on the compare that outlasts the retries is waited on within --wait (never red or green), then merges",
         err is None and len(f.merged()) == 1 and any(l.startswith("waiting: GitHub HTTP 502 reading ") for l in logs),
         err or repr(logs))
    return out


def watch_state_run_only(api, sha):
    """The planted fault: trusts the run's own status and conclusion and never reads its jobs, so a run that reads
    completed success while a job still runs is called green."""
    own = [r for r in main_runs(api, sha) if r["head_sha"].startswith(sha)]
    if not own:
        return "none", None, "no run"
    r = own[0]
    if r["status"] != "completed":
        return "going", r, r["status"]
    return ("green", r, "run success") if r["conclusion"] == "success" else ("red", r, "run %s" % r["conclusion"])


def check_main_run_only(api):
    """The check_main() before 22 Oct 2026, kept as the planted fault: the run's own status and conclusion, no jobs.
    (MERGE-RUNS-DIRECT: the runs it reads are main's newest merge's, as check_main() reads them.)"""
    m = newest_merge(api)[0]
    runs = main_runs(api, m) if m else []
    if not runs:
        return False, "no check-site run on main", None
    going = [r for r in runs if r["status"] != "completed"]
    if going:
        return False, "main's run %s is %s, not finished" % (going[0]["id"], going[0]["status"]), going[0]
    r = runs[0]
    if r["conclusion"] != "success":
        return False, "main's last full run %s is %s" % (r["id"], r["conclusion"]), r
    return True, "main's last full run %s is green" % r["id"], r


def newest_run_commit(api, runs=None):
    """The GATE-FIX planted fault on MERGE-RUNS-DIRECT's route: the old judge took the newest run, whatever commit it ran
    on; here, the newest commit on main with a check-site run of its own, so a merge with no run is passed over."""
    for c in api("GET", "%s/commits?sha=main&per_page=50" % R):
        if main_runs(api, c["sha"]):
            return c["sha"], None
    return None, "no commit on main with a run"


# ---- MERGE-RUNS-DIRECT (2 Dec 2026): runs found through the commit's check runs and each run's own record. On 2 Dec the
# filtered workflow-run listing showed no runs for #972's heads 535925b and a52992f for about two hours after both had
# finished green; `lag` replays that (the listing answers no runs). #974's head 90a362c conflicted with main and GitHub
# started no Gate on it; merge-pr.py waited about 45 minutes. ----
PR_DIRTY = dict(PR_OPEN, mergeable=False, mergeable_state="dirty")
PR_COMPUTING = dict(PR_OPEN, mergeable=None, mergeable_state="unknown")
NO_GATE = {"check_runs": [{"id": 3, "name": "Plan", "status": "completed", "conclusion": "success"}]}
CONFLICT_SAID = ("PR #473 conflicts with main (mergeable_state dirty): GitHub runs no pull_request workflows on a PR it "
                 "cannot merge. Merge origin/main into the branch, keep both sides, push, and run merge-pr.py again.")


def direct_cases(conflict=check_conflict):
    """-> list of (name, ok, detail, plants): `plants` names the planted faults the case must catch (selftest())."""
    out = []

    def case(name, ok, detail, *plants):
        out.append((name, bool(ok), detail, set(plants)))

    def go(fake, number=473, wait=0, **kw):
        c, logs = Clock(), []
        try:
            guard(fake, number, wait=wait, sleep=c.sleep, clock=c, log=logs.append, conflict_check=conflict,
                  fresh_check=kw.pop('fresh_check', check_fresh), **kw)
            return None, c, logs
        except Refused as e:
            return str(e), c, logs

    def listed(fake):   # the run lookups of a PR head and main's merge; the nightly's own listing (CI-SPEED) is hours old, never a lagging one
        return [x for x in fake.calls if "/actions/workflows/" in x[1] and "?branch=main&event=" not in x[1]]

    # ---- each of the four lookups sees a run the listing does not show ----
    f = Fake(lag=True)
    ok, why = check_phone_fit(f, PR_OPEN)
    case("[direct] (a') check_phone_fit finds the head's green phone-fit run the listing does not show, reading no listing",
         ok and "45000000001" in why and not listed(f), why)

    f = Fake(lag=True)
    err, c, _ = go(f)
    case("[direct] (a')+(b) with the listing empty (2 Dec), a PR with green runs merges at once, no listing read",
         err is None and len(f.merged()) == 1 and c.t == 0 and not listed(f), err or "listing read %d" % len(listed(f)))

    f = _ffake(F_AFTER, F_AFTER, lag=True)
    got = gate_run_created(f, F_HEAD, _fgate()["check_runs"][0])
    case("[direct] (a'') gate_run_created finds the Gate check's run the listing does not show (its suite's, not another's)",
         got == (45866316754, F_AFTER) and not listed(f), repr(got))

    said = ("main gained e72faba (LARGE-SCREEN-LAYER: the shared large-screen layer, piloted o) at 2026-11-26T17:35:08Z "
            "after this PR's %s: merge main into the branch and let the checks re-run (AGENTS.md:58)")
    f = _ffake(F_BEFORE, F_AFTER, lag=True)
    err, c, _ = go(f, 930)
    case("[direct] (a'') a stale Gate run the listing does not show is still found and refused",
         err == said % "Gate started at 2026-11-26T17:16:26Z" and not f.merged() and not listed(f), err or "MERGED")

    f = _ffake(F_AFTER, F_BEFORE, gate=_fgate(started="2026-11-26T18:01:00Z"), lag=True)
    err, c, _ = go(f, 930)
    case("[direct] (a'') the freshness judge finds a stale phone-fit run the listing does not show: refused (the listing "
         "alone would have passed it unseen)",
         err == said % "phone-fit run started at 2026-11-26T17:16:26Z" and not f.merged() and not listed(f), err or "MERGED")

    f = Fake(lag=True)
    got = [r["id"] for r in main_runs(f, "a" * 40)]
    ok, why, _ = check_main(f)
    case("[direct] (b) main_runs finds main's push run the listing does not show (and not the pull_request run on it)",
         got == [39559008796] and ok and not listed(f), "%s %s" % (got, why))

    c = Clock()
    code, line = watch_main(Fake(runs=W_GREEN, lag=True), W, 0, sleep=c.sleep, clock=c)
    case("[direct] (b) the watch finds main's run the listing does not show: GREEN",
         code == 0 and line == "main fffffff run 41615387944: GREEN", line)

    # ---- judged as before: unfinished is "not finished", failed is red ----
    f = Fake(lag=True, pf=[[_pfrun(HEAD, "in_progress", None)]])
    err, c, _ = go(f)
    case("[direct] a phone-fit run found by the new route and still running is not finished (never green)",
         err and "in_progress, not finished" in err and not f.merged(), err or "MERGED")

    f = Fake(lag=True, pf=[[_pfrun(HEAD, "completed", "failure")]])
    err, c, _ = go(f, wait=3600)
    case("[direct] a failed phone-fit run found by the new route is red, refused at once",
         err and "is failure" in err and c.t == 0 and not f.merged(), err or "MERGED")

    f = Fake(lag=True, runs=GOING)
    err, c, _ = go(f)
    case("[direct] main's run found by the new route and in progress is not finished",
         err and "in_progress, not finished" in err and not f.merged(), err or "MERGED")

    f = Fake(lag=True, runs=RED)
    err, c, _ = go(f, wait=3600)
    case("[direct] main's failed run found by the new route is red, refused at once",
         err and "39559284220" in err and "failure" in err and c.t == 0 and not f.merged(), err or "MERGED")

    # ---- every page of check runs; a run on another commit; the listing as a fallback ----
    f = Fake(runs=list(reversed(GREEN)), checks_per_page=1)
    err, c, _ = go(f)
    case("[direct] check runs over two pages are both read (main's run is on page 2): merges",
         err is None and len(f.merged()) == 1, err or "MERGED")

    stray = _run(39600000001, "push", "completed", "failure", "2026-10-21T07:30:00Z", sha="9" * 40)
    f = Fake(misfile={"a" * 40: [(stray, WORKFLOW)]})
    err, c, _ = go(f)
    case("[direct] a run on another commit, though offered among a commit's check runs, is never that commit's run: merges "
         "on the merge's own green run", err is None and len(f.merged()) == 1, err or "MERGED", "sha")

    blind = {"id": 777, "name": "Every mode passed", "status": "completed", "conclusion": "success",
             "details_url": "https://github.com/o/r/runs/777", "app": {"slug": "github-actions"}}
    f, notes = Fake(blind={HEAD: [blind]}), []
    lst = "%s/actions/workflows/%s/runs?event=pull_request&head_sha=%s&per_page=20" % (R, PHONE_FIT, HEAD)
    got = runs_on(f, HEAD, PHONE_FIT, ("pull_request",), lst, say=notes.append)
    case("[direct] an Actions check run with no run id: that lookup reads the listing instead, and says so",
         [r["id"] for r in got] == [45000000001] and [x[1] for x in listed(f)] == [lst] and len(notes) == 1
         and "no run id" in notes[0] and "listing" in notes[0]
         and not [x for x in f.calls if re.search(r"/actions/runs/\d+$", x[1])], "%s %s" % (got, notes))

    f, notes = Fake(blind={HEAD: [dict(blind, app={"slug": "some-other-app"})]}), []
    got = runs_on(f, HEAD, PHONE_FIT, ("pull_request",), lst, say=notes.append)
    case("[direct] another app's check run with no run id is passed over: no fallback, no note",
         [r["id"] for r in got] == [45000000001] and not listed(f) and not notes, "%s %s" % (got, notes))

    # ---- (a-conflict) ----
    f = Fake(pr=PR_DIRTY, gate=NO_GATE)
    err, c, _ = go(f, wait=3600)
    case("[conflict] no Gate on the head and mergeable false: refused on the first pass with the conflict message, no sleep",
         err == CONFLICT_SAID and c.slept == 0 and not f.merged(), err or "MERGED", "conflict")

    f = Fake(pr=PR_DIRTY, gate=NO_GATE, runs=RED)
    err, c, _ = go(f, wait=3600, override="Jon, 2 Dec 2026: merge it")
    case("[conflict] --override never waives it: refused at once, no comment, no merge",
         err == CONFLICT_SAID and c.slept == 0 and not f.merged() and not f.comments(), err or "MERGED", "conflict")

    f = Fake(pr=PR_COMPUTING, gate=NO_GATE)
    err, c, _ = go(f, wait=120)
    case("[conflict] no Gate and mergeable null (still computing): waited on as before, refused only when --wait runs out",
         err and "no %r check on head" % GATE in err and "conflicts" not in err and c.slept == 4 and not f.merged(),
         "%s slept %d" % (err or "MERGED", c.slept))

    f = Fake(pr_script=[PR_COMPUTING, PR_DIRTY], gate=NO_GATE)
    err, c, _ = go(f, wait=3600)
    case("[conflict] mergeable null, then false on the next pass: read again each pass, refused then",
         err == CONFLICT_SAID and c.slept == 1 and not f.merged(), "%s slept %d" % (err or "MERGED", c.slept), "conflict")

    f = Fake(pr=PR_DIRTY)
    err, c, _ = go(f)
    case("[conflict] mergeable false with a green Gate on the head: the Gate is judged as now, merges",
         err is None and len(f.merged()) == 1, err or "")

    f = Fake(pr=PR_DIRTY, gate=GATE_RED)
    err, c, _ = go(f)
    case("[conflict] mergeable false with a red Gate: refused on the Gate, not the conflict",
         err and "the Gate on head 0ba5dc1 is failure" in err and "conflicts" not in err and not f.merged(), err or "MERGED")
    return out


# ---------------------------------------------------------------------------------------------------------------
# CI-IMAGE (14 Dec 2026): the rerun's cases, on faked job data. The run and job shapes are those of 14 Dec: #1063's run
# 49305943833 lost "Content verifiers 159" and "34" in "Initialize containers" (the image's last layer never arrived).

def _sjob(name, died=None, ok=False, how=None):
    """A finished job. `died`: the step it stopped in (cancelled at a start-up step, failed in any other); the steps before it
    succeeded and the ones after it were skipped, as GitHub records them. ok: every step succeeded."""
    order = ["Set up job", "Initialize containers", "Run actions/checkout@v4", PIP_STEP, name]
    if died == SECOND_CHECKOUT_STEP:   # the step exists only in the runs that reach it
        order.insert(3, SECOND_CHECKOUT_STEP)
    steps, hit = [], False
    for i, st in enumerate(order, 1):
        if ok:
            c = "success"
        elif st == died:
            c, hit = how or ("cancelled" if st in STARTUP_STEPS else "failure"), True
        else:
            c = "skipped" if hit else "success"
        steps.append({"number": i, "name": st, "status": "completed", "conclusion": c})
    return {"name": name, "status": "completed", "conclusion": "success" if ok else ("cancelled" if died in STARTUP_STEPS else "failure"),
            "steps": steps}


def _ujob(name, upload, check_ok=True):
    """A job that ran its check and then its upload step. `upload` names the upload step (failed); with check_ok False the check
    step failed first and the upload, which the workflows run if: always(), failed after it."""
    order = ["Set up job", "Initialize containers", "Run actions/checkout@v4", PIP_STEP, name, upload]
    concl = {name: "success" if check_ok else "failure", upload: "failure"}
    steps = [{"number": i, "name": st, "status": "completed", "conclusion": concl.get(st, "success")} for i, st in enumerate(order, 1)]
    return {"name": name, "status": "completed", "conclusion": "failure", "steps": steps}


GATE_JOB = {"name": GATE, "status": "completed", "conclusion": "failure",
            "steps": [{"number": 1, "name": "Set up job", "status": "completed", "conclusion": "success"},
                      {"number": 2, "name": "Check", "status": "completed", "conclusion": "failure"}]}
RRUN = {"id": 49305943833, "status": "completed", "conclusion": "cancelled", "run_attempt": 1, "event": "pull_request",
        "head_sha": HEAD, "created_at": "2026-12-14T14:12:26Z"}


class RApi:
    """The calls the Rerunner makes: one run's jobs, and the rerun request (refused with a 403 if `refuse`)."""
    def __init__(self, jobs, refuse=False):
        self.jobs, self.refuse, self.posts = jobs, refuse, []

    def __call__(self, method, path, **fields):
        if method == "GET" and "/jobs" in path:
            return {"total_count": len(self.jobs), "jobs": self.jobs}
        if method == "POST" and path.endswith("/rerun-failed-jobs"):
            self.posts.append(path)
            if self.refuse:
                raise classify("POST", path, "gh: Resource not accessible by integration (HTTP 403)")
            return {}
        raise AssertionError("unexpected call %s %s" % (method, path))


def rerun_cases(startup=None, first_only=True):
    """-> [(name, ok, detail, planted-by keys)]. `startup` and `first_only` are how the selftest plants its faults."""
    out = []

    def run_decide(jobs, run=RRUN, refuse=False, times=1):
        api, said = RApi(jobs, refuse), []
        rr = Rerunner(api, log=said.append, startup=startup, first_only=first_only)
        verdicts = [rr.decide(dict(run)) for _ in range(times)]
        return verdicts, api.posts, said

    def case(name, ok, detail, keys=()):
        out.append((name, bool(ok), "" if ok else detail, keys))

    stall = [_sjob("Plan", ok=True), _sjob("Content verifiers 159", "Initialize containers"),
             _sjob("Content verifiers 34", "Initialize containers"), _sjob("Content verifiers 1", ok=True), GATE_JOB]
    v, posts, said = run_decide(stall)
    case("CI-IMAGE: an image-pull stall (two jobs cancelled in Initialize containers) is re-run once, and waited on",
         v == ["wait"] and len(posts) == 1 and posts[0].endswith("/actions/runs/49305943833/rerun-failed-jobs"), "%s %s" % (v, posts))
    case("CI-IMAGE: the rerun says what it did, one line naming the jobs, the run and the step",
         said == ["flake: re-ran Content verifiers 159, Content verifiers 34 on run 49305943833 (died in Initialize containers)"], str(said))
    v, posts, said = run_decide(stall, run=dict(RRUN, run_attempt=2))
    case("CI-IMAGE: a second start-up failure (run_attempt 2) is red, and nothing is re-run",
         v == [None] and not posts, "%s %s" % (v, posts), ("attempt",))
    v, posts, said = run_decide(stall, times=3)
    case("CI-IMAGE: asked twice about the same run (GitHub still shows attempt 1), it re-runs once and keeps waiting",
         v == ["wait", "wait", "wait"] and len(posts) == 1, "%s %s" % (v, posts))
    v, posts, said = run_decide(stall, times=RERUN_GRACE_POLLS + 1)
    case("CI-IMAGE: the wait for the new attempt is bounded: a rerun GitHub never shows is red after %d polls" % RERUN_GRACE_POLLS,
         v[-1] is None and len(posts) == 1, "%s %s" % (v, posts))
    v, posts, said = run_decide([_sjob("Plan", ok=True), _sjob("Content verifiers 7", "Content verifiers 7"), GATE_JOB],
                                run=dict(RRUN, conclusion="failure"))
    case("CI-IMAGE: a job that failed in a check step is never re-run", v == [None] and not posts, "%s %s" % (v, posts), ("steps",))
    v, posts, said = run_decide([_sjob("Content verifiers 159", "Initialize containers"),
                                 _sjob("Content verifiers 7", "Content verifiers 7"), GATE_JOB], run=dict(RRUN, conclusion="failure"))
    case("CI-IMAGE: a stall mixed with a real failure is not re-run", v == [None] and not posts, "%s %s" % (v, posts), ("steps",))
    v, posts, said = run_decide([_sjob("Content verifiers 12", PIP_STEP), GATE_JOB], run=dict(RRUN, conclusion="failure"))
    case("CI-IMAGE: a job that died in the pinned pip install is re-run (it had started no check)",
         v == ["wait"] and len(posts) == 1, "%s %s" % (v, posts))
    v, posts, said = run_decide([_sjob("Plan", "Set up job"), GATE_JOB])
    case("CI-IMAGE: a job that died in Set up job is re-run", v == ["wait"] and len(posts) == 1, "%s %s" % (v, posts))
    up = "Save this group's timings"
    v, posts, said = run_decide([_ujob("Content verifiers 7", up), GATE_JOB], run=dict(RRUN, conclusion="failure"))
    case("FLAKE-UPLOAD: a job whose check passed and whose artifact upload failed is re-run once, and waited on",
         v == ["wait"] and len(posts) == 1, "%s %s" % (v, posts))
    case("FLAKE-UPLOAD: the rerun line names the job, the run and the upload step",
         said == ["flake: re-ran Content verifiers 7 on run 49305943833 (died in %s)" % up], str(said))
    v, posts, said = run_decide([_ujob("Phone fit", "Upload the full report"), GATE_JOB], run=dict(RRUN, conclusion="failure"))
    case("FLAKE-UPLOAD: the phone-fit report's upload is covered too", v == ["wait"] and len(posts) == 1, "%s %s" % (v, posts))
    v, posts, said = run_decide([_ujob("Content verifiers 7", up, check_ok=False), GATE_JOB], run=dict(RRUN, conclusion="failure"))
    case("FLAKE-UPLOAD: an upload that failed after a failed check is red: the check's failure is the real one",
         v == [None] and not posts, "%s %s" % (v, posts), ("steps", "earlier"))
    v, posts, said = run_decide([_ujob("Content verifiers 7", up), _sjob("Content verifiers 9", "Content verifiers 9"), GATE_JOB],
                                run=dict(RRUN, conclusion="failure"))
    case("FLAKE-UPLOAD: an upload failure beside a real failure in another job is not re-run",
         v == [None] and not posts, "%s %s" % (v, posts), ("steps",))
    v, posts, said = run_decide([_ujob("Content verifiers 7", up), GATE_JOB], run=dict(RRUN, conclusion="failure", run_attempt=2))
    case("FLAKE-UPLOAD: a second upload failure (run_attempt 2) is red, and nothing is re-run",
         v == [None] and not posts, "%s %s" % (v, posts), ("attempt",))
    # GATE-CHECKOUT-TIMEOUT: the second try failed. The log tells a timed-out checkout from one the PR broke.
    two = [dict(_sjob("Plan", SECOND_CHECKOUT_STEP, how="failure"), id=7), GATE_JOB]
    for said_log, want, what in (("##[error]" + TIMED_OUT_LINE + "2 minutes.\n", ("Plan",), "a second checkout that timed out is start-up"),
                                 ("##[error]fatal: couldn't find remote ref refs/heads/gone\n", None, "a second checkout that failed for its own reason is not"),
                                 ("", None, "a second checkout whose log cannot be read is not")):
        got = startup_failure(None, 1, lambda a, r: two, lambda jid: said_log if jid == 7 else "")
        case("GATE-CHECKOUT-TIMEOUT: " + what, (got and tuple(got[0])) == want, str(got))
    case("GATE-CHECKOUT-TIMEOUT: a second checkout cancelled at the job's limit is start-up, no log needed",
         startup_failure(None, 1, lambda a, r: [_sjob("Plan", SECOND_CHECKOUT_STEP), GATE_JOB], lambda jid: "") is not None, "")
    # every checkout in the workflows has the limit, the retry and the same inputs: the shared layer, held here
    case("GATE-CHECKOUT-TIMEOUT: every workflow checkout has a step limit and the one retry",
         not checkout_faults(), "; ".join(checkout_faults()))
    good = ("      - uses: actions/checkout@v4\n        id: checkout\n        timeout-minutes: 2\n        continue-on-error: true\n"
            "      - name: %s\n        if: steps.checkout.outcome == 'failure'\n        uses: actions/checkout@v4\n"
            "        timeout-minutes: 2\n" % SECOND_CHECKOUT_STEP)
    case("GATE-CHECKOUT-TIMEOUT: the right shape passes", not checkout_faults({"w.yml": good}), str(checkout_faults({"w.yml": good})))
    for label, bad_text in (("a bare checkout", "      - uses: actions/checkout@v4\n"),
                            ("no retry", good.split("      - name:")[0]),
                            ("a retry with other inputs", good + "        with:\n          ref: other\n")):
        case("GATE-CHECKOUT-TIMEOUT: PLANT: %s fails" % label, bool(checkout_faults({"w.yml": bad_text})), "not refused")
    hung = [_sjob("Plan", CHECKOUT_STEP), GATE_JOB]
    v, posts, said = run_decide(hung, run=dict(RRUN, conclusion="failure"))
    case("CHECKOUT-STALL: a job cancelled in checkout is re-run once, and waited on",
         v == ["wait"] and len(posts) == 1, "%s %s" % (v, posts))
    case("CHECKOUT-STALL: the rerun line names the checkout step",
         said == ["flake: re-ran Plan on run 49305943833 (died in %s)" % CHECKOUT_STEP], str(said))
    v, posts, said = run_decide(hung, run=dict(RRUN, conclusion="failure", run_attempt=2))
    case("CHECKOUT-STALL: the same stall twice (run_attempt 2) is red, and nothing is re-run",
         v == [None] and not posts, "%s %s" % (v, posts), ("attempt",))
    v, posts, said = run_decide([_sjob("Plan", CHECKOUT_STEP, how="failure"), GATE_JOB], run=dict(RRUN, conclusion="failure"))
    case("CHECKOUT-STALL: a checkout that FAILED (a bad ref can be the PR's own) is red, not re-run",
         v == [None] and not posts, "%s %s" % (v, posts), ("steps",))
    failed_no_steps = [dict(_sjob("Content verifiers 3", "Initialize containers"), steps=[]), GATE_JOB]
    v, posts, said = run_decide(failed_no_steps)
    case("CI-IMAGE: a failed job with no step record is not guessed at: no rerun", v == [None] and not posts, "%s %s" % (v, posts), ("steps",))
    v, posts, said = run_decide([_sjob("Content verifiers 1", ok=True), GATE_JOB])
    case("CI-IMAGE: only the Gate failed (no other failed job): no rerun", v == [None] and not posts, "%s %s" % (v, posts), ("steps",))
    v, posts, said = run_decide(stall, run=dict(RRUN, status="in_progress", conclusion=None))
    case("CI-IMAGE: a run still going is waited on, never re-run", v == ["wait"] and not posts, "%s %s" % (v, posts))
    v, posts, said = run_decide(stall, refuse=True)
    case("CI-IMAGE: a refused rerun (403, the home lane's token) prints the one line for Jon and stays red",
         v == ["jon"] and said == ["needs Jon: click Re-run failed jobs on run 49305943833"], "%s %s" % (v, said))

    # the guard: a red Gate whose jobs died in start-up is re-run, waited on, and merged when the new attempt is green
    def guarded(refuse=False, real_failure=False):
        failing = [_sjob("Content verifiers 3", "Content verifiers 3" if real_failure else "Initialize containers"), GATE_JOB]
        gate_run = dict(_run(7001, "pull_request", "completed", "failure", "2026-12-14T14:12:26Z", branch="claude/x", sha=HEAD),
                        run_attempt=1, check_suite_id=1)
        fake = Fake(pr=PR_OPEN, gate=GATE_RED, gate_runs=[gate_run])   # main's jobs: all green; the PR run's jobs come from jobs_of
        base = fake.__call__

        def call(method, path, **fields):
            if method == "POST" and path.endswith("/rerun-failed-jobs"):
                fake.calls.append((method, path, fields))
                if refuse:
                    raise classify("POST", path, "gh: Resource not accessible by integration (HTTP 403)")
                fake.gate = GATE_OK       # the new attempt is green once it is requested
                gate_run.update(conclusion="success", run_attempt=2)
                return {}
            return base(method, path, **fields)
        said = []
        rr = Rerunner(call, log=said.append, jobs_of=lambda a, r: failing, startup=startup, first_only=first_only)
        try:
            guard(call, 473, wait=600, sleep=lambda s: None, log=lambda *a: None, rerun=rr, clock=_ticker())
            return None, fake, said
        except Refused as e:
            return str(e), fake, said

    err, fake, said = guarded()
    posts = [c for c in fake.calls if c[0] == "POST" and c[1].endswith("/rerun-failed-jobs")]
    case("CI-IMAGE: the guard re-runs a start-up-dead Gate once, waits, and merges on the new attempt's green",
         err is None and len(posts) == 1 and len(fake.merged()) == 1, "%s posts %d merged %d" % (err, len(posts), len(fake.merged())))
    err, fake, said = guarded(real_failure=True)
    posts = [c for c in fake.calls if c[0] == "POST" and c[1].endswith("/rerun-failed-jobs")]
    case("CI-IMAGE: the guard never re-runs a Gate that failed in a check step: refused, nothing merged",
         err is not None and "is failure" in err and not posts and not fake.merged(), "%s posts %d" % (err, len(posts)), ("steps",))
    err, fake, said = guarded(refuse=True)
    case("CI-IMAGE: the guard, rerun refused with a 403: Jon's line, then refused as before, nothing merged",
         err is not None and said == ["needs Jon: click Re-run failed jobs on run 7001"] and not fake.merged(), "%s %s" % (err, said))

    # the watch: main's red run is re-run once and watched on to green
    def watched(refuse=False, attempt=1):
        api = RApi(stall, refuse)
        run1 = {"id": 8001, "status": "completed", "conclusion": "failure", "run_attempt": attempt}
        run2 = {"id": 8001, "status": "completed", "conclusion": "success", "run_attempt": 2}
        seq = [("red", run1, "Content verifiers 159"), ("going", run1, "run 8001 is in_progress"), ("green", run2, "all")]
        said = []
        rr = Rerunner(api, log=said.append, startup=startup, first_only=first_only)
        code, line = watch_main(api, "m" * 40, wait=600, state=lambda a, s: seq.pop(0) if len(seq) > 1 else seq[0],
                                sleep=lambda s: None, clock=_ticker(), rerun=rr)
        return code, line, api.posts, said
    code, line, posts, said = watched()
    case("CI-IMAGE: the watch re-runs main's start-up-dead run once and reports the new attempt GREEN",
         code == 0 and "GREEN" in line and len(posts) == 1, "%s %s %s" % (code, line, posts))
    code, line, posts, said = watched(attempt=2)
    case("CI-IMAGE: the watch reports main's second start-up failure RED, with no further rerun",
         code == 1 and "RED" in line and not posts, "%s %s %s" % (code, line, posts), ("attempt",))
    code, line, posts, said = watched(refuse=True)
    case("CI-IMAGE: the watch, rerun refused: Jon's line and RED",
         code == 1 and "RED" in line and said == ["needs Jon: click Re-run failed jobs on run 8001"], "%s %s %s" % (code, line, said))
    return out


def nightly_cases(nightly=check_nightly, main=check_main):
    """-> [(name, ok, detail, planted-by keys)]: CI-SPEED (b''), the red nightly. `nightly` is how the selftest plants faults."""
    out = []

    def case(name, ok, detail, *keys):
        out.append((name, bool(ok), "" if ok else detail, set(keys)))

    def nrun(i, concl, created, status="completed", attempt=1, event="schedule", sha="a" * 40):
        return dict(_run(i, event, status, concl, created, sha=sha), run_attempt=attempt)

    failing = [_sjob("Content verifiers 3", "Content verifiers 3"), GATE_JOB]
    stall = [_sjob("Content verifiers 3", "Initialize containers"), GATE_JOB]

    NOW = _when("2026-12-15T09:00:00Z")
    said = []

    def go(fake, jobs=failing, rerun=None, override=None, wait=0):
        del said[:]
        try:
            guard(fake, 473, sleep=lambda s: None, log=lambda *a: said.append(" ".join(map(str, a))), clock=_ticker(), wait=wait,
                  override=override, rerun=rerun, main_check=main, nightly_check=lambda api: nightly(api, jobs_of=lambda a, rid: jobs, now=NOW))
            return None
        except Refused as e:
            return str(e)

    RED = nrun(9001, "failure", "2026-12-15T01:47:10Z")
    OLD = nrun(9000, "success", "2026-12-14T01:47:10Z")
    f = Fake(nightly=[RED, OLD])
    err = go(f)
    case("CI-SPEED: a red nightly run refuses the merge, naming the run and its failed jobs",
         err and "9001" in err and "Content verifiers 3" in err and "workflow_dispatch" in err and not f.merged(), err or "MERGED", "none")
    f = Fake(nightly=[RED, OLD], dispatched=[nrun(9100, "success", "2026-12-15T09:00:00Z", event="workflow_dispatch")])
    err = go(f)
    case("CI-SPEED: a red nightly, then a green manual full run created after it: merges",
         err is None and len(f.merged()) == 1, err or "", "never_clears")
    f = Fake(nightly=[RED, OLD], dispatched=[nrun(9100, "success", "2026-12-15T00:30:00Z", event="workflow_dispatch")])
    err = go(f)
    case("CI-SPEED: a green manual run created BEFORE the red nightly does not clear it: refused",
         err and "9001" in err and not f.merged(), err or "MERGED", "any_dispatch")
    f = Fake(nightly=[RED, OLD], dispatched=[nrun(9100, "failure", "2026-12-15T09:00:00Z", event="workflow_dispatch")])
    err = go(f)
    case("CI-SPEED: a red manual run after the red nightly does not clear it: refused, naming the newest",
         err and "9100" in err and not f.merged(), err or "MERGED", "any_dispatch")
    f = Fake(nightly=[nrun(9002, "success", "2026-12-15T01:47:10Z"), nrun(9001, "failure", "2026-12-14T01:47:10Z")])
    err = go(f)
    case("CI-SPEED: a green nightly after a red one: the newest completed run is judged, merges",
         err is None and len(f.merged()) == 1, err or "")
    f = Fake()
    err = go(f)
    case("CI-SPEED: no full run has completed in 36 hours (none ever): warns and merges",
         err is None and len(f.merged()) == 1 and any(m.startswith("warning:") and "36 hours" not in "" for m in said), err or str(said), "no_warning")
    f = Fake(nightly=[nrun(9006, "success", "2026-12-13T01:47:10Z")])
    err = go(f)
    case("CI-SPEED: the newest full run is green but over 36 hours old: warns, naming it, and merges",
         err is None and len(f.merged()) == 1 and any("36 hours" in m and "9006" in m for m in said), err or str(said), "no_warning")
    f = Fake(nightly=[nrun(9007, "success", "2026-12-15T01:47:10Z")])
    err = go(f)
    case("CI-SPEED: a green nightly under 36 hours old: merges with no warning", err is None and len(f.merged()) == 1
         and not any("warning" in m for m in said), err or str(said))
    f = Fake(nightly=[nrun(9008, "failure", "2026-12-14T01:47:10Z")], dispatched=[nrun(9101, "success", "2026-12-14T20:00:00Z", event="workflow_dispatch")])
    err = go(f)
    case("CI-SPEED: the nightly is a manual run: a green workflow_dispatch full run is judged like a scheduled one: merges",
         err is None and len(f.merged()) == 1, err or "", "never_clears")
    f = Fake(dispatched=[nrun(9102, "failure", "2026-12-15T01:47:10Z", event="workflow_dispatch")])
    err = go(f)
    case("CI-SPEED: a red nightly started by hand (workflow_dispatch) refuses, naming it",
         err and "9102" in err and "workflow_dispatch" in err and not f.merged(), err or "MERGED", "none", "schedule_only")
    f = Fake(nightly=[nrun(9003, None, "2026-12-15T01:47:10Z", status="in_progress"), OLD])
    err = go(f)
    case("CI-SPEED: a nightly still running (first attempt) does not block: the newest completed one is judged, merges",
         err is None and len(f.merged()) == 1, err or "")
    f = Fake(nightly=[nrun(9004, "cancelled", "2026-12-15T01:47:10Z"), OLD])
    err = go(f)
    case("CI-SPEED: a cancelled nightly counts as red: refused", err and "9004" in err and "cancelled" in err and not f.merged(),
         err or "MERGED", "none")
    f = Fake(nightly=[nrun(9005, None, "2026-12-15T01:47:10Z", status="in_progress", attempt=2), OLD])
    err = go(f)
    case("CI-SPEED: a nightly being re-run (attempt 2 not finished) is waited on, never passed", err and "9005" in err and "not finished" in err
         and not f.merged(), err or "MERGED", "none")
    f = Fake(nightly=[RED, OLD])
    err = go(f, override="Jon, 15 Dec 2026: merge it")
    case("CI-SPEED: --override waives main's rule, the nightly's too (and comments)", err is None and len(f.merged()) == 1, err or "")

    # the one start-up rerun applies to the nightly too
    def nightly_rerun(jobs, refuse=False, attempt=1):
        run = dict(RED, run_attempt=attempt)
        fake = Fake(nightly=[run, OLD])
        base = fake.__call__

        def call(method, path, **fields):
            if method == "POST" and path.endswith("/rerun-failed-jobs"):
                fake.calls.append((method, path, fields))
                if refuse:
                    raise classify("POST", path, "gh: Resource not accessible by integration (HTTP 403)")
                run.update(conclusion="success", run_attempt=2)       # the new attempt is green once it is requested
                return {}
            return base(method, path, **fields)
        said = []
        rr = Rerunner(call, log=said.append, jobs_of=lambda a, r: jobs)
        try:
            guard(call, 473, wait=600, sleep=lambda s: None, log=lambda *a: None, rerun=rr, clock=_ticker(),
                  nightly_check=lambda api: nightly(api, jobs_of=lambda a, rid: jobs))
            err = None
        except Refused as e:
            err = str(e)
        posts = [c for c in fake.calls if c[0] == "POST" and c[1].endswith("/rerun-failed-jobs")]
        return err, fake, posts, said
    err, fake, posts, said = nightly_rerun(stall)
    case("CI-SPEED: a nightly that died in start-up is re-run once by the guard, waited on, and merged on the new attempt's green",
         err is None and len(posts) == 1 and posts[0][1].endswith("/runs/9001/rerun-failed-jobs") and len(fake.merged()) == 1,
         "%s posts %d merged %d" % (err, len(posts), len(fake.merged())), "none")
    err, fake, posts, said = nightly_rerun(failing)
    case("CI-SPEED: a nightly that failed in a check step is never re-run: refused", err and "9001" in err and not posts
         and not fake.merged(), "%s %d" % (err, len(posts)), "none")
    err, fake, posts, said = nightly_rerun(stall, refuse=True)
    case("CI-SPEED: a refused nightly rerun prints Jon's line and stays refused", err and said == ["needs Jon: click Re-run failed jobs on run 9001"]
         and not fake.merged(), "%s %s" % (err, said), "none")
    err, fake, posts, said = nightly_rerun(stall, attempt=2)
    case("CI-SPEED: a nightly's second start-up failure (attempt 2) is refused, no further rerun", err and not posts and not fake.merged(),
         "%s %d" % (err, len(posts)), "none")

    # MERGE-GUARD-NIGHT: main's newest merge ("a" * 40) has its own push run and a manual full run beside it
    def mrun(i, event, concl, created):
        return nrun(i, concl, created, event=event)

    push_ok = mrun(9200, "push", "success", "2026-12-14T22:00:00Z")
    push_red = mrun(9200, "push", "failure", "2026-12-14T22:00:00Z")
    man_red = mrun(9201, "workflow_dispatch", "failure", "2026-12-15T01:47:10Z")
    man_ok = mrun(9201, "workflow_dispatch", "success", "2026-12-15T01:47:10Z")
    newer = mrun(9202, "schedule", "success", "2026-12-15T05:00:00Z")

    f = Fake(runs=[man_red, push_ok], nightly=[newer], dispatched=[man_red])
    err = go(f)
    case("MERGE-GUARD-NIGHT: push run green, a red manual run on the same commit, a newer green full run: merges",
         err is None and len(f.merged()) == 1, err or "", "any_event")
    f = Fake(runs=[man_red, push_ok], dispatched=[man_red])
    err = go(f)
    case("MERGE-GUARD-NIGHT: the same with no newer full run is refused, by check_nightly()",
         err and "newest full run 9201" in err and not f.merged(), err or "MERGED", "none")
    f = Fake(runs=[push_red], nightly=[newer])
    err = go(f)
    case("MERGE-GUARD-NIGHT: a red push run is refused, a newer green full run or not",
         err and "9200" in err and "failure" in err and not f.merged(), err or "MERGED")
    f = Fake(runs=[man_red], nightly=[newer], dispatched=[man_red])
    err = go(f)
    case("MERGE-GUARD-NIGHT: no push run and a red manual run: refused",
         err and "9201" in err and "failure" in err and not f.merged(), err or "MERGED")
    f = Fake(runs=[man_ok], dispatched=[man_ok])
    err = go(f)
    case("MERGE-GUARD-NIGHT: no push run and a green manual run: merges", err is None and len(f.merged()) == 1, err or "")
    f = Fake(runs=[man_red, push_ok], nightly=[mrun(9199, "schedule", "success", "2026-12-14T01:47:10Z")])
    err = go(f)
    case("MERGE-GUARD-NIGHT: a red manual run on the newest merge that the listing does not show yet still refuses",
         err and "newest full run 9201" in err and not f.merged(), err or "MERGED", "listing_only")
    return out


def approval_cases(verdict=approval_verdict):
    """-> [(name, ok, detail, planted-by keys)]: AWAIT-APPROVAL. `verdict` is how the selftest plants faults."""
    out = []

    def case(name, ok, detail, *keys):
        out.append((name, bool(ok), "" if ok else detail, set(keys)))

    H = "d" * 40
    OLD = "a" * 40

    def decisions(*sections):
        return "# Decisions\n\n" + "\n".join(sections) + "\n"

    def fake(texts, head=H, state="open", fail_first=0):
        """texts: the decisions.md read at each poll (the last repeats)."""
        calls = {"n": 0, "reads": 0}

        def api(method, path, **kw):
            if "/pulls/" in path:
                return {"state": state, "merged": state == "merged", "head": {"sha": head}}
            calls["reads"] += 1
            if calls["reads"] <= fail_first:
                raise Transient("gh api GET %s failed: HTTP 502" % path, "502", path)
            t = texts[min(calls["reads"] - 1 - fail_first, len(texts) - 1)]
            return {"encoding": "base64", "content": base64.b64encode(t.encode("utf-8")).decode("ascii")}
        return api, calls

    def go(texts, number=1240, wait=3600, **kw):
        api, calls = fake(texts, **kw)
        slept, said = [], []
        res = await_approval(api, number, wait, verdict=verdict, sleep=slept.append, clock=_ticker(), log=said.append)
        return res, slept, said, calls

    PC = "## 2026-12-23 Project Claude: "
    appr = decisions(PC + "#1240 approved; next steps\n\n**#1240 (GAME-WIDTH PR 3) approved at %s** (Gate green).\n" % H[:7])
    (code, line), slept, _, _ = go([appr])
    case("AWAIT-APPROVAL: \"#N approved at <the head>\" in a Project Claude section ends the wait at once, exit 0, no sleep",
         code == 0 and "approved" in line and not slept, "%s %s %s" % (code, line, slept))
    (code, line), slept, _, _ = go([decisions(PC + "#1240 approved\n")])
    case("a bare \"#N approved\" counts", code == 0 and not slept, "%s %s" % (code, line))
    (code, line), slept, _, _ = go([decisions(PC + "#1241 approved; #12400 approved\n")], number=1240, wait=900)
    case("an approval for another PR number (#1241, #12400) is not #1240's: it times out",
         code == 1 and line.startswith("needs Project Claude:"), "%s %s" % (code, line), "number")
    (code, line), slept, _, _ = go([decisions(PC + "#124 approved\n")], number=12, wait=900)
    case("#12 does not match inside #124", code == 1 and line.startswith("needs Project Claude:"), "%s %s" % (code, line), "number")
    (code, line), _, _, _ = go([decisions(PC + "#1240 approved at %s\n" % OLD[:7])], wait=900)
    case("an approval for an older head is no approval for this one: it times out, naming Project Claude",
         code == 1 and line.startswith("needs Project Claude:") and "#1240" in line, "%s %s" % (code, line), "head")
    (code, line), _, _, _ = go([decisions(PC + "#1240 approved, for the head that merges main in.\n")])
    case("\"for the head that merges main in\" counts at any head", code == 0, "%s %s" % (code, line))
    (code, line), _, _, _ = go([decisions(PC + "#1240: stop. The check is wrong.\n")])
    case("\"#N: stop\" ends the wait, exit 1, quoting its line", code == 1 and line.startswith("stopped #1240:") and "check is wrong" in line,
         "%s %s" % (code, line), "stop")
    (code, line), _, _, _ = go([decisions(PC + "#1240 not approved: the maths in Q7\n")])
    case("\"#N not approved\" is a stop, never an approval", code == 1 and line.startswith("stopped"), "%s %s" % (code, line), "stop")
    (code, line), _, _, _ = go([decisions(PC + "#1240 stops; read the entry\n\n" + PC + "#1240 approved\n")])
    case("the newest ruling wins: a stop above an older approval stops", code == 1 and line.startswith("stopped"), "%s %s" % (code, line), "stop")
    (code, line), _, _, _ = go([decisions(PC + "#1240 approved\n\n" + PC + "#1240: stop\n")])
    case("the newest ruling wins: an approval above an older stop approves", code == 0, "%s %s" % (code, line))
    req = decisions("## 2026-12-23 home GAME-WIDTH PR 3 (#1240) is Gate green, awaiting \"#1240 approved\"\n"
                    "Waiting for \"#1240 approved\" from Project Claude; #1240 approved is what I need.\n")
    (code, line), _, _, _ = go([req], wait=900)
    case("a lane's request, quoting the phrase under its own heading, is not an approval",
         code == 1 and line.startswith("needs Project Claude:"), "%s %s" % (code, line), "section")
    quoted = decisions(PC + "the lane is awaiting \"#1240 approved\" (not written yet); until #1240 approved nothing merges\n")
    (code, line), _, _, _ = go([quoted], wait=900)
    case("under a Project Claude heading, a quoted or awaiting/until phrase is still no approval",
         code == 1 and line.startswith("needs Project Claude:"), "%s %s" % (code, line), "quoted")
    (code, line), slept, said, calls = go([decisions(), decisions(), appr], wait=7200)
    case("an approval that arrives on the third poll is found: two sleeps of 600 s, exit 0",
         code == 0 and slept == [APPROVAL_POLL_S, APPROVAL_POLL_S] and calls["reads"] == 3, "%s %s %s" % (code, slept, calls))
    (code, line), slept, _, _ = go([decisions()], wait=3600)
    case("nothing by --wait: exit 1 \"needs Project Claude:\", after polling up to the wait",
         code == 1 and line.startswith("needs Project Claude:") and "3600" in line and len(slept) >= 2, "%s %s %s" % (code, line, slept))
    (code, line), slept, said, _ = go([appr], fail_first=1, wait=3600)
    case("a failed read is logged and the next poll reads again", code == 0 and slept == [APPROVAL_POLL_S] and
         any("read failed" in m for m in said), "%s %s %s" % (code, slept, said))
    (code, line), _, _, _ = go([appr], state="closed")
    case("a PR that is not open ends the wait without reading", code == 1 and "not open" in line, "%s %s" % (code, line))
    return out


def carry_cases(carries=approval_carries, verdict=approval_verdict):
    """-> [(name, ok, detail, planted-by keys)]: APPROVAL-CARRY. A little repository: the PR changes a.py, approved at
    OLD; main then moves from M0 to M1; HEAD merges main in."""
    out = []
    OLD, HEAD, OWN, M0, M1 = "a" * 40, "d" * 40, "e" * 40, "1" * 40, "2" * 40

    def repo(since=((HEAD, (OLD, M1)),), head_files=("a.py",), trees=None, on_main=(M0, M1), status="ahead",
             broken=None, truncated=False):
        base = {"a.py": "a0", "b.py": "b0"}
        t = {OLD: dict(base, **{"a.py": "a1"}), M0: base, M1: dict(base, **{"b.py": "b1"}),
             HEAD: {"a.py": "a1", "b.py": "b1", "docs/handover/cloud.md": "h1"}}
        for k, v in (trees or {}).items():
            t[k] = dict(t[k], **v)

        def api(method, path, **kw):
            rest = path[len(R) + 1:].split("?")[0]
            if broken and broken in rest:
                raise Refused("gh api GET %s failed: HTTP 404" % path)
            if rest.startswith("commits/"):
                return {"sha": OLD}
            if rest.startswith("git/trees/"):
                return {"truncated": truncated, "tree": [{"path": p, "sha": v, "mode": "100644", "type": "blob"}
                                                         for p, v in t[rest.rsplit("/", 1)[1]].items()]}
            left, right = rest[len("compare/"):].split("...")
            if right == "main":
                return {"status": "ahead" if left in on_main else "diverged"}
            if left == "main":
                names = ("a.py",) if right == OLD else head_files
                return {"merge_base_commit": {"sha": M0 if right == OLD else M1},
                        "files": [{"filename": n} for n in names]}
            return {"status": status, "total_commits": len(since),
                    "commits": [{"sha": c, "parents": [{"sha": x} for x in ps]} for c, ps in since]}
        return api

    def case(name, want, *keys, **kw):
        got = carries(repo(**kw), OLD[:8], HEAD)
        out.append(("APPROVAL-CARRY: " + name, got is want, "" if got is want else "got %s" % got, set(keys)))

    case("a merge of main only, plus a handover entry: the approval counts", True,
         head_files=("a.py", "docs/handover/cloud.md"))
    case("one more commit of the lane's own: does not", False, "merges",
         since=((OWN, (OLD,)), (HEAD, (OWN, M1))))
    case("a merge of a branch that is not main: does not", False, "merges", on_main=(M0,))
    case("a merge that changes one of the PR's files: does not", False, "bytes", trees={HEAD: {"a.py": "a2"}})
    case("a merge that changes a file the PR did not: does not", False, "files",
         head_files=("a.py", "b.py"), trees={HEAD: {"b.py": "b2"}})
    case("a merge that keeps the branch's copy of a file main changed since (main's change undone): does not", False, "main",
         trees={M1: {"a.py": "a9"}})
    case("a rebased or unrelated head: does not", False, status="diverged")
    case("an unreadable comparison: does not", False, broken="compare/main...")
    case("an unreadable commit list: does not", False, broken="compare/" + OLD)
    case("a truncated tree: does not", False, truncated=True)

    PC = "## 2026-12-27 Project Claude: "
    old = "# Decisions\n\n" + PC + "#1240 approved at %s\n" % OLD[:8]
    for name, text, carried, want in (
            ("the old head's approval, carried, is an approval and says so", old, True, "approved"),
            ("an old head's approval that does not carry is none", old, False, None),
            ("a stop written after the approval still stops",
             "# Decisions\n\n" + PC + "#1240: stop. Wrong.\n\n" + old, True, "stop")):
        kind, line = verdict(text, 1240, HEAD, lambda sha: carried)
        out.append(("APPROVAL-CARRY: " + name, kind == want and (want != "approved" or "carried from" in line),
                    "%s %s" % (kind, line), set()))
    return out


def _ticker():
    """A clock that moves 1 s a call, so a wait with a deadline ends."""
    t = [0.0]

    def clock():
        t[0] += 1.0
        return t[0]
    return clock


def jan_cases(main=check_main):
    """PROCESS-JAN 1 and 2: [(name, ok, detail)]. `main` is how the selftest plants faults. Merges A (oldest), B, C, D."""
    out = []
    T = {"A": "10:00", "B": "10:10", "C": "10:20", "D": "10:30"}
    sha = {k: k.lower() * 40 for k in T}
    def stamp(hm):
        return "2027-01-01T%s:00Z" % hm
    def run(k, concl="success", ended=None):
        r = _run(1000 + ord(k), "push", "completed" if concl else "in_progress", concl, stamp(T[k]), sha=sha[k])
        r["updated_at"] = stamp(ended or T[k])
        return r
    def gates(names):
        return lambda api, x: x[0].upper() in names
    def judge(runs, merged="ABCD", **kw):
        commits = [_commit(sha[k], "Merge %s (#1)" % k, when=stamp(T[k])) for k in sorted({r["head_sha"][0].upper() for r in runs},
                                                                                       reverse=True)]
        kw.setdefault("gate_of", gates(merged))
        return main(Fake(runs=runs, commits=commits), **kw)
    def case(name, got, ok, *said):
        out.append((name, got[0] is ok and all(x in got[1] for x in said), got[1]))
    case("(JAN-2) a going run on a green one, its merge from a green Gate: does not hold the next merge",
         judge([run("B", None), run("A")]), True, "still running", "bbbbbbb")
    case("(JAN-2) two going on a green one: a third unjudged merge is allowed",
         judge([run("C", None), run("B", None), run("A")]), True, "2 newer")
    case("(JAN-2) three already unjudged: held, as not finished",
         judge([run("D", None), run("C", None), run("B", None), run("A")]), False, "not finished", "no more than 3")
    case("(JAN-2) a going merge that was not merged on a green Gate (a direct push): held",
         judge([run("B", None), run("A")], merged="A"), False, "not finished", "green Gate")
    case("(JAN-2) nothing finished to stand on: held", judge([run("B", None)]), False, "not finished")
    case("(JAN-2) the run behind the going one is red: refused",
         judge([run("B", None), run("A", "failure")]), False, "failure")
    case("(JAN-2) an older merge went red after the newer one had landed, newer green: refused, naming every merge since",
         judge([run("C"), run("B", "failure", ended="10:25"), run("A")]), False, "failure", "ccccccc, bbbbbbb")
    case("(JAN-2) a green merge made after the red run finished clears it",
         judge([run("D"), run("C", None), run("B", "failure", ended="10:25"), run("A")][:1]
               + [run("B", "failure", ended="10:25"), run("A")]), True, "green")
    case("(JAN-2) a red run with a going fix on top: refused",
         judge([run("C", None), run("B", "failure", ended="10:15"), run("A")]), False, "failure")
    got = judge([run("B"), run("A")])
    out.append(("(JAN-2) with two green merges, the run named is the newest one's", got[0] and got[2]["id"] == 1000 + ord("B"),
                str(got[2] and got[2]["id"])))
    # PROCESS-JAN 1: which skip-marker commits need no run of their own
    def passed(files):
        return queue_only(Fake(commits=[_commit("f" * 40, QUEUE_MSG, files=files)]), "f" * 40)
    for name, files, want in (("a docs/ file no check reads", ["docs/queue/next.md", "docs/audits/notes-jan.md"], True),
                              ("a handover, which the size check reads", ["docs/queue/next.md", "docs/handover/cloud.md"], False),
                              ("docs/todo.md", ["docs/todo.md"], False),
                              ("a file outside docs/", ["docs/queue/next.md", "AGENTS.md"], False)):
        got = passed(files)
        out.append(("(JAN-1) %s is %spassed over" % (name, "" if want else "not "), got is want, str(files)))
    unrun = [_commit("f" * 40, "A note [skip ci]", files=["docs/handover/cloud.md"])]
    got = main(Fake(runs=[run("A")], commits=unrun + [_commit(sha["A"], "Merge A (#1)", when=stamp(T["A"]))]))
    case("(JAN-1) the refusal for an unrun merge says to push an unmarked commit, not only to run by hand",
         got, False, "unmarked commit", "main's head only")
    return out


def selftest():
    bad = 0
    for name, ok, detail in jan_cases():
        print("  %s  %s%s" % ("PASS" if ok else "FAIL", name, "" if ok else "   -> " + detail))
        bad += not ok
    for label, kw in (("only the newest merge is judged", dict(older=False)),
                      ("any going merge counts as judged on a green Gate", dict(gate_of=lambda a, x: True)),
                      ("a merge landed while the run was going clears its red", dict(clears_after_red=False))):
        failed = [n for n, ok, _ in jan_cases(main=lambda api, **k: check_main(api, **dict(k, **kw))) if not ok]
        print("  %s  planted fault (%s): %d case(s) catch it" % ("PASS" if failed else "FAIL", label, len(failed)))
        bad += not failed
    for name, ok, detail in cases():
        print("  %s  %s%s" % ("PASS" if ok else "FAIL", name, "" if ok else "   -> " + detail))
        bad += not ok
    # the cases must be sensitive: with the red-main check removed, they have to notice
    mutant = [n for n, ok, _ in cases(main_check=lambda api: (True, "mutant: always green", None)) if not ok]
    sens = {"red main refuses, and nothing is merged or commented", "main in progress refuses (never assumed green)",
            "main cancelled refuses", "no main run at all refuses"}
    missed = sorted(sens - set(mutant))
    print("  %s  removing the red-main check fails %d of %d main cases%s" % (
        "PASS" if not missed else "FAIL", len(sens) - len(missed), len(sens), "" if not missed else ": still passing " + str(missed)))
    bad += bool(missed)
    # PHONE-FIT-CHANGED-GAMES: with the phone-fit check removed, the red and not-started cases must notice
    mutant = {n for n, ok, _ in phone_fit_cases(phone_check=lambda api, pr: (True, "mutant: always green")) if not ok}
    sens = {n for n, _, _ in phone_fit_cases() if n.startswith("(a') a red phone-fit") or n.startswith("(a') no phone-fit run")}
    print("  %s  removing the phone-fit check fails %d of %d red and not-started cases" % (
        "PASS" if sens and sens <= mutant else "FAIL", len(sens & mutant), len(sens)))
    bad += not (sens and sens <= mutant)
    # ... and the jobs cases must catch the run-only judge (cases i, ii and iv)
    old = [n for n, ok, _ in cases(main_check=check_main_run_only) if not ok]
    allc = [n for n, _, _ in cases()]
    for tag in ("(i)", "(ii)", "(iv)"):
        caught = [n for n in old if n.startswith(tag)]
        total = [n for n in allc if n.startswith(tag)]
        print("  %s  planting the run-only check_main() fails %d of %d %s cases" % (
            "PASS" if caught else "FAIL", len(caught), len(total), tag))
        bad += not caught
    # GATE-FIX: the old judge (the newest run, whatever commit it ran on) must fail the unrun-merge case, and a builder
    # that copies the body as it is must fail the disarm case
    old_b = [n for n, ok, _ in cases(main_check=lambda api: check_main(api, merge_of=newest_run_commit)) if not ok]
    caught = [n for n in old_b if n.startswith("(b') a merge with no run")]
    print("  %s  planting the newest-run judge (no merge check) fails the unrun-merge case" % ("PASS" if caught else "FAIL"))
    bad += not caught
    old_q = [n for n, ok, _ in cases(main_check=lambda api: check_main(api, merge_of=lambda a: newest_merge(a, queue=False)))
             if not ok]
    caught = [n for n in old_q if "MERGE-GUARD-QUEUE" in n and "only docs/queue/" in n]
    print("  %s  planting bots-only newest_merge() (a person's queue commit is an unrun merge) fails the queue-only case" % (
        "PASS" if caught else "FAIL"))
    bad += not caught
    old_a = [n for n, ok, _ in cases(clean=lambda t: t) if not ok]
    caught = [n for n in old_a if n.startswith("(a)")]
    print("  %s  planting a squash message copied as it is fails the disarm case" % ("PASS" if caught else "FAIL"))
    bad += not caught
    # CLOUD-LEAN: the watch's four outcomes, and a watch that reports green while a job still runs must be CAUGHT
    for name, ok, detail in watch_cases():
        print("  %s  %s%s" % ("PASS" if ok else "FAIL", name, "" if ok else "   -> " + detail))
        bad += not ok
    planted = [n for n, ok, _ in watch_cases(state=watch_state_run_only) if not ok]
    caught = [n for n in planted if "while jobs still run" in n]
    print("  %s  planted fault (a watch that trusts the run's own status, green while a job still runs): %s (%d case(s) fail)" % (
        "PASS" if caught else "FAIL", "CAUGHT" if caught else "NOT CAUGHT", len(planted)))
    bad += not caught
    planted = [n for n, ok, _ in watch_cases(pick=head_literally) if not ok]
    caught = [n for n in planted if "[skip ci] bot commit" in n]
    print("  %s  planted fault (a default that takes main's head as it is, a bot skip-marker commit): %s" % (
        "PASS" if caught else "FAIL", "CAUGHT" if caught else "NOT CAUGHT"))
    bad += not caught
    # MERGE-PR-ROBUST: the new cases pass, and each planted fault (the behaviour before, or a naive fix) is caught
    for name, ok, detail, _ in robust_cases():
        print("  %s  %s%s" % ("PASS" if ok else "FAIL", name, "" if ok else "   -> " + detail))
        bad += not ok
    plants = (("retry", "gh_api before (one try, every failure plain Refused)", dict(retry=old_api)),
              ("sizes", "run_jobs before (50 a page only)", dict(sizes=(JOBS_PER_PAGE,))),
              ("naive", "a naive retry (re-sends PUT and POST, retries a 4xx)", dict(retry=naive_retry)),
              ("head", "the guard before (no expected head: GitHub's stale head judged)", dict(use_head=False)),
              ("grace", "the watch before (no registration grace)", dict(grace=0)),
              ("json", "gh_raw before (a malformed reply crashes, never Transient)", dict(parse=plain_parse)))
    want = robust_cases()
    for key, label, kw in plants:
        must = [n for n, _, _, ps in want if key in ps]
        failed = {n for n, ok, _, _ in robust_cases(**kw) if not ok}
        missed = [n for n in must if n not in failed]
        print("  %s  planted fault (%s): %d of %d case(s) catch it%s" % (
            "PASS" if not missed else "FAIL", label, len(must) - len(missed), len(must),
            "" if not missed else "; NOT caught by " + str(missed)))
        bad += bool(missed) or not must
    # MERGE-GUARD (a''): the cases pass, and each planted fault is caught
    for name, ok, detail, _ in fresh_cases():
        print("  %s  %s%s" % ("PASS" if ok else "FAIL", name, "" if ok else "   -> " + detail))
        bad += not ok
    plants = (("removed", "(a'') removed (always fresh)", lambda api, pr, waived=False: (True, "mutant: always fresh")),
              ("started_at", "the Gate check's own started_at in place of its run's created_at",
               lambda api, pr, waived=False: check_fresh(api, pr, waived, gate_when=lambda a, s, g: (g["id"], g.get("started_at")))),
              ("bots", "bot skip-marker commits counted as main's newest merge",
               lambda api, pr, waived=False: check_fresh(api, pr, waived, merge_of=head_literally)),
              ("queue", "a person's docs/queue/ skip-marker commit counted as main's newest merge",
               lambda api, pr, waived=False: check_fresh(api, pr, waived, merge_of=lambda a: newest_merge(a, queue=False))),
              ("inverted", "the ancestor test inverted",
               lambda api, pr, waived=False: check_fresh(api, pr, waived, inside=lambda a, b, h: not in_branch(a, b, h))))
    want = fresh_cases()
    for key, label, planted in plants:
        must = [n for n, _, _, ps in want if key in ps]
        failed = {n for n, ok, _, _ in fresh_cases(fresh=planted) if not ok}
        missed = [n for n in must if n not in failed]
        print("  %s  planted fault (%s): %d of %d case(s) catch it%s" % (
            "PASS" if not missed else "FAIL", label, len(must) - len(missed), len(must),
            "" if not missed else "; NOT caught by " + str(missed)))
        bad += bool(missed) or not must
    # SMART-GUARD: the cases pass, and each planted fault is caught
    for name, ok, detail, _ in smart_cases():
        print("  %s  %s%s" % ("PASS" if ok else "FAIL", name, "" if ok else "   -> " + detail))
        bad += not ok
    want, real_gate, real_phone, real_drop = smart_cases(), overlap_gate, overlap_phone, _other_pages_dropped
    for key, label in (("overlap", "an overlap ignored (the judge always lets a merge through)"),
                       ("newest", "only main's newest merge read"),
                       ("perpage", "every check treated as per-page (the flag ignored the lenient way)"),
                       ("cross", "check-levels, which compares pages, declared per-page"),
                       ("sharedpr", "a PR's shared-file change not keeping the check strict")):
        if key == "overlap":
            globals()["overlap_gate"] = lambda *a, **k: None
            globals()["overlap_phone"] = lambda *a, **k: None
        if key == "perpage":
            globals()["overlap_gate"] = lambda deps, dmap, P, M, strict=False: real_gate(
                deps, {k: dict(v, per_page=True) for k, v in dmap.items()}, P, M, strict)
        if key == "sharedpr":
            globals()["_other_pages_dropped"] = lambda real, mine_p: [
                f for f in real if own_page(f) is None or own_page(f) in {own_page(m) for m in mine_p}]
        try:
            got = smart_cases(newest_only=(key == "newest"), cross_declared=(key == "cross"))
        finally:
            globals()["overlap_gate"], globals()["overlap_phone"] = real_gate, real_phone
            globals()["_other_pages_dropped"] = real_drop
        must = [n for n, _, _, ps in want if key in ps]
        failed = {n for n, ok, _, _ in got if not ok}
        missed = [n for n in must if n not in failed]
        print("  %s  planted fault (%s): %d of %d case(s) catch it%s" % (
            "PASS" if not missed else "FAIL", label, len(must) - len(missed), len(must),
            "" if not missed else "; NOT caught by " + str(missed)))
        bad += bool(missed) or not must
    # MERGE-RUNS-DIRECT: the cases pass, and each planted fault is caught
    for name, ok, detail, _ in direct_cases():
        print("  %s  %s%s" % ("PASS" if ok else "FAIL", name, "" if ok else "   -> " + detail))
        bad += not ok
    real = runs_on

    def any_sha(*a, **k):
        return real(*a, **dict(k, on_sha=lambda r, s: True))

    want = direct_cases()
    for key, label in (("sha", "runs_on() keeping a run on another commit"),
                       ("conflict", "the conflict check removed")):
        globals()["runs_on"] = any_sha if key == "sha" else real
        try:
            got = direct_cases(conflict=(lambda n, pr, ok, why: None) if key == "conflict" else check_conflict)
        finally:
            globals()["runs_on"] = real
        must = [n for n, _, _, ps in want if key in ps]
        failed = {n for n, ok, _, _ in got if not ok}
        missed = [n for n in must if n not in failed]
        print("  %s  planted fault (%s): %d of %d case(s) catch it%s" % (
            "PASS" if not missed else "FAIL", label, len(must) - len(missed), len(must),
            "" if not missed else "; NOT caught by " + str(missed)))
        bad += bool(missed) or not must
    # CI-IMAGE: the rerun's cases pass, and each planted fault is caught
    for name, ok, detail, _ in rerun_cases():
        print("  %s  %s%s" % ("PASS" if ok else "FAIL", name, "" if ok else "   -> " + detail))
        bad += not ok
    want = rerun_cases()
    for key, label, kw in (("steps", "a rerun that ignores the failed step (any failed job is re-run)",
                            dict(startup=lambda api, rid, jobs_of=None: (["any"], ["Initialize containers"])
                                 if any(j.get("conclusion") not in JOB_OK for j in (jobs_of or run_jobs)(api, rid)) else None)),
                           ("earlier", "a rerun that looks only for a failed upload step, whatever failed before it",
                            dict(startup=lambda api, rid, jobs_of=None: (["any"], ["upload"])
                                 if any(st.get("name") in UPLOAD_STEPS and st.get("conclusion") not in JOB_OK
                                        for j in (jobs_of or run_jobs)(api, rid) for st in (j.get("steps") or []))
                                 else startup_failure(api, rid, jobs_of))),
                           ("attempt", "a rerun that ignores run_attempt (every red run is re-run)", dict(first_only=False))):
        must = [n for n, _, _, ps in want if key in ps]
        failed = {n for n, ok, _, _ in rerun_cases(**kw) if not ok}
        missed = [n for n in must if n not in failed]
        print("  %s  planted fault (%s): %d of %d case(s) catch it%s" % (
            "PASS" if not missed else "FAIL", label, len(must) - len(missed), len(must),
            "" if not missed else "; NOT caught by " + str(missed)))
        bad += bool(missed) or not must
    # CI-SPEED (b''): the nightly cases pass, and each planted fault is caught
    for name, ok, detail, _ in nightly_cases():
        print("  %s  %s%s" % ("PASS" if ok else "FAIL", name, "" if ok else "   -> " + detail))
        bad += not ok
    want = nightly_cases()
    must = [n for n, _, _, ps in want if "any_event" in ps]
    failed = {n for n, ok, _, _ in nightly_cases(main=lambda api: check_main(api, push_first=False)) if not ok}
    caught = bool(must) and all(n in failed for n in must)
    print("  %s  planted fault (a manual run beside a green push run judged as main's own): %s" % (
        "PASS" if caught else "FAIL", "CAUGHT" if caught else "NOT CAUGHT"))
    bad += not caught
    for key, label, planted in (
            ("listing_only", "the full runs read from the filtered listing alone",
             lambda api, jobs_of=None, now=None: check_nightly(api, jobs_of or run_jobs, now, direct=False)),
            ("none", "the nightly never read (always ok)", lambda api, jobs_of=None, now=None: (True, "mutant: no nightly check", None)),
            ("no_warning", "the 36-hour warning never printed",
             lambda api, jobs_of=None, now=None: (lambda r: (r[0], "" if r[1].startswith("warning:") else r[1], r[2]))(check_nightly(api, jobs_of or run_jobs, now))),
            ("schedule_only", "only scheduled runs are read (a manual nightly is invisible)",
             lambda api, jobs_of=None, now=None: check_nightly(api, jobs_of or run_jobs, now) if full_runs(api, "schedule") else (True, "mutant", None)),
            ("any_dispatch", "any manual run clears a red nightly, whenever it ran or however it ended",
             lambda api, jobs_of=None, now=None: (True, "mutant", None) if full_runs(api, "workflow_dispatch") else check_nightly(api, jobs_of or run_jobs, now)),
            ("never_clears", "a red nightly is never cleared (no dispatch read)",
             lambda api, jobs_of=None, now=None: (lambda r: (r[0] and True, r[1], r[2]))(
                 (False, "mutant: red nightly never cleared", full_runs(api, "schedule")[0])
                 if full_runs(api, "schedule") and full_runs(api, "schedule")[0].get("conclusion") == "failure"
                 else check_nightly(api, jobs_of or run_jobs, now)))):
        must = [n for n, _, _, ps in want if key in ps]
        failed = {n for n, ok, _, _ in nightly_cases(nightly=planted) if not ok}
        missed = [n for n in must if n not in failed]
        print("  %s  planted fault (%s): %d of %d case(s) catch it%s" % (
            "PASS" if not missed else "FAIL", label, len(must) - len(missed), len(must),
            "" if not missed else "; NOT caught by " + str(missed)))
        bad += bool(missed) or not must
    # AWAIT-APPROVAL: the cases pass, and each planted fault is caught
    for name, ok, detail, _ in approval_cases():
        print("  %s  %s%s" % ("PASS" if ok else "FAIL", name, "" if ok else "   -> " + detail))
        bad += not ok
    want = approval_cases()
    first_num = lambda t: int(re.search(r"#(\d+) approved", t).group(1)) if re.search(r"#(\d+) approved", t) else 0
    for key, label, planted in (
            ("number", "the PR number is ignored (any PR's approval counts)",
             lambda text, number, head, carries: approval_verdict(text, first_num(text) or number, head, carries)),
            ("head", "the head is ignored (an older head's approval counts)",
             lambda text, number, head, carries: approval_verdict(text, number, None)),
            ("stop", "a stop is never read",
             lambda text, number, head, carries: approval_verdict(re.sub(r"\b(stop|stops|not approved)\b", "x", text), number, head,
                                                                  carries)),
            ("section", "every section rules, not only Project Claude's",
             lambda text, number, head, carries: approval_verdict(
                 re.sub(r"^## ", "## Project Claude ", text, flags=re.M), number, head, carries)),
            ("quoted", "a quoted or awaiting phrase counts",
             lambda text, number, head, carries: approval_verdict(re.sub(r"[\"\u201c]|\b(awaiting|until)\b", "", text), number,
                                                                  head, carries))):
        must = [n for n, _, _, ps in want if key in ps]
        failed = {n for n, ok, _, _ in approval_cases(verdict=planted) if not ok}
        missed = [n for n in must if n not in failed]
        print("  %s  planted fault (%s): %d of %d case(s) catch it%s" % (
            "PASS" if not missed else "FAIL", label, len(must) - len(missed), len(must),
            "" if not missed else "; NOT caught by " + str(missed)))
        bad += bool(missed) or not must
    # APPROVAL-CARRY: the cases pass, and each condition switched off is caught
    for name, ok, detail, _ in carry_cases():
        print("  %s  %s%s" % ("PASS" if ok else "FAIL", name, "" if ok else "   -> " + detail))
        bad += not ok
    want = carry_cases()
    for key, label in (("merges", "any added commit is taken as a merge of main"), ("files", "the PR may gain files"),
                       ("bytes", "the PR's files may change"), ("main", "main's changes to the PR's files are not looked at")):
        must = [n for n, _, _, ps in want if key in ps]
        failed = {n for n, ok, _, _ in carry_cases(
            carries=lambda api, a, h: approval_carries(api, a, h, skip=(key,))) if not ok}
        missed = [n for n in must if n not in failed]
        print("  %s  planted fault (%s): %d of %d case(s) catch it%s" % (
            "PASS" if not missed else "FAIL", label, len(must) - len(missed), len(must),
            "" if not missed else "; NOT caught by " + str(missed)))
        bad += bool(missed) or not must
    print("%s" % ("selftest FAILED" if bad else "selftest passed"))
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("number", nargs="?", type=int)
    ap.add_argument("--override", help="Jon's ruling and its date; waives the main-is-green rule only")
    ap.add_argument("--wait", type=int, default=0, help="seconds to poll while a check is unfinished (default 0: refuse)")
    ap.add_argument("--watch", action="store_true", help="after a merge, watch main's run on the squash commit (up to --wait)")
    ap.add_argument("--watch-main", nargs="?", const="", metavar="SHA",
                    help="watch main's run on SHA (default: main's newest merge, bot skip-marker commits passed over); "
                         "one line, exit 0 only if GREEN")
    ap.add_argument("--head", metavar="SHA",
                    help="the commit expected at the PR's head (default: this checkout's HEAD when it is on the PR's "
                         "branch); until GitHub reports it nothing is judged, and --wait is the ceiling")
    ap.add_argument("--await-approval", action="store_true", dest="await_approval",
                    help="AWAIT-APPROVAL: first wait for \"#N approved\" in docs/queue/decisions.md on main (read every 10 "
                         "min for --wait seconds, default 4 h; \"#N: stop\" ends it), then merge as usual")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    note = lambda m: print(m, file=sys.stderr)   # progress to stderr: stdout carries the one line
    api = with_retry(gh_raw, log=note)
    if a.watch_main is not None:
        if a.number or a.override is not None or a.watch:
            ap.error("--watch-main takes no PR number, --override or --watch")
        sha = a.watch_main.strip().lower()
        if sha and not re.fullmatch(r"[0-9a-f]{7,40}", sha):
            ap.error("--watch-main takes a commit sha (7 to 40 hex digits)")
        if a.head:
            ap.error("--watch-main takes no --head")
        code, line, to_stderr = watch_cmd(api, sha, a.wait, log=note, rerun=Rerunner(api, note))
        print(line, file=sys.stderr if to_stderr else sys.stdout)
        return code
    if not a.number:
        ap.error("a PR number is required")
    head = (a.head or "").strip().lower()
    if a.head is not None and not re.fullmatch(r"[0-9a-f]{7,40}", head):
        ap.error("--head takes a commit sha (7 to 40 hex digits)")
    wait = a.wait
    if a.await_approval:
        wait = a.wait or APPROVAL_WAIT_S
        code, line = await_approval(api, a.number, wait, log=note)
        if code:
            print(line)
            return 1
        note("approved: " + line)
    return merge_and_report(api, a.number, a.override, wait, a.watch, note=note, head=head or None, local=git_local,
                            rerun=Rerunner(api, note))


if __name__ == "__main__":
    sys.exit(main())
