from ..crop import Crop

class Snowy(Crop):
  def __init__(self):
    super().__init__(name="snowy", base_points=10)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    for t in board.get_adjacent(r, c):
      if isinstance(t, Crop):
        bonus += 5
    if any(t is not None and t.name == "fireplace" for t in board.get_adjacent(r, c)):
      bonus -= 10
    return bonus
