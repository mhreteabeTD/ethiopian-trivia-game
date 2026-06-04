from games.base.BaseGame import BaseGame


class SongGuessEngine(BaseGame):
    def start(self, session_id: str, players: list) -> dict:
        self._sessions[session_id] = {
            "players": players,
            "status": "active",
            "revealed_lines": 0,
            "hints_used": 0,
        }
        return self.get_state(session_id)

    def submit_answer(self, session_id: str, player_id: str, answer: dict) -> dict:
        return {"ok": False, "message": "not_implemented", "session_id": session_id}

    def get_state(self, session_id: str) -> dict:
        return self._sessions.get(session_id, {"status": "unknown"})

    def end(self, session_id: str) -> dict:
        state = self._sessions.pop(session_id, {})
        state["status"] = "ended"
        return state


engine = SongGuessEngine()
