from .tile import Tile

class Booster(Tile):
    def __init__(self, name: str):
        super().__init__(name, "booster")
