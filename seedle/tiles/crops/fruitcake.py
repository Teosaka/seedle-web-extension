from ..crop import Crop

class Fruitcake(Crop):
  def __init__(self):
    super().__init__(name="fruitcake", base_points=15)

  def get_additive_bonus(self, board, r, c):
    bonus = super().get_additive_bonus(board, r, c)
    bonus += -5 * len(self.get_boosters(board, r, c))
    return bonus
