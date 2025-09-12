import os
import time
import requests
import pandas as pd
import streamlit as st
from datetime import datetime, timezone

# -----------------------
# Config
# -----------------------
API_BASE_DEFAULT = os.getenv("API_BASE", "https://titikshaha-polygon-netflow-model.hf.space")

api_base = API_BASE_DEFAULT
st.set_page_config(page_title="POL → Binance Netflow", page_icon="🧭", layout="wide")

st.markdown(
    """
    <div style="display:flex; align-items:center; justify-content:space-between; 
                 background-color:white; border-radius:8px; border-color:blue; margin-bottom:15px;">
        <div style="display:flex; align-items:center; gap:10px;">
            <div style="text-align: center; color: gray; font-size: 14px;">
                Built with ❤️ by <b>Titiksha</b>      
                <a href="https://github.com/titikshaha" target="_blank">GitHub</a> ·
                <a href="https://www.linkedin.com/in/titikshaha/" target="_blank">LinkedIn</a>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


st.markdown(
    """
    <div style="display:flex; align-items:center; justify-content:space-between; 
                padding:10px 20px; background-color:white; border-radius:18px; border-color:blue; margin-bottom:15px;">
        <div style="display:flex; align-items:center; gap:10px;">
            <img src="https://upload.wikimedia.org/wikipedia/commons/e/e5/Polygon-blockchain-logo.svg" 
                 alt="Logo" width="40">
            <h2 style="color:Black; margin:0;">POL → Binance Netflow Dashboard</h2>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

with st.sidebar:
    st.header("Settings")
   
    refresh_secs = st.slider("Auto-refresh (seconds)", min_value=0, max_value=30, value=5, help="0 = no auto refresh")
    history_limit = st.number_input("History rows (limit)", min_value=10, max_value=10000, value=500, step=50)
    show_transfers = st.checkbox("Show recent transfers", value=True)
    direction = st.selectbox("Transfers direction filter", ["all", "in", "out"], index=0)
    tf_limit = st.number_input("Transfers limit", min_value=10, max_value=2000, value=200, step=10)

# -----------------------
# Helpers
# -----------------------
def _get(url, **params):
    try:
        r = requests.get(url, params=params, timeout=10)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        st.error(f"Request failed: {e}")
        return None

def get_current():
    return _get(f"{api_base}/netflow/current")

def get_history(limit: int):
    return _get(f"{api_base}/netflow/history", limit=limit) or []

def get_transfers(direction: str, limit: int):
    params = {"binance_only": "true", "limit": limit}
    if direction in ("in", "out"):
        params["direction"] = direction
    return _get(f"{api_base}/transfers", **params) or []

def to_df_history(rows):
    if not rows:
        return pd.DataFrame(columns=["created_at", "created_at_iso", "cumulative_value"])
    df = pd.DataFrame(rows)
    df["created_at_dt"] = pd.to_datetime(df["created_at"], unit="s", utc=True)
    df["cumulative"] = pd.to_numeric(df["cumulative_value"], errors="coerce")
    return df

def to_df_transfers(rows):
    if not rows:
        return pd.DataFrame(columns=["block_number", "tx_hash", "from_address", "to_address", "amount_dec"])
    df = pd.DataFrame(rows)
    df["amount_dec"] = pd.to_numeric(df["amount_dec"], errors="coerce")
    # derive direction
    binance_set = {
        "0xF977814e90dA44bFA03b6295A0616a897441aceC".lower(),
        "0xe7804c37c13166fF0b37F5aE0BB07A3aEbb6e245".lower(),
        "0x505e71695E9bc45943c58adEC1650577BcA68fD9".lower(),
        "0x290275e3db66394C52272398959845170E4DCb88".lower(),
        "0xD5C08681719445A5Fdce2Bda98b341A49050d821".lower(),
        "0x082489A616aB4D46d1947eE3F912e080815b08DA".lower(),
    }
    df["direction"] = df.apply(
        lambda r: "in" if str(r["to_address"]).lower() in binance_set
        else ("out" if str(r["from_address"]).lower() in binance_set else "other"),
        axis=1
    )
    df = df.sort_values(["block_number"], ascending=False)
    return df

# Optional auto refresh

# -----------------------
# Current value
# -----------------------
col1, col2 = st.columns([1, 3])

with col1:
    st.subheader("Current Netflow")
    cur = get_current()
    if cur:
        st.metric(
            label="Cumulative POL → Binance",
            value=f"{cur['cumulative_netflow']} POL",
            help="Positive = net inflow to Binance; Negative = net outflow"
        )

# -----------------------
# History chart
# -----------------------
with col2:
    st.subheader("History")
    hist_rows = get_history(history_limit)
    dfh = to_df_history(hist_rows)
    if dfh.empty:
        st.info("No history yet. Keep the indexer running; snapshots will appear as Binance transfers occur.")
    else:
        st.line_chart(
            dfh.set_index("created_at_dt")["cumulative"],
            height=260
        )

# -----------------------
# Transfers table
# -----------------------
if show_transfers:
    st.subheader("Recent Transfers touching Binance")
    rows = get_transfers(direction if direction != "all" else None, tf_limit)
    dft = to_df_transfers(rows)
    if dft.empty:
        st.info("No recent transfers found.")
    else:
        st.dataframe(
            dft[["block_number", "direction", "amount_dec", "from_address", "to_address", "tx_hash"]],
            width="stretch",
            height=380
        )
if refresh_secs > 0:
    time.sleep(refresh_secs)
    st.rerun()
