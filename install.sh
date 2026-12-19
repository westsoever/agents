#!/usr/bin/env bash
# Idempotent: link this repo's output-styles, rules and skills into Claude Code's config folder.
# Skills: every folder in skills/ that ~/.claude/skills lacks gets a link. Existing entries are left alone.
set -euo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
status=0

mkdir -p "$HOME/.claude/skills"

# Link a repo folder into ~/.claude (output-styles, rules), so a git pull updates them.
link_dir() {
  local src="$repo/$1" dest="$HOME/.claude/$1"
  if [ -L "$dest" ]; then
    if [ "$(readlink "$dest")" = "$src" ]; then
      echo "ok: $dest -> $src"
    else
      echo "warn: $dest is a symlink to $(readlink "$dest"), not $src. Remove it yourself, then re-run." >&2
      status=1
    fi
  elif [ -e "$dest" ]; then
    echo "warn: $dest is a real file or folder. Move its contents into $src, remove it, then re-run." >&2
    status=1
  else
    ln -s "$src" "$dest"
    echo "linked: $dest -> $src"
  fi
}
link_dir output-styles
link_dir rules  # user-level rules load in every project and session

linked=0
for s in "$repo"/skills/*/; do
  name="$(basename "$s")"
  link="$HOME/.claude/skills/$name"
  if [ -e "$link" ] || [ -L "$link" ]; then
    continue
  fi
  ln -s "$repo/skills/$name" "$link"
  echo "linked skill: $name"
  linked=$((linked + 1))
done
echo "skills: $linked newly linked"

# Claude Code plugins live outside this repo; install the ones every machine needs.
# Format: <plugin>@<marketplace> <marketplace GitHub repo>
plugins=(
  "pstack@cursor-plugins cursor/plugins"
)
if command -v claude >/dev/null 2>&1; then
  installed="$(claude plugin list 2>/dev/null || true)"
  for entry in "${plugins[@]}"; do
    read -r plugin market_repo <<<"$entry"
    if grep -q "$plugin" <<<"$installed"; then
      echo "ok: plugin $plugin"
      continue
    fi
    claude plugin marketplace add "$market_repo" >/dev/null 2>&1 || true
    if claude plugin install "$plugin" --scope user; then
      echo "installed plugin: $plugin (restart Claude Code to load it)"
    else
      echo "warn: could not install plugin $plugin" >&2
      status=1
    fi
  done
else
  echo "warn: claude CLI not found, skipped plugins" >&2
fi

# MCP servers kept in this repo (user scope, so every project sees them).
# linkedin: needs a one-time interactive login, see mcp/linkedin-mcp/README.md.
if command -v claude >/dev/null 2>&1; then
  if claude mcp get linkedin >/dev/null 2>&1; then
    echo "ok: mcp linkedin"
  elif claude mcp add --scope user linkedin \
    -e UV_HTTP_TIMEOUT=300 -e TOOL_TIMEOUT=180 -e LOG_LEVEL=WARNING -e FASTMCP_LOG_LEVEL=ERROR \
    -e FASTMCP_SHOW_SERVER_BANNER=false -e FASTMCP_DEPRECATION_WARNINGS=false \
    -e PYTHONWARNINGS=ignore::DeprecationWarning \
    -- uvx --with mcp-server-linkedin==4.24.0 python "$repo/mcp/linkedin-mcp/server.py"; then
    echo "registered mcp: linkedin (restart Claude Code to load it)"
  else
    echo "warn: could not register mcp linkedin" >&2
    status=1
  fi
fi

# Owner rules: make ~/.claude/CLAUDE.md import this repo's CLAUDE.md, so a git pull updates them.
import_line="@~/.agents/CLAUDE.md"
global_md="$HOME/.claude/CLAUDE.md"
if grep -qxF "$import_line" "$global_md" 2>/dev/null; then
  echo "ok: $global_md imports $import_line"
else
  printf '\n# Owner rules\n%s\n' "$import_line" >> "$global_md"
  echo "added: $import_line to $global_md"
fi

exit $status
