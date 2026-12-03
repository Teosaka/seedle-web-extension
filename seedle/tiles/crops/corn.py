from ..crop import Crop

class Corn(Crop):
  def __init__(self):
    super().__init__(name="corn", base_points=14)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    for t in board.get_adjacent(r, c):
      if t is not None and t.name == "fire":
        bonus += 10
    return bonus
