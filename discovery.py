import socket, subprocess

# This is a basic dictionary. For full coverage, you'd load the 
# IEEE OUI list into this dictionary at startup.

OUI_CACHE = {}

def load_oui_db(filepath="oui.txt"):
    """Parses the OUI text file into a dictionary."""
    try:
        with open(filepath, 'r', encoding='latin-1') as f:
            for line in f:
                if "(hex)" in line:
                    parts = line.split('(hex)')
                    oui = parts[0].strip().replace("-", ":")
                    vendor = parts[1].strip()
                    OUI_CACHE[oui] = vendor
    except FileNotFoundError:
        print("[!] oui.txt not found. Vendor lookups will be unavailable.")

def lookup_vendor(mac):
    if not mac or mac == "Unknown":
        return "Unknown"
    # Extract the first 8 characters (OUI)
    oui = mac[:8].upper().replace("-", ":")
    return OUI_CACHE.get(oui, "Unknown")

def resolve_hostname(ip):
    try:
        return socket.gethostbyaddr(ip)[0]
    except socket.herror:
        return ip

def discover_mdns():
    print("[*] Running mDNS discovery...")
    # Powershell command to resolve local services
    cmd = 'powershell -Command "Get-NetNeighbor | Where-Object {$_.State -eq \'Reachable\'} | Select-Object IPAddress, LinkLayerAddress"'
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(result.stdout)