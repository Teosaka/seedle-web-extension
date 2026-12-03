from ..crop import Crop

class PeaPod(Crop):
  def __init__(self):
    super().__init__(name="pea_pod", base_points=8)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    if all(isinstance(board.grid[r][i], Crop) for i in range(board.size[1])):
      bonus += 14
    return bonus
