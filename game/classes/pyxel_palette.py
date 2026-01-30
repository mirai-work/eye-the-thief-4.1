import pyxel

from PIL import Image
from classes.resource_path import ResourcePath

class PyxelPalette:
    def nearest_pyxel_color(self, rgb):
        r, g, b = rgb
        best_i = 0
        best_d = 1e9
        
        for i, (pr, pg, pb) in enumerate(self.p_p):
            d = (r-pr)**2 + (g-pg)**2 + (b-pb)**2
            if d < best_d:
                best_d = d
                best_i = i
        
        return best_i
    
    def get_img_arr(self):
        img = Image.open(self.path).convert("RGB")

        w, h = img.size
        if w > 256 or h > 256:
            img = img.resize((min(w,256), min(h,256)), Image.NEAREST)
        
        pixels = img.load()
        width, height = img.size

        arr = []
        
        for y in range(height):
            row = []
            for x in range(width):
                row.append(self.nearest_pyxel_color(pixels[x, y]))
            arr.append(row)
        
        return arr
    
    def __init__(self,path):
        self.p_p = [
            (0, 0, 0),       # 0: black
            (29, 43, 83),    # 1: dark blue
            (126, 37, 83),   # 2: dark purple
            (0, 135, 81),    # 3: dark green
            (171, 82, 54),   # 4: brown
            (95, 87, 79),    # 5: dark gray
            (194, 195, 199), # 6: light gray
            (255, 241, 232), # 7: white
            (255, 0, 77),    # 8: red
            (255, 163, 0),   # 9: orange
            (255, 236, 39),  # 10: yellow
            (0, 228, 54),    # 11: green
            (41, 173, 255),  # 12: blue
            (131, 118, 156), # 13: lavender
            (255, 119, 168), # 14: pink
            (255, 204, 170), # 15: peach
        ]

        self.path = path
        self.arr = self.get_img_arr()

class DotsArts:
    def draw(self,n):
        for i in range(len(self.pictures[n])):
            for j in range(len(self.pictures[n][i])):
                pyxel.pset(j, i, self.pictures[n][i][j])

    def __init__(self):
        self.pictures = []

        for i in range(3):
            self.pictures.append(PyxelPalette(ResourcePath(f"pictures/p-{i}.png").path).arr)