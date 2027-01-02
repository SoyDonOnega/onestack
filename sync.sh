#!/bin/bash
# Copies the skills installed on One's Mac to this PUBLIC repo and pushes the changes.
# Runs every hour and when a skill is added or removed (com.onega.skills-sync). One way only: Mac to repo.
# A skill is published only when the README has a row that links to skills/<name>.
set -uo pipefail
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin"
export GIT_TERMINAL_PROMPT=0
REPO="$(cd "$(dirname "$0")" && pwd)"
SRC="${SKILLS_SRC:-$HOME/.claude/skills}"
PSTACK="${PSTACK_SRC:-$HOME/.claude/skill-data/pstack}"
WORDS="${PRIVATE_WORDS:-$HOME/.claude/onestack-private-words.txt}" # never in this repo
LOCK="$REPO/.git/skills-sync.lock"
say() { echo "$(date '+%F %T') $1"; }
notify() { say "$1"; [ -n "${NO_NOTIFY:-}" ] || osascript -e "display notification \"$1\" with title \"Copia de skills\"" >/dev/null 2>&1; }
stop() { notify "$1"; exit 1; }

find "$LOCK" -maxdepth 0 -mmin +60 -exec rmdir {} \; 2>/dev/null
mkdir "$LOCK" 2>/dev/null || exit 0
NEW="$(mktemp -d)"
trap 'rmdir "$LOCK" 2>/dev/null; rm -rf "$NEW"' EXIT
cd "$REPO" || exit 1
[ "$(git branch --show-current)" = main ] || stop "El repo no está en main: no se copia nada"
[ -s "$WORDS" ] || stop "Falta la lista de palabras privadas: no se publica nada"

# If the source is missing or nearly empty, keep the copy
n=$(find "$SRC" -mindepth 2 -maxdepth 2 -name SKILL.md 2>/dev/null | wc -l | tr -d ' ')
[ "$n" -ge 5 ] || stop "Solo hay $n skills instaladas: no se toca la copia"
[ -f "$PSTACK/skills/poteto-mode/SKILL.md" ] || stop "Falta la biblioteca pstack: no se toca la copia"

# Prepare the copy outside the repo and check it there
skip=(--exclude=.git --exclude=__pycache__ --exclude=.DS_Store --exclude=node_modules --exclude='.env*' --exclude=/install.json)
mkdir -p "$NEW/skills" "$NEW/skill-data"
waiting=""
for d in "$SRC"/*/; do
  s="$(basename "$d")"
  if ! grep -qF "](skills/$s)" README.md; then waiting="$waiting $s"; continue; fi
  [ -L "${d%/}" ] && stop "La skill $s es un enlace y no se puede copiar"
  rsync -a "${skip[@]}" "$d" "$NEW/skills/$s/" || stop "No se ha podido copiar $s"
done
rsync -a "${skip[@]}" "$PSTACK/" "$NEW/skill-data/pstack/" || stop "No se ha podido copiar pstack"

if grep -rqIE 'sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9]|AKIA[0-9A-Z]{16}|xox[baprs]-[0-9A-Za-z]|-----BEGIN [A-Z ]*PRIVATE KEY|AIza[0-9A-Za-z_-]{30,}|xai-[A-Za-z0-9]{20,}|[sr]k_(live|test)_[A-Za-z0-9]{16,}|lin_api_[A-Za-z0-9]{20,}|ntn_[A-Za-z0-9]{20,}' "$NEW"; then
  stop "Hay algo que parece una clave en una skill: no se publica nada"
fi
found=$(grep -v '^[[:space:]]*$' "$WORDS" | grep -rlIiF -f - "$NEW" README.md UPDATES.md 2>/dev/null | head -3 | sed "s#$NEW/##" | paste -sd ' ' -)
[ -z "$found" ] || stop "Hay palabras privadas en $found: no se publica nada"

mkdir -p skills skill-data
rsync -a --delete "$NEW/skills/" skills/ || stop "No se han podido copiar las skills"
rsync -a --delete "$NEW/skill-data/" skill-data/ || stop "No se ha podido copiar pstack"
python3 build_plugin.py || stop "No se ha podido generar el plugin"

# Say once which skills are installed but not published
if [ "$waiting" != "$(cat .git/skills-waiting 2>/dev/null)" ]; then
  [ -z "$waiting" ] || notify "Sin publicar, porque no están en el README:$waiting"
  echo "$waiting" > .git/skills-waiting
fi

git add -A -f -- skills skill-data plugin || stop "No se han podido preparar los cambios"
if ! git diff --cached --quiet -- skills skill-data plugin; then
  what=$(git diff --cached --name-only -- skills skill-data | cut -d/ -f2 | sort -u | paste -sd ' ' -)
  what="${what:-plugin}"
  git -c user.name=SoyDonOnega -c user.email=179949984+SoyDonOnega@users.noreply.github.com \
    commit -q -m "Update skills: $what" -- skills skill-data plugin || stop "No se ha podido guardar la copia"
  say "guardado: $what"
fi

# Push what is pending, also from an earlier run without network
git rev-parse -q --verify origin/main >/dev/null || stop "Falta la referencia origin/main: no se sabe qué queda por subir"
[ -z "$(git log --oneline origin/main..HEAD)" ] && exit 0
curl -fsI -m 10 https://github.com >/dev/null 2>&1 || { say "sin red: se sube en la próxima"; exit 0; }
git fetch -q origin main || stop "No se ha podido leer GitHub: revisa la sesión de gh"
git rebase -q --autostash origin/main || { git rebase --abort 2>/dev/null; stop "La copia choca con cambios en GitHub: hay que mirarlo"; }
git push -q origin main || stop "No se ha podido subir la copia"
say "subido"
