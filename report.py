import sqlite3
import csv
import xml.etree.ElementTree as ET

DB_NAME = 'network_assets.db'

def export_csv(filename="network_report.csv"):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.execute("SELECT * FROM devices")
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["IP", "MAC", "Vendor", "OS", "Method", "Last Seen", "Banner"])
        writer.writerows(cursor.fetchall())
    print(f"[+] Exported to {filename}")
    conn.close()

def generate_html_report(filename="report.html"):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.execute("SELECT * FROM devices")
    rows = cursor.fetchall()
    
    # Adding modern CSS styling
    html = """
    <html>
    <head>
        <style>
            body { font-family: sans-serif; margin: 40px; background-color: #f4f4f9; }
            h2 { color: #333; }
            table { border-collapse: collapse; width: 100%; background: white; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
            th { background-color: #4CAF50; color: white; padding: 12px; text-align: left; }
            td { padding: 10px; border-bottom: 1px solid #ddd; }
            tr:hover { background-color: #f1f1f1; }
        </style>
    </head>
    <body>
        <h2>Network Assets Report</h2>
        <table>
            <tr><th>IP</th><th>MAC</th><th>Vendor</th><th>OS</th><th>Method</th><th>Last Seen</th><th>Banner</th></tr>
    """
    
    for row in rows:
        html += "<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>"
    
    html += "</table></body></html>"
    
    with open(filename, "w") as f:
        f.write(html)
    print(f"[+] Report generated: {filename}")
    conn.close()

def xml_to_html(xml_file="scan.xml", output_file="scan_report.html"):
    try:
        tree = ET.parse(xml_file)
        root = tree.getroot()
        
        # Adding modern CSS styling
        html = """
        <html>
        <head>
            <style>
                body { font-family: sans-serif; margin: 40px; background-color: #f4f4f9; }
                h2 { color: #333; }
                table { border-collapse: collapse; width: 100%; background: white; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
                th { background-color: #2196F3; color: white; padding: 12px; text-align: left; }
                td { padding: 10px; border-bottom: 1px solid #ddd; }
                tr:hover { background-color: #f1f1f1; }
            </style>
        </head>
        <body>
            <h2>Nmap Scan Results</h2>
            <table>
                <tr><th>IP</th><th>MAC</th><th>OS</th><th>Ports/Services</th></tr>
        """
        
        for host in root.findall('host'):
            ip = host.find('address').attrib['addr']
            mac_node = host.find('address[@addrtype="mac"]')
            mac = mac_node.attrib['addr'] if mac_node is not None else "N/A"
            
            os_match = host.find('.//osmatch')
            os_name = os_match.attrib['name'] if os_match is not None else "Unknown"
            
            ports = []
            for port in host.findall('.//port'):
                port_id = port.attrib['portid']
                service = port.find('service').attrib['name'] if port.find('service') is not None else "unknown"
                ports.append(f"{port_id}/{service}")
            
            html += f"<tr><td>{ip}</td><td>{mac}</td><td>{os_name}</td><td>{', '.join(ports)}</td></tr>"
            
        html += "</table></body></html>"
        
        with open(output_file, "w") as f:
            f.write(html)
        print(f"[+] HTML scan report generated: {output_file}")
        
    except Exception as e:
        print(f"[!] Failed to parse XML: {e}")
