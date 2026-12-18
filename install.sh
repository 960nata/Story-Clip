#!/usr/bin/env bash
# clip-studio skill installer: dependencies + skill links for every AI agent + optional Remotion project.
#
#   bash install.sh                         # deps + link skill into Claude Code, Codex, Gemini CLI, Cursor, ~/.agents
#   bash install.sh --project ../remotion-shorts   # also copy render helpers into that Remotion project
#   bash install.sh --project ./my-shorts --new    # create a fresh Remotion + three.js project there
#   bash install.sh --copy                  # copy the skill instead of symlinking (for moving to another computer)
#   bash install.sh --no-deps               # only link the skill
#   bash install.sh --uninstall             # remove the links/copies this script made (your files stay)
set -euo pipefail
SKILL="$(cd "$(dirname "$0")" && pwd)"; NAME="clip-studio"
MODE=link; PROJECT=""; NEW=0; DEPS=1; UNINSTALL=0
while [ $# -gt 0 ]; do case "$1" in
  --copy) MODE=copy; shift;; --project) PROJECT="$2"; shift 2;; --new) NEW=1; shift;;
  --no-deps) DEPS=0; shift;; --uninstall) UNINSTALL=1; shift;;
  -h|--help) sed -n 2,10p "$0"; exit 0;; *) echo "unknown option $1"; exit 1;; esac; done
ok(){ printf "  \033[32m✓\033[0m %s\n" "$*"; }; warn(){ printf "  \033[33m!\033[0m %s\n" "$*"; }; hd(){ printf "\n\033[1m%s\033[0m\n" "$*"; }

# Agent skill folders (Agent Skills standard: <dir>/<name>/SKILL.md)
TARGETS=("$HOME/.agents/skills")                       # shared standard folder (Codex, Gemini CLI, others)
[ -d "$HOME/.claude" ] && TARGETS+=("$HOME/.claude/skills")   # Claude Code
[ -d "$HOME/.codex" ]  && TARGETS+=("$HOME/.codex/skills")    # OpenAI Codex CLI
[ -d "$HOME/.gemini" ] && TARGETS+=("$HOME/.gemini/skills")   # Gemini CLI
[ -d "$HOME/.cursor" ] && TARGETS+=("$HOME/.cursor/skills")   # Cursor

if [ $UNINSTALL = 1 ]; then
  hd "Uninstall"
  for d in "${TARGETS[@]}"; do t="$d/$NAME"
    if [ -L "$t" ]; then rm "$t"; ok "removed link $t"
    elif [ -f "$t/.installed-by-clip-studio" ]; then mv "$t" "$t.removed.$(date +%s)"; ok "moved copy aside: $t.removed.*"
    fi; done
  exit 0
fi

if [ $DEPS = 1 ]; then
  hd "1. Dependencies"
  OS="$(uname -s)"; HAVE_BREW=0; command -v brew >/dev/null && HAVE_BREW=1
  # Node >= 18
  if command -v node >/dev/null && [ "$(node -p 'process.versions.node.split(".")[0]')" -ge 18 ]; then ok "node $(node -v)"
  elif [ $HAVE_BREW = 1 ]; then brew install node && ok "node installed"
  else warn "Node 18+ needed: https://nodejs.org (or: curl -fsSL https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.1/install.sh | bash && nvm install 20)"; fi
  # Python 3 + packages
  if command -v python3 >/dev/null; then ok "python3 $(python3 -V 2>&1 | cut -d' ' -f2)"
    missing=$(python3 - <<'PY'
import importlib.util as u
print(" ".join(p for m,p in [("PIL","pillow"),("numpy","numpy"),("requests","requests")] if not u.find_spec(m)))
PY
)
    if [ -n "$missing" ]; then python3 -m pip install --user --quiet $missing && ok "pip: $missing" || warn "pip install $missing failed: run it yourself"
    else ok "pillow, numpy, requests"; fi
  else warn "python3 missing: install from https://python.org"; fi
  # ffmpeg (optional: the scripts fall back to the ffmpeg bundled with Remotion)
  if command -v ffmpeg >/dev/null; then ok "ffmpeg $(ffmpeg -version | head -1 | cut -d' ' -f3)"
  elif [ $HAVE_BREW = 1 ]; then brew install ffmpeg && ok "ffmpeg installed"
  elif [ "$OS" = Linux ] && command -v apt-get >/dev/null; then warn "ffmpeg missing: sudo apt-get install -y ffmpeg (or rely on Remotion's bundled ffmpeg)"
  else warn "ffmpeg not on PATH: fine, scripts use Remotion's bundled ffmpeg (node_modules/@remotion/cli)"; fi
  # Chrome (Remotion renders best with real Chrome + ANGLE)
  if [ -d "/Applications/Google Chrome.app" ] || command -v google-chrome >/dev/null || command -v chromium >/dev/null; then ok "Chrome found"
  else warn "Chrome not found: Remotion downloads its own headless browser (works, ANGLE GL may be slower)"; fi
fi

hd "2. Skill links"
chmod +x "$SKILL"/scripts/*.sh "$SKILL"/install.sh 2>/dev/null || true
for d in "${TARGETS[@]}"; do
  mkdir -p "$d"; t="$d/$NAME"
  if [ -e "$t" ] && [ ! -L "$t" ] && [ ! -f "$t/.installed-by-clip-studio" ]; then warn "$t exists and is not ours: skipped"; continue; fi
  [ -L "$t" ] && rm "$t"
  if [ $MODE = link ]; then ln -s "$SKILL" "$t"
  else rm -rf "$t.tmp"; cp -R "$SKILL" "$t.tmp"; touch "$t.tmp/.installed-by-clip-studio"; rm -rf "$t"; mv "$t.tmp" "$t"; fi
  ok "$t"
done

if [ -n "$PROJECT" ]; then
  hd "3. Remotion project: $PROJECT"
  mkdir -p "$PROJECT"; P="$(cd "$PROJECT" && pwd)"
  if [ ! -f "$P/package.json" ]; then
    if [ $NEW = 1 ]; then
      cp -n "$SKILL/templates/remotion/package.json" "$P/package.json"
      cp -n "$SKILL/templates/remotion/tsconfig.json" "$P/tsconfig.json"
      mkdir -p "$P/src" "$P/public"
      [ -f "$P/src/index.tsx" ] || cp "$SKILL/templates/remotion/index.tsx" "$P/src/index.tsx"
      [ -f "$P/src/Starter.tsx" ] || cp "$SKILL/templates/remotion/Starter.tsx" "$P/src/Starter.tsx"
      ok "new project files"
    else warn "no package.json in $P: add --new to create a Remotion project"; fi
  fi
  if [ -f "$P/package.json" ]; then
    if [ ! -d "$P/node_modules/@remotion/cli" ]; then (cd "$P" && npm install --no-fund --no-audit) && ok "npm install"; else ok "node_modules present"; fi
    mkdir -p "$P/scripts/cs/lib"
    cp "$SKILL/scripts/remotion/stills.mjs" "$P/scripts/cs/"; cp "$SKILL/scripts/remotion/lib/"*.mjs "$P/scripts/cs/lib/"
    ok "helpers -> $P/scripts/cs/ (stills.mjs, lib/bundle.mjs, lib/chrome.mjs)"
  fi
fi

hd "Done"
echo "  Claude Code / Codex / Gemini CLI / Cursor: start a new session, then say: \"pakai skill clip-studio, bikin episode ...\""
echo "  ChatGPT / Gemini web / other chat models: paste $SKILL/PROMPT.md as the first message (or Custom Instructions / a Project)."
echo "  Check anytime: bash $SKILL/scripts/doctor.sh"
