from ..crop import Crop

class BerryBush(Crop):
  def __init__(self):
    super().__init__(name="berry_bush", base_points=8)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    boosters = self.get_boosters(board, r, c)
    for t in board.get_adjacent(r, c):
      if t is not None and t.name == "beehive":
        boosters.append(t)
        bonus += 8
    if len(boosters) > 0:
      bonus += 10
    else:
      bonus -= 4
    return bonus
