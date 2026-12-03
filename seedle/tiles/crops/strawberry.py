from ..crop import Crop

class Strawberry(Crop):
  def __init__(self):
    super().__init__(name="strawberry", base_points=8)

  def get_additive_bonus(self, board, r, c):
    bonus = super().get_additive_bonus(board, r, c)
    bonus += 6 * len(self.get_boosters(board, r, c))
    return bonus
