from ..crop import Crop

class Lettuce(Crop):
  def __init__(self):
    super().__init__(name="lettuce", base_points=24)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    for tile in board.get_next_to(r, c):
      if isinstance(tile, Crop):
        bonus -= 6
    return bonus
