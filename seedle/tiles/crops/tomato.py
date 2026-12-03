from ..crop import Crop

class Tomato(Crop):
  def __init__(self):
    super().__init__(name="tomato", base_points=12)
