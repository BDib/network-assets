import sqlite3
DB_NAME = 'network_assets.db'

def init_db():
    conn = sqlite3.connect(DB_NAME)
    # Enable WAL mode for better concurrency
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute('''CREATE TABLE IF NOT EXISTS devices 
                    (ip TEXT PRIMARY KEY, mac TEXT, vendor TEXT, os TEXT, method TEXT, last_seen TEXT, banner TEXT)''')
    conn.commit()
    conn.close()

def update_device(data):
    # This function is now the only one responsible for opening/closing
    conn = sqlite3.connect(DB_NAME)
    conn.execute("INSERT OR REPLACE INTO devices VALUES (?, ?, ?, ?, ?, ?, ?)", data)
    conn.commit()
    conn.close()