from ..trick import Trick

class ZombieHand(Trick):
  def __init__(self):
    super().__init__(name="zombie_hand", base_points=6)

  def get_additive_bonus(self, board, r: int, c: int):
    bonus = super().get_additive_bonus(board, r, c)
    bonus += 8 * board.count_gravestones_next_to(r, c)
    return bonus
