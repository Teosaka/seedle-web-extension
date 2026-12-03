from ..trick import Trick
from ..treat import Treat

class Ghost(Trick):
  def __init__(self):
    super().__init__(name="ghost", base_points=6)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    if not any(isinstance(t, (Trick, Treat)) for t in board.get_adjacent(r, c)):
      bonus += 10
    return bonus
