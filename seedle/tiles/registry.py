from .booster import Booster
from .crops.carrot import Carrot
from .crops.bamboo import Bamboo
from .crops.peach import Peach
from .crops.lettuce import Lettuce
from .crops.clover import Clover
from .crops.corn import Corn
from .crops.potato import Potato
from .crops.pumpkin import Pumpkin
from .crops.sunflower import Sunflower
from .crops.rice import Rice
from .crops.tomato import Tomato
from .crops.chili import Chili
from .crops.mushroom import Mushroom
from .crops.cactus import Cactus
from .crops.berry_bush import BerryBush
from .crops.pea_pod import PeaPod
from .crops.strawberry import Strawberry
from .treats.candy import Candy
from .treats.lollipop import Lollipop
from .treats.cookie import Cookie
from .treats.chocolate import Chocolate
from .tricks.ghost import Ghost
from .tricks.zombie_hand import ZombieHand
from .tricks.spider_web import SpiderWeb
from .tricks.batty import Batty
from .crops.snowy import Snowy
from .crops.fruitcake import Fruitcake
from .crops.candy_cane import CandyCane

TILES = {
  "day": {
    "carrot": Carrot, "bamboo": Bamboo, "peach": Peach, "lettuce": Lettuce,
    "clover": Clover, "corn": Corn, "potato": Potato, "pumpkin": Pumpkin,
    "sunflower": Sunflower, "rice": Rice, "tomato": Tomato, "chili": Chili,
    "mushroom": Mushroom, "cactus": Cactus, "berry_bush": BerryBush,
    "pea_pod": PeaPod, "strawberry": Strawberry, "snowy": Snowy,
    "fruitcake": Fruitcake, "candy_cane": CandyCane
  },
  "night": {
    "candy": Candy, "lollipop": Lollipop, "cookie": Cookie, "chocolate": Chocolate,
    "ghost": Ghost, "zombie_hand": ZombieHand, "spider_web": SpiderWeb, "batty": Batty,
  },
}

BOOSTERS = {
  "day": ["rain", "fire", "sun", "moon", "sprinkler", "fertilizer", "beehive", "fireplace"],
  "night": ["sweet_elixir", "hex_elixir", "full_moon", "new_moon", "crystal_ball", "cauldron"],
}

def get_tile_names(mode: str) -> list:
  return list(TILES[mode]) + BOOSTERS[mode]

def create_tile(name: str, mode: str):
  name = name.strip().lower().replace(" ", "_")
  if name in TILES[mode]:
    return TILES[mode][name]()
  if name in BOOSTERS[mode]:
    return Booster(name)
  raise ValueError(f"'{name}' is not a {mode} mode tile")
