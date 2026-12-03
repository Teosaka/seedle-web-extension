from itertools import combinations, permutations
from core.board import Board
from core.engine import score_board

def solve(board: Board, hand: list, best: bool = True):
  cells = board.get_open_cells()
  count = min(len(hand), len(cells))
  best_score = -1 if best else None
  best_grid = None

  tried_hands = set()
  for chosen in combinations(hand, count):
    hand_key = tuple(sorted(t.name for t in chosen))
    if hand_key in tried_hands:
      continue
    tried_hands.add(hand_key)

    slots = list(chosen) + [None] * (len(cells) - count)
    tried = set()
    for arrangement in permutations(slots):
      key = tuple(t.name if t is not None else None for t in arrangement)
      if key in tried:
        continue
      tried.add(key)

      for (r, c), tile in zip(cells, arrangement):
        board.grid[r][c] = tile
      score = score_board(board)
      if (best):
        if score > best_score:
          best_score = score
          best_grid = [row[:] for row in board.grid]
      else:
        if best_score is None or score < best_score:
          best_score = score
          best_grid = [row[:] for row in board.grid]

  return best_score, best_grid
