import subprocess
import xml.etree.ElementTree as ET
from datetime import datetime
from discovery import lookup_vendor, load_oui_db
from database import update_device, init_db

load_oui_db()

def run_active_scan(subnet):
    print(f"[*] Running Active Scan on {subnet}...")
    init_db() 
    cmd = f"nmap -O -sV --script=banner,http-title -oX scan.xml {subnet}"
    subprocess.run(cmd, shell=True)
    
    try:
        tree = ET.parse('scan.xml')
        for host in tree.findall('host'):
            if host.find('status').attrib['state'] == 'up':
                ip = host.find('address').attrib['addr']
                mac_node = host.find('address[@addrtype="mac"]')
                mac = mac_node.attrib['addr'] if mac_node is not None else "Unknown"
                vendor = lookup_vendor(mac)
                
                # Default values for OS/Banner
                os_name = "Unknown"
                banner_txt = "N/A"
                
                os_match = host.find('.//osmatch')
                if os_match is not None:
                    os_name = os_match.attrib['name']
                
                banner = host.find('.//script[@id="banner"]')
                if banner is not None:
                    banner_txt = banner.attrib['output']
                
                # Hand off to central database module
                update_device((ip, mac, vendor, os_name, "Active", datetime.now().isoformat(), banner_txt))
                
    except Exception as e:
        print(f"[!] Error during scan parsing: {e}")