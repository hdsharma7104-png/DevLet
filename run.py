#!/data/data/com.termux/files/usr/bin/python3
import os
import sys
import urllib.request
import time
import subprocess

# --- UI COLORS ---
C_CYAN = '\033[96m'
C_GREEN = '\033[92m'
C_YELLOW = '\033[93m'
C_RED = '\033[91m'
C_BOLD = '\033[1m'
C_END = '\033[0m'
C_CLEAR = '\033[H\033[J'

def clear():
    os.system('clear')

def print_banner():
    clear()
    print(f"{C_CYAN}{C_BOLD}")
    print("  ╔══════════════════════════════════════════════╗")
    print("  ║       🚀  DEVLET TOOL LAUNCHER  🚀           ║")
    print("  ║          by hdsharma7104-png                 ║")
    print("  ╚══════════════════════════════════════════════╝")
    print(f"{C_END}")

def download_with_progress(url, dest):
    print(f"{C_YELLOW}⬇️  Fetching latest version from GitHub...{C_END}")
    
    # Progress bar hook
    last_percent = [-1]
    def progress_hook(block_num, block_size, total_size):
        if total_size > 0:
            percent = int(block_num * block_size * 100 / total_size)
            if percent > 100: percent = 100
            if percent != last_percent[0] and percent % 5 == 0:
                last_percent[0] = percent
                bar = '█' * (percent // 2) + '-' * (50 - percent // 2)
                sys.stdout.write(f'\r  {C_GREEN}[{bar}] {percent}%{C_END}')
                sys.stdout.flush()

    urllib.request.urlretrieve(url, dest, reporthook=progress_hook)
    print("\n")

def main():
    REPO = "hdsharma7104-png/DevLet"
    ASSET = "DevLetTool"
    URL = f"https://raw.githubusercontent.com/{REPO}/main/{ASSET}"

    HIDDEN_DIR = os.path.expanduser("~/.devlet_bin")
    BIN_PATH = os.path.join(HIDDEN_DIR, ASSET)

    print_banner()

    # 1. Create hidden folder
    if not os.path.exists(HIDDEN_DIR):
        os.makedirs(HIDDEN_DIR)

    # 2. Download ONLY if it doesn't exist
    if not os.path.exists(BIN_PATH):
        try:
            download_with_progress(URL, BIN_PATH)
            os.chmod(BIN_PATH, 0o755)
            print(f"{C_GREEN}✅ Download Complete!{C_END}")
        except Exception as e:
            print(f"{C_RED}❌ Download Failed: {e}{C_END}")
            sys.exit(1)
    else:
        print(f"{C_CYAN}ℹ️  Using cached version (No download needed).{C_END}")
        print(f"{C_CYAN}   (To update, run: rm -rf ~/.devlet_bin){C_END}")

    # 3. Setup Workspace Storage
    workspace = "/sdcard/Download/@DEVLET_TOOL"
    if not os.path.exists(workspace):
        try:
            os.makedirs(workspace)
            print(f"{C_GREEN}📁 Created Workspace: {workspace}{C_END}")
        except Exception as e:
            print(f"{C_YELLOW}⚠️  Could not create workspace. Is storage permission granted?{C_END}")

    # 4. Launch
    print(f"\n{C_CYAN}🚀 {C_BOLD}Starting DevLet Tool...{C_END}")
    time.sleep(1.2)
    clear()
    
    # Give terminal fully to the tool
    os.execv(BIN_PATH, [BIN_PATH] + sys.argv[1:])

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{C_RED}❌ Cancelled by user.{C_END}")
        sys.exit(0)
