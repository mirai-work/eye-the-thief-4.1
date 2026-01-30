import pyxel
from classes.resource_path import ResourcePath
from classes.pyxel_palette import DotsArts

class RomData:
    def __init__(self):
        self.score_ranking = [
            167,125,100,83,71,63,56,50,
            45,42,38,36,33,31,29,28,
            26,25,24,23,22,21,20,19,
            19,18,17,17,16,16,15,15,
            14,14,14,13,13,13,12,12,
            12,11,11,11,11,10,10,10
        ]

        self.time_lim = 200

        # ファイルを「1行ずつ」読み込む
        path = ResourcePath("logo/title_l80.txt").path
        with open(path, "r", encoding="utf-8") as f:
            self.logo = f.read().splitlines()
        
        self.dots_arts = DotsArts()

    @classmethod
    def draw_logo(cls, logo, ft):
        for i, item in enumerate(logo):
            color = int(ft % 2) * 9
            pyxel.text(4, (i + 1) * 4, item, color)
