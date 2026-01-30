import pyxel
from classes.input_detector import InputDetector

class DrawGrid():
    def __init__(self,last_pos):
        self.now_pos = last_pos
    
    def draw_pointer(self):
        pyxel.line(0,0,0,120,7)
        pyxel.line(0,0,160,0,7)

        pyxel.rectb(self.now_pos["x"] * 20,
                    self.now_pos["y"] * 20,
                    21,
                    21,
                    8)

    def draw_grid(self):
        for i in range(7):
            g = (i + 1) * 20
            pyxel.line(g,0,g,160,7)
            pyxel.line(0,g,160,g,7)

        self.draw_pointer()
    
    def controller(self):
        direction = InputDetector.GetDirection()
        
        if direction == "UP":
            self.now_pos["y"] -= 1
        elif direction == "DOWN":
            self.now_pos["y"] += 1
        elif direction == "LEFT":
            self.now_pos["x"] -= 1
        elif direction == "RIGHT":
            self.now_pos["x"] += 1
                
        self.now_pos["x"] = max(0, min(7, self.now_pos["x"]))
        self.now_pos["y"] = max(0, min(5, self.now_pos["y"]))