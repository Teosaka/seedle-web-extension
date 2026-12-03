from core.board import Board
from core.engine import score_board
from optimization.solver import solve
from tiles.registry import create_tile, get_tile_names
from flask import Flask, jsonify, request

app = Flask(__name__)

def block_spaces(rocks) -> list:
  blocked = []
  for rock in rocks:
    r = rock // 3
    c = rock % 3
    blocked.append((r, c))
  return blocked

def create_hand(hand, mode) -> list:
  return [create_tile(name, mode) for name in hand]

def str_rep(grid):
  flat_board = []
  for r in range(3):
    for c in range(3):
      if grid[r][c] is None:
        flat_board.append("-")
      else:
        flat_board.append(grid[r][c].name)
  return flat_board

@app.route("/solve", methods=["POST"])
def extension_solve():
  data = request.json
  board = data.get("board")
  hand = data.get("hand")
  mode = data.get("mode")
  best_score, best_grid = solve(Board(blocked_spaces=block_spaces(board)), create_hand(hand, mode))
  solution = str_rep(best_grid)
  return jsonify({"solution": solution})


if __name__ == "__main__":
  app.run(port=5000)
