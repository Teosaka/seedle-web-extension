from __future__ import annotations
from .tile import Tile
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from core.board import Board

class Crop(Tile):
    def __init__(self, name: str, base_points: int):
        super().__init__(name, "crop")
        self.base_points = base_points

    def calculate_score(self, board: Board, r: int, c: int) -> int:
        additive_bonus = self.get_additive_bonus(board, r, c)
        multiplier = self.get_multi_bonus(board, r, c)
        return max(0, (self.base_points + additive_bonus) * multiplier)

    def get_base_additive_bonus(self, board: Board, r: int, c: int) -> int:
        bonus = 0
        for t in board.get_row(r, c):
            if t is not None and t.name == "fireplace":
                bonus += 5
        for t in board.get_adjacent(r, c):
            if t is None:
                continue
            match t.name:
                case "sprinkler":
                    bonus += 5
                case "tomato":
                    bonus += 3
                case "rain":
                    if self.name == "cactus":
                        bonus -= 10
                    else:
                        bonus += 10
        return bonus

    def get_base_multi_bonus(self, board: Board, r: int, c: int) -> int:
        multiplier = 1
        for t in board.get_adjacent(r, c):
            if t is None:
                continue
            match t.name:
                case "fertilizer":
                    multiplier *= 2
                case "chili":
                    multiplier *= 2
        for t in board.check_clover(r, c):
            multiplier *= 3
        for t in board.get_row(r, c):
            if t is not None and t.name == "sun":
                multiplier *= 2
        for t in board.get_col(r, c):
            if t is not None and t.name == "moon":
                multiplier *= 2
        return multiplier

    def get_boosters(self, board: Board, r: int, c: int) -> list:
        boosters = []
        for t in board.get_adjacent(r, c):
            if t is not None and t.name in ("sprinkler", "fertilizer", "rain"):
                boosters.append(t)
        for t in board.get_row(r, c):
            if t is not None and t.name == "sun":
                boosters.append(t)
        for t in board.get_col(r, c):
            if t is not None and t.name == "moon":
                boosters.append(t)
        return boosters

    def get_additive_bonus(self, board: Board, r: int, c: int) -> int:
        return self.get_base_additive_bonus(board, r, c)

    def get_multi_bonus(self, board: Board, r: int, c: int) -> int:
        return self.get_base_multi_bonus(board, r, c)
