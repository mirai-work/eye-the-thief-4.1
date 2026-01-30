import random

class Vectors:
    def __init__(self):
        self.directional_of_x = random.choice([True, False])
        self.directional_of_y = random.choice([True, False])
        self.directional_of_size = random.choice([True, False])