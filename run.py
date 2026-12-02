#!/data/data/com.termux/files/usr/bin/python3
import os
import sys
import urllib.request

REPO = "hdsharma7104-png/DevLet"
ASSET = "DevLetTool"
URL = f"https://raw.githubusercontent.com/{REPO}/main/{ASSET}"

# Save it to a hidden folder so it doesn't clutter your home directory
HIDDEN_DIR = os.path.expanduser("~/.devlet_bin")
BIN_PATH = os.path.join(HIDDEN_DIR, ASSET)

# 1. Create hidden folder if it doesn't exist
if not os.path.exists(HIDDEN_DIR):
    os.makedirs(HIDDEN_DIR)

# 2. Download ONLY if it's not already there
if not os.path.exists(BIN_PATH):
    print("⬇️ Downloading DevLet Tool for the first time...")
    urllib.request.urlretrieve(URL, BIN_PATH)
    os.chmod(BIN_PATH, 0o755)
else:
    # If it's already there, just launch it instantly
    pass

# 3. Setup Storage folder
if not os.path.exists("/sdcard/Download/@DEVLET_TOOL"):
    try:
        os.makedirs("/sdcard/Download/@DEVLET_TOOL")
    except:
        pass

# 4. Execute
print("🚀 Launching...")
os.execv(BIN_PATH, [BIN_PATH] + sys.argv[1:])
