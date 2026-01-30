import pyxel
from classes.resource_path import ResourcePath

class PicView:
    def images_load(self):
        for i in range(len(pyxel.images)):
            path = ResourcePath(f"pictures/p-{i}.png").path
            pyxel.images[i].load(0, 0, path)

    def __init__(self, name):
        self.name = name
        self.dial = 10
        self.view_mode = False

        self.images_load()
        for i in range(len(pyxel.images)):
            if name == "VIEWP" + str(i):
                self.dial = i
