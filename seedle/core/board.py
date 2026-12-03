from tiles.tile import Tile

class Board:
  def __init__(self, size=(3,3), blocked_spaces=None):
    self.size = size
    self.blocked_spaces = blocked_spaces if blocked_spaces is not None else []
    self.grid = [[None for _ in range(size[1])] for _ in range(size[0])]

  def is_valid_pos(self, r: int, c: int) -> bool:
    max_r, max_c = self.size
    if not (0 <= r < max_r and 0 <= c < max_c):
      return False
    if (r, c) in self.blocked_spaces:
      return False
    return True

  def get_next_to(self, r: int, c: int) -> list[Tile]:
    neighbors = []
    for dr in [-1, 0, 1]:
      for dc in [-1, 0, 1]:
        if (dr == 0) == (dc == 0):
          continue
        next_r = r + dr
        next_c = c + dc
        if self.is_valid_pos(next_r, next_c):
          neighbors.append(self.grid[next_r][next_c])
    return neighbors

  def get_adjacent(self, r: int, c: int) -> list:
    adjacent = []
    for dr in [-1, 0, 1]:
      for dc in [-1, 0, 1]:
        if dr == 0 and dc == 0:
          continue
        next_r = r + dr
        next_c = c + dc
        if self.is_valid_pos(next_r, next_c):
          adjacent.append(self.grid[next_r][next_c])
    return adjacent

  def get_left_right(self, r: int, c: int) -> list[Tile]:
    tiles = []
    for dc in [-1, 1]:
      if self.is_valid_pos(r, c + dc):
        tiles.append(self.grid[r][c + dc])
    return tiles

  def get_above_below(self, r: int, c: int) -> list[Tile]:
    tiles = []
    for dr in [-1, 1]:
      if self.is_valid_pos(r + dr, c):
        tiles.append(self.grid[r + dr][c])
    return tiles

  def get_row(self, r: int, c: int) -> list[Tile]:
    row = []
    for dc in range(self.size[1]):
      if self.is_valid_pos(r, dc):
        if (c != dc):
          row.append(self.grid[r][dc])
    return row

  def get_col(self, r: int, c: int) -> list[Tile]:
    col = []
    for dr in range(self.size[0]):
      if self.is_valid_pos(dr, c):
        if (r != dr):
          col.append(self.grid[dr][c])
    return col

  def check_clover(self, r: int, c: int) -> list[Tile]:
    clovers = []
    for dr, dc in [(0, -1), (0, 1), (1, 0)]:
      if self.is_valid_pos(r + dr, c + dc):
        t = self.grid[r + dr][c + dc]
        if t is not None and t.name == "clover":
          clovers.append(t)
    return clovers

  def check_cauldron(self, cauldron: Tile) -> bool:
    r, c = self.find(cauldron)
    categories = [t.category for t in self.get_next_to(r, c) if t is not None]
    return "trick" in categories and "treat" in categories

  def count_gravestones_next_to(self, r: int, c: int) -> int:
    count = 0
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
      if (r + dr, c + dc) in self.blocked_spaces:
        count += 1
    return count

  def find(self, tile: Tile):
    for r in range(self.size[0]):
      for c in range(self.size[1]):
        if self.grid[r][c] is tile:
          return (r, c)
    return None

  def get_open_cells(self) -> list:
    cells = []
    for r in range(self.size[0]):
      for c in range(self.size[1]):
        if self.is_valid_pos(r, c):
          cells.append((r, c))
    return cells

  def is_center(self, r: int, c: int) -> bool:
    return (r == 1 and c == 1)

  def is_corner(self, r: int, c: int) -> bool:
    if (r == 0 or r == 2):
      if (c == 0 or c == 2):
        return True
    return False

  def is_edge(self, r: int, c: int) -> bool:
    return not (self.is_center(r, c) or self.is_corner(r, c))

  def __str__(self):
    lines = []
    for r in range(self.size[0]):
      row = []
      for c in range(self.size[1]):
        if (r, c) in self.blocked_spaces:
          row.append("gravestone".center(12))
        elif self.grid[r][c] is None:
          row.append("-".center(12))
        else:
          row.append(self.grid[r][c].name.center(12))
      lines.append("|".join(row))
    return "\n".join(lines)
