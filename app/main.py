from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os

app = FastAPI(title="NQ Backtest Server", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SUPABASE_JWT_SECRET = os.getenv("SUPABASE_JWT_SECRET", "")
CLICKHOUSE_HOST = os.getenv("CLICKHOUSE_HOST", "")
CLICKHOUSE_PORT = int(os.getenv("CLICKHOUSE_PORT", "8123"))
CLICKHOUSE_USER = os.getenv("CLICKHOUSE_USER", "default")
CLICKHOUSE_PASSWORD = os.getenv("CLICKHOUSE_PASSWORD", "")
CLICKHOUSE_DATABASE = os.getenv("CLICKHOUSE_DATABASE", "default")

class BacktestRequest(BaseModel):
    backtest_id: str
    symbol: str
    start_date: str
    end_date: str
    initial_capital: float
    pine_script: str
    parameters: dict

@app.get("/")
async def root():
    return {
        "service": "NQ Backtest Server",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "clickhouse_configured": bool(CLICKHOUSE_HOST and CLICKHOUSE_PASSWORD),
        "supabase_configured": bool(SUPABASE_JWT_SECRET)
    }

@app.post("/backtest")
async def run_backtest(request: BacktestRequest):
    if not CLICKHOUSE_HOST:
        raise HTTPException(status_code=500, detail="ClickHouse not configured")
    
    return {
        "backtest_id": request.backtest_id,
        "success": True,
        "message": "Backtest MVP ready",
        "metrics": {
            "totalReturn": 0.0,
            "sharpeRatio": 0.0,
            "maxDrawdown": 0.0,
            "winRate": 0.0,
            "totalTrades": 0
        },
        "trades": [],
        "equity_curve": []
    }
