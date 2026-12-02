#!/data/data/com.termux/files/usr/bin/bash
set -e

REPO="hdsharma7104-png/DevLet"
TMP_BIN=$(mktemp "$PREFIX/tmp/devlettool.XXXXXX")
trap 'rm -f "$TMP_BIN"' EXIT

# Filename on GitHub
ASSET="DevLetTool"
RAW_URL="https://raw.githubusercontent.com/${REPO}/main/${ASSET}"

echo "⬇️ Downloading $ASSET..."
curl -fsSL "$RAW_URL" -o "$TMP_BIN"

echo "🔧 Making it executable..."
chmod +x "$TMP_BIN"

echo "🚀 Running..."
"$TMP_BIN" "$@"
