
from fastapi import FastAPI
import os, asyncpg
from pydantic import BaseModel

app = FastAPI(title="Time API")

DB_USER = os.environ.get("POSTGRES_USER", "postgres")
DB_PASSWORD = os.environ.get("POSTGRES_PASSWORD", "postgres")
DB_HOST = os.environ.get("POSTGRES_HOST", "db")
DB_PORT = int(os.environ.get("POSTGRES_PORT", "5432"))
DB_NAME = os.environ.get("POSTGRES_DB", "postgres")

async def get_pool():
    return await asyncpg.create_pool(user=DB_USER, password=DB_PASSWORD, host=DB_HOST, port=DB_PORT, database=DB_NAME, min_size=1, max_size=5)

@app.on_event("startup")
async def startup():
    pool = await get_pool()
    async with pool.acquire() as conn:
        await conn.execute("""CREATE TABLE IF NOT EXISTS ticks (id SERIAL PRIMARY KEY, ts TIMESTAMPTZ NOT NULL DEFAULT NOW())""")
    app.state.pool = pool

@app.on_event("shutdown")
async def shutdown():
    await app.state.pool.close()

class Tick(BaseModel):
    ts: str

@app.post("/tick")
async def tick():
    async with app.state.pool.acquire() as conn:
        row = await conn.fetchrow("INSERT INTO ticks DEFAULT VALUES RETURNING id, ts")
        return {"id": row["id"], "ts": row["ts"].isoformat()}

@app.get("/ticks")
async def ticks():
    async with app.state.pool.acquire() as conn:
        rows = await conn.fetch("SELECT id, ts FROM ticks ORDER BY id DESC LIMIT 50")
        return [{"id": r["id"], "ts": r["ts"].isoformat()} for r in rows]
