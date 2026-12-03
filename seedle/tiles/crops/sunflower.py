from ..crop import Crop

class Sunflower(Crop):
  def __init__(self):
    super().__init__(name="sunflower", base_points=7)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    if any(t is not None and t.name == "sun" for t in board.get_row(r, c)):
      bonus += 10
    if any(t is not None and t.name == "moon" for t in board.get_col(r, c)):
      bonus += 10
    for t in board.get_adjacent(r, c):
      if t is not None and t.name == "beehive":
        bonus += 8
    return bonus
