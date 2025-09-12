---
title: Polygon POL → Binance Netflow Indexer
emoji: 🎱
colorFrom: gray
colorTo: blue
sdk: docker
sdk_version: "1.0"
app_file: app.py
pinned: false
---
Polygon POL → Binance Netflow Indexer
Real-time blockchain data indexing system for the Polygon network, tracking native POL transfers to/from Binance addresses and calculating the cumulative net-flow.

🚀 Features
Real-time indexing of Polygon blocks via RPC (no backfill).
Native POL transfers only (not ERC-20 wrappers).
Tracks inflows vs outflows to a known set of Binance addresses.
Maintains a cumulative netflow metric:
Netflow = Σ(POL into Binance) − Σ(POL out of Binance)

SQLite schema optimized for raw logs, normalized transfers, and netflow snapshots.
CLI + API to query current netflow and history.
Streamlit dashboard for live charts & tables.
Future-proof: easy to extend to multiple exchanges or Postgres.
Current cumulative netflow metric
Static snapshot & live matplotlib chart
Recent Binance transfers (with Polygonscan links)
Auto-refresh or manual refresh button
🗂 Schema
meta: key/value store (last_processed_block, cumulative_netflow_dec_binance, …)
raw_logs: reserved for raw logs (for ERC-20 expansion)
transfers: normalized transfer rows (for native POL we set token_address="NATIVE")
netflow: append-only snapshots of cumulative netflow
⚙️ Tech Stack
Blockchain: Polygon (via public RPC)
Token: POL (native)
Database: SQLite (1 writer + many readers)
Language: Python 3.11
Libraries: web3.py, FastAPI, Streamlit, matplotlib, pandas
🛠 Setup
1. Clone & install
git clone https://github.com/titikshaha/polygon-netflow-model.git
cd polygon-netflow
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
2. Usage
python src/indexer.py start --print-matches

3. Flags:
--print-matches: show Binance transfers in console

--all-transfers: save all POL transfers (not only Binance)

--confirmations N: chain reorg safety depth

--poll SECS: polling interval

4. Query netflow (CLI)
python src/indexer.py netflow

5. Run API
uvicorn src.api:app --host 0.0.0.0 --port 8080

6.Endpoints:
GET /health

GET /netflow/current

GET /netflow/history?limit=500

GET /transfers?binance_only=true&direction=in&limit=100

7. Run Streamlit dashboard
cd frontend

streamlit run app.py

Scalability Plan
Add exchange_addresses(exchange_name,address) table
Cache per-exchange address sets in memory
Compute per-exchange deltas each block
Update per-exchange meta keys and exchange_netflow table For higher load:
Switch to Postgres (NUMERIC for amounts)
Use WebSocket RPC (wss://) instead of polling
Batch DB inserts
Screenshot 2025-09-09 155105 Screenshot 2025-09-09 155129 Screenshot 2025-09-09 160838 Screenshot 2025-09-09 160932
