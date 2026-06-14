import urllib.request
import os

OUI_URL = "https://standards-oui.ieee.org/oui/oui.txt"
FILE_NAME = "oui.txt"

def update_oui_file():
    """Downloads the latest OUI database with a spoofed User-Agent."""
    print(f"[*] Downloading {FILE_NAME} from IEEE...")
    
    # Create a request object to include a Browser-like User-Agent
    opener = urllib.request.build_opener()
    opener.addheaders = [('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36')]
    urllib.request.install_opener(opener)
    
    try:
        urllib.request.urlretrieve(OUI_URL, FILE_NAME)
        print("[+] Update successful.")
    except Exception as e:
        print(f"[!] Update failed: {e}")