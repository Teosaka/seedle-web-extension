from __future__ import annotations
from .tile import Tile
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from core.board import Board

class Treat(Tile):
    def __init__(self, name: str, base_points: int):
        super().__init__(name, "treat")
        self.base_points = base_points

    def calculate_score(self, board: Board, r: int, c: int) -> int:
        additive_bonus = self.get_additive_bonus(board, r, c)
        multiplier = self.get_multi_bonus(board, r, c)
        return max(0, (self.base_points + additive_bonus) * multiplier)

    def get_base_additive_bonus(self, board: Board, r: int, c: int) -> int:
        bonus = 0
        for t in board.get_next_to(r, c):
            if t is None:
                continue
            match t.name:
                case "sweet_elixir":
                    bonus += 8
                case "hex_elixir":
                    bonus -= 4
                case "cauldron":
                    if board.check_cauldron(t):
                        bonus += 5
        for t in board.get_above_below(r, c):
            if t is not None and t.name == "crystal_ball":
                bonus += 8
        for t in board.get_col(r, c):
            if t is not None and t.name == "full_moon":
                bonus -= 6
        return bonus

    def get_base_multi_bonus(self, board: Board, r: int, c: int) -> int:
        multiplier = 1
        for t in board.get_row(r, c):
            if t is not None and t.name == "new_moon":
                multiplier *= 2
        return multiplier

    def get_additive_bonus(self, board: Board, r: int, c: int) -> int:
        return self.get_base_additive_bonus(board, r, c)

    def get_multi_bonus(self, board: Board, r: int, c: int) -> int:
        return self.get_base_multi_bonus(board, r, c)
