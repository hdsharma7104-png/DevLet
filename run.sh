#!/data/data/com.termux/files/usr/bin/bash
set -e

REPO="hdsharma7104-png/DevLet"
ASSET="DevLetTool"
TMP_DIR="$PREFIX/tmp"
TMP_BIN="$TMP_DIR/devlettool_$(date +%s)"

# 1. Setup storage
if [ ! -d "/sdcard/Download/@DEVLET_TOOL" ]; then
    mkdir -p "/sdcard/Download/@DEVLET_TOOL" 2>/dev/null || true
fi

# 2. Download the binary
echo "⬇️ Downloading DevLet Tool..."
curl -fsSL "https://raw.githubusercontent.com/${REPO}/main/${ASSET}" -o "$TMP_BIN"

# 3. Make it executable and run
chmod +x "$TMP_BIN"
echo "🚀 Launching..."

# 4. Run it
"$TMP_BIN" "$@"

# 5. Clean up
rm -f "$TMP_BIN"
