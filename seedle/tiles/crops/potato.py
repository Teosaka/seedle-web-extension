from ..crop import Crop

class Potato(Crop):
  def __init__(self):
    super().__init__(name="potato", base_points=5)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    if board.is_corner(r, c):
      bonus += 10
    elif board.is_edge(r, c):
      bonus += 5
    for t in board.get_adjacent(r, c):
      if t is not None and t.name == "fire":
        bonus += 10
    return bonus
