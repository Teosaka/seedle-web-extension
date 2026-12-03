from ..treat import Treat
from ..trick import Trick

class Candy(Treat):
  def __init__(self):
    super().__init__(name="candy", base_points=8)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    if not any(isinstance(t, Trick) for t in board.get_row(r, c)):
      bonus += 6
    return bonus
