import subprocess
import shutil
import sys

def check_dependencies():
    """Checks for required software and installs via winget if missing."""
    dependencies = {
        "nmap": "Nmap.Nmap",
        "tshark": "WiresharkFoundation.Wireshark"
    }

    print("[*] Checking system dependencies...")

    for cmd, winget_id in dependencies.items():
        # Check if command exists in PATH
        if shutil.which(cmd) is None:
            print(f"[!] {cmd} not found. Attempting to install via winget...")
            try:
                subprocess.check_call(["winget", "install", "--id", winget_id, "--silent", "--accept-source-agreements"])
                print(f"[+] {cmd} installed successfully.")
            except Exception as e:
                print(f"[!] Could not install {cmd}. Please install it manually. Error: {e}")
        else:
            print(f"[+] {cmd} is already installed.")

if __name__ == "__main__":
    check_dependencies()