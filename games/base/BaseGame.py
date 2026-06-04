"""Base game engine with shared scoring helpers."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class BaseGame(ABC):
    """All game engines implement session lifecycle methods."""

    def __init__(self) -> None:
        self._sessions: dict[str, dict[str, Any]] = {}

    @abstractmethod
    def start(self, session_id: str, players: list[dict]) -> dict[str, Any]:
        ...

    @abstractmethod
    def submit_answer(
        self, session_id: str, player_id: str, answer: Any
    ) -> dict[str, Any]:
        ...

    @abstractmethod
    def get_state(self, session_id: str) -> dict[str, Any]:
        ...

    @abstractmethod
    def end(self, session_id: str) -> dict[str, Any]:
        ...

    # --- Scoring helpers (used by engines) ---

    @staticmethod
    def speed_multiplier(elapsed: float, time_limit: float) -> float:
        """First 30% = 1.0, middle third = 0.75, final third = 0.5."""
        if time_limit <= 0:
            return 1.0
        ratio = elapsed / time_limit
        if ratio <= 0.3:
            return 1.0
        if ratio <= 0.66:
            return 0.75
        return 0.5

    @staticmethod
    def streak_multiplier(consecutive_correct: int) -> float:
        """+10% per streak, max 3x (streak capped at 20 for formula)."""
        capped = min(consecutive_correct, 20)
        return min(1.0 + 0.1 * capped, 3.0)

    @staticmethod
    def apply_speed_and_streak(
        base_points: int,
        elapsed: float,
        time_limit: float,
        consecutive_correct: int,
    ) -> int:
        mult = BaseGame.speed_multiplier(elapsed, time_limit)
        mult *= BaseGame.streak_multiplier(consecutive_correct)
        return int(base_points * mult)

    @staticmethod
    def partial_credit(
        base_points: int,
        correct_parts: int,
        total_parts: int,
        *,
        year_missing: bool = False,
    ) -> int:
        """Mashup/song partial credit rules."""
        if total_parts <= 0:
            return 0
        if correct_parts >= total_parts:
            return base_points
        if total_parts == 3 and correct_parts == 2 and year_missing:
            return int(base_points * 0.75)
        if correct_parts == 1 and total_parts >= 2:
            return int(base_points * 0.5)
        return 0

    @staticmethod
    def deduct_hints(base_points: int, deductions: int) -> int:
        return max(0, base_points - deductions)
