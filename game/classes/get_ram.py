import time

from classes.draw_grid import DrawGrid
from classes.game_manager import GameManager
from classes.get_rank import GetRank
from classes.pic_view import PicView

class GetRam:
    def __init__(self,last_pos = {"x" : 0,"y" : 0}):
        self.last_pos = last_pos
        self.draw_grid = DrawGrid(self.last_pos)

        self.game_manager = GameManager()
        self.quartzes_map = self.game_manager.get_quartzes_map()
        self.message = self.game_manager.get_message(self.quartzes_map["vec"])

        self.rank = GetRank()
        self.ranked = self.rank.rank_sort(self.quartzes_map["map"])
        self.point_table = self.rank.get_point_table(self.ranked)

        self.add_score = 0 #0
        self.last_time = time.time() #11 #19
        self.penalty = 0 #15
        self.ranking_mode = False #17
        self.reload_time = 30 #17
        self.selected_rank = 0 #18
        self.time_over = False #19