from ..trick import Trick
from ..treat import Treat

class Batty(Trick):
  def __init__(self):
    super().__init__(name="batty", base_points=6)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    if any(isinstance(t, Treat) for t in board.get_row(r, c)):
      bonus += 8
    return bonus
