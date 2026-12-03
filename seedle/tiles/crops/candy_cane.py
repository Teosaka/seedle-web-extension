from ..crop import Crop

class CandyCane(Crop):
  def __init__(self):
    super().__init__(name="candy_cane", base_points=7)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    categories = [t.category for t in board.get_adjacent(r, c) if t is not None]
    if "crop" in categories and "booster" in categories:
      bonus += 8
    return bonus
