import sys, platform, argparse, sqlite3, csv
from scanner import run_active_scan
from database import init_db, DB_NAME
from report import export_csv, generate_html_report, xml_to_html
from updater import update_oui_file
from discovery import discover_mdns
from requirements import check_dependencies

def export_csv():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.execute("SELECT * FROM devices")
    with open("network_report.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["IP", "MAC", "Vendor", "OS", "Method", "Last Seen", "Banner"])
        writer.writerows(cursor.fetchall())
    print("[+] Exported to network_report.csv")

def generate_report():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.execute("SELECT * FROM devices")
    rows = cursor.fetchall()
    
    html = """<html><body><h2>Network Assets Report</h2>
    <table border="1"><tr><th>IP</th><th>MAC</th><th>Vendor</th><th>OS</th><th>Method</th><th>Last Seen</th><th>Banner</th></tr>"""
    
    for row in rows:
        html += "<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>"
    
    html += "</table></body></html>"
    
    with open("report.html", "w") as f:
        f.write(html)
    print("[+] Report generated: report.html")


def main():
    version = platform.version().split('.')
    if platform.system() != "Windows" or int(version[2]) < 22000:
        print("[!] This tool is designed for Windows 11.")
        print("[!] Detected OS: " + platform.system() + " " + platform.release())
        sys.exit(1)
    check_dependencies()
    update_oui_file()
    init_db()
    parser = argparse.ArgumentParser(
        description="Network Asset Tracker - A modular network discovery tool.",
        epilog="Example: python main.py --scan 192.168.1.0/24 --report"
    )
    parser.add_argument("--update", action="store_true", help="Download/Update the local OUI manufacturer database")
    parser.add_argument("--scan", help="Specify the subnet to scan (e.g., 192.168.1.0/24)")
    parser.add_argument("--html-scan", action="store_true", help="Convert scan.xml to HTML report")
    parser.add_argument("--mdns", action="store_true", help="Perform mDNS discovery to identify local services and IoT devices")
    parser.add_argument("--csv", action="store_true", help="Export currently stored assets to network_report.csv")
    parser.add_argument("--report", action="store_true", help="Generate an HTML inventory report (report.html)")
    
    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(1)
        
    args = parser.parse_args()
    
    if args.scan: run_active_scan(args.scan)
    if args.html_scan: xml_to_html()
    if args.mdns: discover_mdns()
    if args.csv: export_csv()
    if args.report: generate_report()
    if args.update: update_oui_file()

if __name__ == "__main__":
    main()