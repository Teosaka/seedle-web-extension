from core.board import Board

def score_board(board: Board) -> int:
  total = 0
  for r in range(board.size[0]):
    for c in range(board.size[1]):
      tile = board.grid[r][c]
      if tile is not None:
        total += tile.calculate_score(board, r, c)
  return total
