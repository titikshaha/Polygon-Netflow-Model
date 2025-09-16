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
# Polygon POL → Binance Netflow Indexer

Real-time blockchain data indexing system for the Polygon network, tracking **native POL transfers** to/from Binance addresses and calculating the cumulative net-flow.

Access here: https://polygon-netflow-model-titiksha.streamlit.app/

---

## 🚀 Features

- Real-time indexing of Polygon blocks via RPC (**no backfill**).  
- Tracks **native POL transfers only** (not ERC-20 wrappers).  
- Monitors inflows vs outflows to a known set of **Binance addresses**.  
- Maintains a **cumulative netflow metric**:  Netflow = Σ(POL into Binance) − Σ(POL out of Binance)
- Optimized **SQLite schema** for raw logs, normalized transfers, and netflow snapshots.  
- CLI + API to query current netflow and history.  
- Streamlit dashboard for **live charts & tables**.  
- Future-proof: easy to extend to **multiple exchanges** or **Postgres**.  

**Dashboard features**:  
- Current cumulative netflow metric  
- Static snapshot & live matplotlib chart  
- Recent Binance transfers (with Polygonscan links)  
- Auto-refresh or manual refresh button  

---

## 🗂 Database Schema

- **meta**: key/value store (`last_processed_block`, `cumulative_netflow_dec_binance`, …)  
- **raw_logs**: reserved for raw logs (for ERC-20 expansion)  
- **transfers**: normalized transfer rows (for native POL, `token_address="NATIVE"`)  
- **netflow**: append-only snapshots of cumulative netflow  

---

## ⚙️ Tech Stack

- **Blockchain**: Polygon (via public RPC)  
- **Token**: POL (native)  
- **Database**: SQLite (1 writer + many readers)  
- **Language**: Python 3.11  
- **Libraries**: `web3.py`, `FastAPI`, `Streamlit`, `matplotlib`, `pandas`  

---

## 🛠 Setup

### 1. Clone & Install

```bash
git clone https://github.com/titikshaha/polygon-netflow-model.git
cd polygon-netflow
python -m venv .venv
# Activate virtual environment:
# Linux/macOS
source .venv/bin/activate
# Windows
.venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Usuage
python src/indexer.py start --print-matches

### 3. Flags

-print-matches: show Binance transfers in console

-all-transfers: save all POL transfers (not only Binance)

-confirmations N: chain reorg safety depth

-poll SECS: polling interval

### 5. Run API
uvicorn src.api:app --host 0.0.0.0 --port 8080

### 6. Endpoints

GET /health,

GET /netflow/current,

GET /netflow/history?limit=500,

GET /transfers?binance_only=true&direction=in&limit=100,


<img width="972" height="241" alt="Screenshot 2025-09-09 155105" src="https://github.com/user-attachments/assets/3de91b14-ec07-4b54-87f5-50e1f1296872" />


<img width="1403" height="607" alt="Screenshot 2025-09-09 155129" src="https://github.com/user-attachments/assets/cd54e9bb-bb05-4203-ad2f-72ee36941dcd" />


<img width="1099" height="698" alt="Screenshot 2025-09-09 160838" src="https://github.com/user-attachments/assets/1b1e2c9e-60d1-48a1-9699-c5697c2ce305" />


<img width="940" height="613" alt="Screenshot 2025-09-09 160932" src="https://github.com/user-attachments/assets/0d046caa-d2b9-4b89-8994-352a78ba4c4a" />
