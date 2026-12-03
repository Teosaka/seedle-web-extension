from ..crop import Crop

class Rice(Crop):
  def __init__(self):
    super().__init__(name="rice", base_points=9)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    if any(t is not None and t.name == "sprinkler" for t in board.get_next_to(r, c)):
      bonus += 8
    return bonus
