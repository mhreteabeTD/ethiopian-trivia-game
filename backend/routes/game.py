import importlib
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from backend.routes.auth import get_verified_user

router = APIRouter()

ENGINE_MAP = {
    "whoami": "games.whoami.engine",
    "feud": "games.feud.engine",
    "jeopardy": "games.jeopardy.engine",
    "mashup": "games.mashup.engine",
    "songguess": "games.songguess.engine",
}


def _load_engine(game_type: str):
    module_path = ENGINE_MAP.get(game_type)
    if not module_path:
        raise HTTPException(status_code=404, detail="Unknown game type")
    mod = importlib.import_module(module_path)
    return mod.engine


class StartGameRequest(BaseModel):
    session_id: str
    game_type: str
    players: list[dict[str, Any]] = []


class SubmitAnswerRequest(BaseModel):
    session_id: str
    game_type: str
    answer: Any = None


@router.post("/start")
async def start_game(
    body: StartGameRequest,
    user: dict = Depends(get_verified_user),
):
    engine = _load_engine(body.game_type)
    state = engine.start(body.session_id, body.players)
    return {"ok": True, "state": state, "user_id": user.get("id")}


@router.post("/submit")
async def submit_answer(
    body: SubmitAnswerRequest,
    user: dict = Depends(get_verified_user),
):
    engine = _load_engine(body.game_type)
    player_id = str(user.get("id", ""))
    result = engine.submit_answer(body.session_id, player_id, body.answer)
    return {"ok": True, "result": result}


@router.get("/state/{game_type}/{session_id}")
async def get_state(
    game_type: str,
    session_id: str,
    user: dict = Depends(get_verified_user),
):
    engine = _load_engine(game_type)
    return {"ok": True, "state": engine.get_state(session_id), "user_id": user.get("id")}


@router.post("/end")
async def end_game(
    body: StartGameRequest,
    user: dict = Depends(get_verified_user),
):
    engine = _load_engine(body.game_type)
    state = engine.end(body.session_id)
    return {"ok": True, "state": state, "user_id": user.get("id")}
