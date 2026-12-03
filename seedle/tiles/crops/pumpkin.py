from ..crop import Crop

class Pumpkin(Crop):
  def __init__(self):
    super().__init__(name="pumpkin", base_points=6)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    if board.is_center(r, c):
      bonus += 18
    return bonus
