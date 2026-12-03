from ..treat import Treat
from ..trick import Trick

class Chocolate(Treat):
  def __init__(self):
    super().__init__(name="chocolate", base_points=14)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    for t in board.get_adjacent(r, c):
      if isinstance(t, Trick):
        bonus -= 4
    return bonus
