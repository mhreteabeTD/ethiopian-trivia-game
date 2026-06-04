import json
import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

from backend.db.database import init_db
from backend.routes import auth, game
from backend.websocket.manager import manager

load_dotenv(Path(__file__).resolve().parents[1] / ".env")

app = FastAPI(title="Ethiopian Celebrity Trivia API")

webapp_url = os.getenv("WEBAPP_URL", "")
cors_extra = os.getenv("CORS_ORIGINS", "http://localhost:5173")
origins = [
    "https://web.telegram.org",
    "https://telegram.org",
]
if webapp_url:
    origins.append(webapp_url.rstrip("/"))
origins.extend(o.strip() for o in cors_extra.split(",") if o.strip())

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(game.router, prefix="/game", tags=["game"])


@app.on_event("startup")
async def startup():
    init_db()


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.websocket("/ws/{session_id}")
async def websocket_endpoint(session_id: str, websocket: WebSocket):
    await manager.connect(session_id, websocket)
    try:
        await manager.broadcast(
            session_id,
            {"type": "connected", "session_id": session_id},
        )
        while True:
            data = await websocket.receive_text()
            try:
                msg = json.loads(data)
            except json.JSONDecodeError:
                msg = {"type": "message", "raw": data}
            await manager.broadcast(session_id, {"type": "relay", "payload": msg})
    except WebSocketDisconnect:
        manager.disconnect(session_id, websocket)
