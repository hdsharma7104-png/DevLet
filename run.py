#!/data/data/com.termux/files/usr/bin/python3
import os
import sys
import subprocess
import urllib.request
import tempfile

def main():
    REPO = "hdsharma7104-png/DevLet"
    ASSET = "DevLetTool"
    URL = f"https://raw.githubusercontent.com/{REPO}/main/{ASSET}"
    
    print("⬇️ Downloading DevLet Tool...")
    
    # Create a temp file
    fd, tmp_bin = tempfile.mkstemp(prefix="devlettool_", dir=os.environ.get("PREFIX", "/tmp") + "/tmp")
    os.close(fd)
    
    try:
        # Download the binary
        urllib.request.urlretrieve(URL, tmp_bin)
        
        # Make it executable
        os.chmod(tmp_bin, 0o755)
        
        print("🚀 Launching...")
        
        # Run the tool
        result = subprocess.run([tmp_bin] + sys.argv[1:])
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        # Clean up the file after it closes
        if os.path.exists(tmp_bin):
            os.remove(tmp_bin)

if __name__ == "__main__":
    main()
