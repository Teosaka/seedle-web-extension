from ..crop import Crop

class Peach(Crop):
  def __init__(self):
    super().__init__(name="peach", base_points=8)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    if (r == 1):
      bonus += 4
    elif (r == 2):
      bonus += 8
    return bonus
