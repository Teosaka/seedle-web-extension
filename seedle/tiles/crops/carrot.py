from ..crop import Crop

class Carrot(Crop):
  def __init__(self):
    super().__init__(name="carrot", base_points=8)

  def get_additive_bonus(self, board, r: int, c: int) -> int:
    bonus = super().get_additive_bonus(board, r, c)
    if r == 2:
      bonus += 12
    return bonus
