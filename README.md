# Network Asset Tracker

A modular, high-performance network auditing tool designed for Windows 11. It provides active discovery, passive traffic monitoring, and automated asset inventory management with a local database.

## Features
* **Active Discovery**: Uses Nmap for deep service fingerprinting, banner grabbing, and OS detection.
* **Passive Discovery**: Monitors network traffic for real-time asset identification.
* **OUI Resolution**: Automated local vendor lookups via the IEEE OUI database (with self-updating capabilities).
* **SQLite Persistence**: Maintains a historical record of all detected network devices.
* **Professional Reporting**: Generates styled HTML reports and CSV exports.

## Installation
1. Ensure `Nmap` and `Wireshark` (for Tshark) are installed.
2. Clone the repository:
   ```bash
   git clone <your-repository-url>
   cd network-assets

```

## Usage

Run the tool using the CLI arguments. If no arguments are provided, the help menu is displayed.

| Command | Description |
| --- | --- |
| `python main.py -h` | Show the help menu. |
| `python main.py --update` | Update the local OUI manufacturer database (via IEEE). |
| `python main.py --scan 192.168.1.0/24` | Scan a subnet for live assets. |
| `python main.py --html-scan` | Convert last `scan.xml` result to styled HTML. |
| `python main.py --csv` | Export historical data to CSV. |
| `python main.py --report` | Generate a styled HTML inventory report. |

## Technical Architecture

* `main.py`: Entry point and CLI handler.
* `scanner.py`: Orchestrates Nmap scans and parses XML results.
* `database.py`: Manages SQLite storage with high-concurrency WAL mode.
* `discovery.py`: Handles OUI lookups and local service identification.
* `report.py`: Handles data formatting for CSV and HTML reports.
* `updater.py`: Automates the maintenance of the `oui.txt` database.

## License

MIT License - Copyright (c) 2026 B Dib
