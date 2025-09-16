
import sqlite3, time, os
from datetime import datetime

DB_PATH = os.environ.get("DB_PATH", "time.db")

def ensure_table(conn):
    conn.execute("CREATE TABLE IF NOT EXISTS ticks (id INTEGER PRIMARY KEY AUTOINCREMENT, ts TEXT NOT NULL)")
    conn.commit()

def tick(conn):
    ts = datetime.utcnow().isoformat(timespec="seconds") + "Z"
    conn.execute("INSERT INTO ticks(ts) VALUES (?)", (ts,))
    conn.commit()
    print(f"[time-db] saved ts={ts}")

if __name__ == "__main__":
    conn = sqlite3.connect(DB_PATH)
    ensure_table(conn)
    interval = int(os.environ.get("INTERVAL_SECONDS", "5"))
    print(f"[time-db] starting loop (interval={interval}s, db={DB_PATH})")
    try:
        while True:
            tick(conn)
            time.sleep(interval)
    except KeyboardInterrupt:
        print("[time-db] stopped")
