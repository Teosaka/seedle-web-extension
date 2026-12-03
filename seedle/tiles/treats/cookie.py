from ..treat import Treat

class Cookie(Treat):
  def __init__(self):
    super().__init__(name="cookie", base_points=5)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    for t in board.get_adjacent(r, c):
      if isinstance(t, Treat):
        bonus += 4
    return bonus
