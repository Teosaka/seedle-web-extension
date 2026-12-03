from ..crop import Crop

class Bamboo(Crop):
  def __init__(self):
    super().__init__(name="bamboo", base_points=4)

  def get_additive_bonus(self, board, r: int, c: int) -> int:
    bonus = super().get_additive_bonus(board, r, c)
    bamboo_count = 1
    for t in board.get_col(r, c):
      if t is not None and t.name == "bamboo":
        bamboo_count += 1
    bonus += 4 * bamboo_count
    return bonus
