# app.py — Hugging Face Space entrypoint (FastAPI + background indexer)
import os
import threading
import time

# Use your existing API app
from src.api import app as fastapi_app

# Import a callable that runs your indexer loop indefinitely.
# If your indexer exposes a 'start_realtime_loop()' or 'main()' that blocks, we wrap it in a thread.
from src.indexer import realtime_loop  # or your loop function name

# ---- ENV defaults for the Space (override in Space Secrets if you like) ----
os.environ.setdefault("POLYGON_RPC", "https://polygon-rpc.com/")
os.environ.setdefault("DB_PATH", "src/pol_indexer.sqlite")
os.environ.setdefault("CONFIRMATIONS", "12")

# Optional behavior flags your indexer may support
# e.g., BINANCE_ONLY, PRINT_MATCHES, POLL secs, etc. Set them if your code reads these.
# os.environ.setdefault("BINANCE_ONLY", "true")
# os.environ.setdefault("PRINT_MATCHES", "true")
# os.environ.setdefault("POLL", "5")

def _run_indexer_forever():
    """
    Run the indexer loop forever with simple backoff on RPC rate limits.
    Adjust the call below to match your indexer function signature.
    """
    while True:
        try:
            # If your function already runs forever, just call it:
            # start_realtime_loop(poll_interval=5.0)
            realtime_loop()  # <- call your loop runner; change args if needed
        except Exception as e:
            # Basic resilience: if something blows up, wait & restart
            print("[Indexer] crashed:", e)
            time.sleep(10)

# FastAPI app object that Spaces will serve
app = fastapi_app

# Start indexer on startup (background thread)
@app.on_event("startup")
def _startup():
    t = threading.Thread(target=_run_indexer_forever, daemon=True)
    t.start()
    print("[Startup] Indexer thread launched")
