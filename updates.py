#!/usr/bin/env python3
"""Checks whether the originals of the third-party skills have changed. It installs nothing.

Compares the copied version of each skill (sources.json) with the latest one in its repo,
writes UPDATES.md and notifies only what is new since the last notice. The task
com.onega.skills-updates runs it daily, but it looks only when six days have passed.
Usage: updates.py [--now]
"""
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

os.environ["PATH"] = f"{Path.home()}/.local/bin:/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin"
os.environ["GIT_TERMINAL_PROMPT"] = "0"
REPO = Path(__file__).resolve().parent
CLAUDE = Path(os.environ.get("CLAUDE_HOME", Path.home() / ".claude"))
CACHE = Path(os.environ.get("UPDATES_CACHE", Path.home() / "Library/Caches/skills-updates"))
BASE = os.environ.get("UPSTREAM_BASE", "https://github.com")
STATE = CACHE / "state.json"
ME = ["-c", "user.name=SoyDonOnega", "-c", "user.email=179949984+SoyDonOnega@users.noreply.github.com"]


def say(msg):
    print(time.strftime("%F %T"), msg, flush=True)


def notify(msg):
    say(msg)
    if not os.environ.get("NO_NOTIFY"):
        text = msg.replace("\\", "").replace('"', "'")
        subprocess.run(["osascript", "-e", f'display notification "{text}" with title "Novedades en tus skills"'], capture_output=True)


def git(*args, cwd, ok=(0,), raw=False):
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, timeout=600)
    if ok is not None and r.returncode not in ok:
        raise RuntimeError(f"git {args[0]}: {r.stderr.decode(errors='replace').strip()[-300:]}")
    return r.stdout if raw else r.stdout.decode(errors="replace").strip()


def fetch(repo):
    d = CACHE / repo.replace("/", "__")
    if not d.exists():
        git("clone", "-q", "--bare", "--filter=blob:none", f"{BASE}/{repo}", str(d), cwd=CACHE)
    branch = git("ls-remote", "--symref", "origin", "HEAD", cwd=d).split()[1]
    git("fetch", "-q", "--filter=blob:none", "origin", f"+{branch}:refs/latest", cwd=d)
    return d


def blob(d, commit, path):
    r = subprocess.run(["git", "show", f"{commit}:{path}"], cwd=d, capture_output=True, timeout=600)
    return r.stdout if r.returncode == 0 else None


def clash(old, mine, new):
    """True when the change in the original and the local one touch the same lines."""
    if b"\0" in old + mine + new:
        return True
    with tempfile.TemporaryDirectory() as t:
        names = []
        for n, data in (("mine", mine), ("old", old), ("new", new)):
            p = Path(t, n)
            p.write_bytes(data)
            names.append(str(p))
        return subprocess.run(["git", "merge-file", "-p", *names], capture_output=True).returncode != 0


def look(s, d):
    """Compares a skill with its original. None when it has not changed."""
    old, path = s["commit"], s["path"]
    git("cat-file", "-e", f"{old}^{{commit}}", cwd=d)
    now = git("rev-parse", "-q", "--verify", f"refs/latest:{path}", cwd=d, ok=(0, 1, 128))
    if not now:
        return {"seen": "gone", "gone": True}
    if now == git("rev-parse", f"{old}:{path}", cwd=d):
        return None
    changed = [f for f in git("diff", "--no-renames", "--name-only", "-z", old, "refs/latest", "--", path, cwd=d).split("\0") if f]
    clashes, edited = [], False
    for f in changed:
        rel = f[len(path) + 1:]
        local = CLAUDE / s["local"] / s.get("rename", {}).get(rel, rel)
        a, b = blob(d, old, f), blob(d, "refs/latest", f)
        mine = local.read_bytes() if local.is_file() else None
        if mine == a or mine == b:
            continue
        edited = True
        if None in (a, b, mine) or clash(a, mine, b):
            clashes.append(rel)
    log = git("log", "--format=%h%x09%cs%x09%s", f"{old}..refs/latest", "--", path, cwd=d).splitlines()
    return {"seen": now, "files": len(changed), "clashes": clashes, "edited": edited,
            "log": [x.split("\t", 2) for x in log], "head": git("rev-parse", "--short", "refs/latest", cwd=d)}


def clean(text):
    for ch in "\\`*_[]<>|":
        text = text.replace(ch, "\\" + ch)
    return text[:140]


def report(news):
    out = ["# Updates in the third-party skills", ""]
    if not news:
        return "\n".join(out + ["Nothing new: every skill has the latest version of its original.", ""])
    out += ["What has changed in the originals since the version copied here. Nothing has been installed.",
            "To update one, ask Claude: \"update <skill> and keep my changes\".", ""]
    for s, r in news:
        url = f"https://github.com/{s['repo']}"
        out += [f"## {s['name']}", ""]
        if r.get("gone"):
            out += [f"**No longer in its place** in [{s['repo']}]({url}): it was removed or moved. The installed copy still works.", ""]
            continue
        if r["clashes"]:
            verdict = "**Clashes with the local changes** in " + ", ".join(f"`{c}`" for c in r["clashes"][:8]) + ". It must be merged by hand."
        elif r["edited"]:
            verdict = "Those files have local changes, but both can be merged without clashes."
        else:
            verdict = "It touches nothing changed here."
        out += [verdict, "", f"Files changed: {r['files']}. [See the folder]({url}/tree/HEAD/{s['path']}) · "
                f"[Compare the repo]({url}/compare/{s['commit'][:12]}...{r['head']})", ""]
        out += [f"- {day} · [{clean(title)}]({url}/commit/{h})" for h, day, title in r["log"][:10]]
        if len(r["log"]) > 10:
            out.append(f"- and {len(r['log']) - 10} more changes")
        out.append("")
    return "\n".join(out)


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    if "--now" not in sys.argv and time.time() - state.get("checked", 0) < 6 * 86400:
        return 0
    if not os.environ.get("UPSTREAM_BASE") and subprocess.run(["curl", "-fsI", "-m", "10", "https://github.com"], capture_output=True).returncode:
        say("sin red: se mira mañana")
        return 0
    if git("branch", "--show-current", cwd=REPO) != "main":
        notify("El repo onestack no está en main: no se ha mirado")
        return 1
    skills = json.loads((REPO / "sources.json").read_text())["skills"]
    news, failed, dirs = [], [], {}
    for s in skills:
        try:
            if s["repo"] not in dirs:
                dirs[s["repo"]] = fetch(s["repo"])
            r = look(s, dirs[s["repo"]])
            if r:
                news.append((s, r))
        except Exception as e:
            say(f"{s['name']}: {e}")
            failed.append(s["name"])
    if failed:
        notify("No se han podido mirar: " + ", ".join(failed) + ". Se repite mañana")
        return 1
    page = REPO / "UPDATES.md"
    text = report(news)
    if not page.exists() or page.read_text() != text:
        page.write_text(text)
    git("add", "UPDATES.md", cwd=REPO)
    if git("status", "--porcelain", "--", "UPDATES.md", cwd=REPO):
        git(*ME, "commit", "-q", "-m", "Update the news of third-party skills", "--", "UPDATES.md", cwd=REPO)
        if not os.environ.get("NO_PUSH"):
            subprocess.run(["bash", str(REPO / "sync.sh")])
    seen = state.get("seen", {})
    fresh = [(s, r) for s, r in news if seen.get(s["name"]) != r["seen"]]
    if fresh:
        bad = [s["name"] for s, r in fresh if r.get("clashes") or r.get("gone")]
        notify("Cambian: " + ", ".join(s["name"] for s, _ in fresh) + (". A revisar: " + ", ".join(bad) if bad else "") + ". Detalle en UPDATES.md del repo onestack")
    else:
        say(f"sin novedades nuevas ({len(skills)} miradas)")
    STATE.write_text(json.dumps({"checked": time.time(), "seen": {s["name"]: r["seen"] for s, r in news}}))
    return 0


sys.exit(main())
