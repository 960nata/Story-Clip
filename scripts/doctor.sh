#!/usr/bin/env bash
# clip-studio: check what is installed. usage: bash doctor.sh [remotion project dir]
SKILL="$(cd "$(dirname "$0")/.." && pwd)"; P="${1:-}"
[ -z "$P" ] && for c in . ./remotion-shorts ..; do [ -d "$c/node_modules/@remotion/cli" ] && { P="$c"; break; }; done
G=0; B=0
ok(){ printf "  \033[32m✓\033[0m %s\n" "$*"; G=$((G+1)); }; bad(){ printf "  \033[31m✗\033[0m %s\n" "$*"; B=$((B+1)); }
echo "clip-studio doctor  (skill: $SKILL)"
command -v node >/dev/null && [ "$(node -p 'process.versions.node.split(".")[0]')" -ge 18 ] && ok "node $(node -v)" || bad "node 18+ (run install.sh)"
command -v python3 >/dev/null && ok "python3" || bad "python3"
python3 -c "import PIL, numpy" 2>/dev/null && ok "pillow + numpy" || bad "pillow/numpy (python3 -m pip install --user pillow numpy)"
if command -v ffmpeg >/dev/null; then ok "ffmpeg (system)"
elif [ -n "$P" ]; then ok "ffmpeg (Remotion bundled, $P)"; else bad "ffmpeg: install it or pass a Remotion project dir"; fi
if [ -n "$P" ]; then ok "Remotion project: $(cd "$P" && pwd)"
  [ -f "$P/scripts/cs/stills.mjs" ] && ok "helpers in $P/scripts/cs" || bad "helpers missing (bash $SKILL/install.sh --project $P)"
else bad "no Remotion project found (bash $SKILL/install.sh --project <dir> [--new])"; fi
for d in "$HOME/.agents/skills" "$HOME/.claude/skills" "$HOME/.codex/skills" "$HOME/.gemini/skills" "$HOME/.cursor/skills"; do
  [ -e "$d/clip-studio/SKILL.md" ] && ok "skill visible: $d"; done
[ -n "${ELEVENLABS_API_KEY:-}" ] && ok "ELEVENLABS_API_KEY set" || echo "  · ELEVENLABS_API_KEY not set (only needed for API voice; web/MCP use works without)"
echo "result: $G ok, $B missing"; [ $B = 0 ]
