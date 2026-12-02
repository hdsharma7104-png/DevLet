#!/data/data/com.termux/files/usr/bin/python3
import os
import sys
import urllib.request
import tempfile

REPO = "hdsharma7104-png/DevLet"
ASSET = "DevLetTool"
URL = f"https://raw.githubusercontent.com/{REPO}/main/{ASSET}"

# 1. Download
print("⬇️ Downloading DevLet Tool...")
fd, tmp_bin = tempfile.mkstemp(prefix="devlettool_", dir="/data/data/com.termux/files/usr/tmp")
os.close(fd)

urllib.request.urlretrieve(URL, tmp_bin)
os.chmod(tmp_bin, 0o755)

# 2. Setup Storage Folder
if not os.path.exists("/sdcard/Download/@DEVLET_TOOL"):
    try:
        os.makedirs("/sdcard/Download/@DEVLET_TOOL")
    except:
        pass

# 3. Execute (Replaces Python process entirely)
print("🚀 Launching...")
os.execv(tmp_bin, [tmp_bin] + sys.argv[1:])