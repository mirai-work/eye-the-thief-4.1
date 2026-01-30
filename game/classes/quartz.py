import random

class Quartz:
    def __init__(self, x, y, dir_x=False, dir_y=False, dir_size=False):
        self.x = x
        self.y = y
        self.directional_of_x = dir_x
        self.directional_of_y = dir_y
        self.directional_of_size = dir_size

        self.size = random.randint(10, 20)

        self.x_lv = self.x
        self.y_lv = self.y
        self.size_lv = self.size - 10
        self.lank = 0
        self.color = random.choice(
            [1, 2, 3, 4, 5, 9, 10, 11, 12]
        )

        if self.directional_of_x:
            self.x_lv = 7 - self.x_lv

        if self.directional_of_y:
            self.y_lv = 5 - self.y_lv
        
        if self.directional_of_size:
            self.size_lv = 20 - self.size

        self.value = self.get_value()

    def get_value(self):
        size_val =  self.size_lv * 7
        x_val = self.x_lv * 10
        y_val = self.y_lv * 12

        return size_val + x_val + y_val