#!/bin/bash
# Installs the skills of this repo on a Mac. It never replaces a skill that is already installed.
# On José's Mac it also turns on the two tasks: the hourly copy and the check for new versions.
set -euo pipefail
REPO="$(cd "$(dirname "$0")" && pwd)"
C="$HOME/.claude"
mkdir -p "$C/skills" "$C/skill-data"
differ=0
put() {
  if [ ! -e "$2" ]; then cp -R "$1" "$2"; echo "installed: $2"
  elif diff -rq -x __pycache__ -x .DS_Store -x install.json "$1" "$2" >/dev/null 2>&1; then echo "already there: $2"
  else echo "DIFFERENT, not touched: $2"; differ=1; fi
}
for s in "$REPO"/skills/*/; do s="${s%/}"; put "$s" "$C/skills/$(basename "$s")"; done
put "$REPO/skill-data/pstack" "$C/skill-data/pstack"
[ -f "$C/skills/naveta/install.json" ] || echo "For /naveta, run: /naveta setup"

[ "${OWNER:-$(gh api user -q .login 2>/dev/null || true)}" = SoyDonOnega ] || exit 0
if [ "$differ" = 1 ]; then
  echo "Tasks not turned on: the different versions on this Mac would replace the ones in the repo."
  echo "Decide which one to keep in each case and run this script again."
  exit 1
fi
if [ ! -s "$C/onestack-private-words.txt" ]; then
  echo "Tasks not turned on: write the words that must never be published in $C/onestack-private-words.txt, one per line, and run this script again."
  exit 1
fi
mkdir -p "$HOME/Library/LaunchAgents" "$HOME/Library/Logs"
[ -n "${NO_TASK:-}" ] || gh auth setup-git
for t in com.onega.skills-sync com.onega.skills-updates; do
  p="$HOME/Library/LaunchAgents/$t.plist"
  sed -e "s#__REPO__#$REPO#g" -e "s#__HOME__#$HOME#g" "$REPO/launchd/$t.plist" > "$p"
  [ -z "${NO_TASK:-}" ] || continue
  launchctl bootout "gui/$(id -u)/$t" 2>/dev/null || true
  sleep 1
  launchctl bootstrap "gui/$(id -u)" "$p"
  echo "task on: $t"
done
