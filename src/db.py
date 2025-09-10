import sqlite3

DB_PATH = "src/pol_indexer.sqlite"  

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

# Show the latest cumulative netflow
cur.execute("SELECT datetime(created_at, 'unixepoch') AS ts, cumulative_value FROM netflow ORDER BY created_at DESC LIMIT 1")
row = cur.fetchone()
if row:
    print(f"Latest cumulative netflow: {row[1]} POL at {row[0]}")
else:
    print("No netflow data yet.")

conn.close()

def get_connection():
    """Return a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    return conn









# do not refer

# import sqlite3
# from pathlib import Path

# DB_PATH = Path(__file__).resolve().parent.parent / "data" / "netflow.db"

# def get_connection():
#     conn = sqlite3.connect(DB_PATH)
#     conn.row_factory = sqlite3.Row  # lets us fetch rows like dictionary
#     return conn

# def init_db():
#     conn = get_connection()
#     cur = conn.cursor()

#     # table for raw transactions we care about
#     cur.execute("""
#     CREATE TABLE IF NOT EXISTS transactions (
#         tx_hash TEXT PRIMARY KEY,
#         block_number INTEGER,
#         from_address TEXT,
#         to_address TEXT,
#         value REAL,
#         timestamp INTEGER
#     );
#     """)

#     # table to track cumulative netflow / running netflow values
#     cur.execute("""
#     CREATE TABLE IF NOT EXISTS netflow (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         timestamp INTEGER,
#         cumulative_value REAL
#     );
#     """)

#     conn.commit()
#     conn.close()
#     print(f"Database initialized at {DB_PATH}")
