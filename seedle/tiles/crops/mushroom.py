from ..crop import Crop
from ..booster import Booster

class Mushroom(Crop):
  def __init__(self):
    super().__init__(name="mushroom", base_points=5)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    if not any(isinstance(t, Booster) for t in board.get_adjacent(r, c)):
      bonus += 15
    return bonus
