class Tile:
    def __init__(self, name: str, category: str):
        self.name = name
        self.category = category

    def calculate_score(self, board, r: int, c: int) -> int:
        return 0

    def __repr__(self):
        return f"{self.name} ({self.category})"