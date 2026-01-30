import pyxel
import random

from classes.quartz import Quartz
from classes.vectors import Vectors

class GameManager:
    def __init__(self):
        self.now_position = {"x": 0, "y": 0}
    
    def get_message(self,vec):
        pairs = [
            {"UNDER":True,"UPPER":False},
            {"RIGHT":True,"LEFT":False},
            {"LARGER":True,"SMALLER":False}
            ]
        
        if vec.directional_of_y:
            pairs[0]["UPPER"] = True
            pairs[0]["UNDER"] = False
            
        if vec.directional_of_x:
            pairs[1]["LEFT"] = True
            pairs[1]["RIGHT"] = False
            
        if vec.directional_of_size:
            pairs[2]["SMALLER"] = True
            pairs[2]["LARGER"] = False
            
        result = []
        
        for group in pairs:
            choice = random.choice(list(group.keys()))
            result.append(choice)
            
        nums = [0, 1, 2]
        random.shuffle(nums)

        message = []
        
        for i in range(3):
            vec = result[nums[i]]
            positive = pairs[nums[i]][vec]
            line = "THE " + vec + " ONE IS MORE "

            if positive:
                line += "EXPENSIVE."
            else:
                line += "CHEAPER."
            
            message.append(line)
        
        return message

    def draw_board(self,message):
        pyxel.rect(0, 120, 160, 40, 13)

        for i in range(3):
            pyxel.text(5, 130 + i * 6,message[i],2)
    
    def get_quartzes_map(self):
        vec = Vectors()
        quartzes_map = []

        for i in range(6):
            column = []
            for j in range(8):
                column.append(
                    Quartz(
                        x=j,
                        y=i,
                        dir_x=vec.directional_of_x,
                        dir_y=vec.directional_of_y,
                        dir_size=vec.directional_of_size,
                    )
                )
            quartzes_map.append(column)
        
        return {
            "vec":vec,
            "map":quartzes_map
            }