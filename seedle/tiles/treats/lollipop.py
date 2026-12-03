from ..treat import Treat

class Lollipop(Treat):
  def __init__(self):
    super().__init__(name="lollipop", base_points=6)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    if board.is_corner(r, c):
      bonus += 8
    return bonus
