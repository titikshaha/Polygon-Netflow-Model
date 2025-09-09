import os
from dotenv import load_dotenv

load_dotenv()
#simply connect to polygon rpc
POLYGON_RPC_URL = os.getenv("POLYGON_RPC_URL")
if not POLYGON_RPC_URL:
    raise ValueError("POLYGON_RPC_URL missing in .env")
