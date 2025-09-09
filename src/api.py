from fastapi import FastAPI
import sqlite3, os

DB_PATH = os.getenv("DB_PATH", "src/pol_indexer.sqlite")
app = FastAPI()

def _conn():
    c = sqlite3.connect(DB_PATH, timeout=10)
    c.row_factory = sqlite3.Row
    return c

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/netflow")
def netflow():
    with _conn() as c:
        row = c.execute("SELECT value FROM meta WHERE key='cumulative_netflow_dec_binance'").fetchone()
        val = row["value"] if row else "0"
    return {"exchange": "binance", "token": "POL(native)", "cumulative_netflow": val}
