from ..crop import Crop

class Cactus(Crop):
  def __init__(self):
    super().__init__(name="cactus", base_points=24)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    for t in board.get_adjacent(r, c):
      if isinstance(t, Crop):
        bonus -= 4
    return bonus
