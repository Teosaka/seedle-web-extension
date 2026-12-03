from ..trick import Trick

class SpiderWeb(Trick):
  def __init__(self):
    super().__init__(name="spider_web", base_points=4)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    for t in board.get_adjacent(r, c):
      if isinstance(t, Trick):
        bonus += 4
    return bonus
