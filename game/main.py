import pyxel
import time

from classes.get_ram import GetRam
from classes.save_data import HS_Entry
from classes.input_detector import InputDetector
from classes.name_enter import NameEnter
from classes.save_data import OverWrite
from classes.pic_view import PicView
from classes.save_data import SaveData
from classes.rom_data import RomData

class App:
    def __init__(self):
        pyxel.init(160, 160)   # ← まず最初に初期化！

        self.on_goind = False

        self.rom = RomData()
        self.name_enter = NameEnter()
        self.pic_view = PicView("")  # ← ここで画像loadしてもOK

        self.last_pos = {"x": 0, "y": 0}
        self.ram = GetRam(self.last_pos)

        self.drawn = False
        self.frame_time = 0
        self.load_timer = 0
        self.last_time = time.time()
        self.reload = False
        self.remaining = self.rom.time_lim
        self.save_data = SaveData(OverWrite())
        self.score = 0
        pyxel.run(self.update, self.draw)
    
    def time_printer(self):
        now_time = time.time()
        time_dif = now_time - self.ram.last_time

        return time_dif
    
    def add_cost(self):
        add_time = self.time_printer()
        self.ram.penalty = self.ram.selected_rank / 2
        add_cost = add_time + self.ram.penalty

        #print(add_cost)

        self.remaining -= add_cost
        #print(self.remaining)
    
    def select_enter(self):
        y = self.last_pos["y"]
        x = self.last_pos["x"]

        if InputDetector.IsJump():
            self.ram.selected_rank = self.ram.point_table[y][x]
            #print("rank = " + str(self.ram.rank))
            self.ram.add_score = self.rom.score_ranking[self.ram.selected_rank - 1]
            self.score += self.ram.add_score

            self.add_cost()

            self.reload = True

    def update(self):
        if InputDetector.IsSS():
            pyxel.screenshot(1)

        if self.reload:
            self.load_timer += 1
            if self.load_timer >= self.ram.reload_time:
                if self.ram.time_over:
                    self.on_goind = False
                    self.ram.time_over = False

                    self.score = 0
                else:
                    self.ram = GetRam(self.last_pos)
                    #print("RAM was refreshed!!")

                self.reload = False
                self.load_timer = 0
            return
        
        if self.on_goind:
            self.ram.draw_grid.controller()
            self.select_enter()

            if self.remaining <= 0 and self.ram.time_over == False:
                self.ram.reload_time = 120
                
                if self.name_enter.name == "":
                    self.name_enter.name = "KAITO"
                
                if self.name_enter.name != "CHEETAH":
                    self.save_data = SaveData(
                        OverWrite(
                            o_w=True,
                            entry=HS_Entry(
                                rank=0,
                                score=self.score,
                                name=self.name_enter.name
                                )
                            )
                        )
                
                self.last_pos = {"x" : 0,"y" : 0}
                self.ram.time_over = True
        else:
            self.frame_time = pyxel.frame_count / 3
            self.name_enter.name_enter()

            if InputDetector.IsJump() and self.pic_view.view_mode:
                self.name_enter.name = ""
                self.pic_view.view_mode = False
            elif InputDetector.IsJump() and self.ram.ranking_mode:
                self.name_enter.name = ""
                self.ram.ranking_mode = False
            elif InputDetector.IsJump():
                self.pic_view = PicView(self.name_enter.name)

                if self.pic_view.dial < 10:
                    self.pic_view.view_mode = True
                    print("dial = " + str(self.pic_view.dial))
                elif self.name_enter.name == "RANKING":
                    self.ram.ranking_mode = True
                elif self.name_enter.name == "REMOVE":
                    self.save_data.data_remove()
                    self.name_enter.name = ""
                else:
                    self.on_goind = True
                    self.remaining = self.rom.time_lim
    
    def score_display(self):
        rem = f'{self.remaining:05.1f}'
        pyxel.text(140,150,rem,8)
        pyxel.text(140,140,str(self.score),8)

    def draw(self):
        def re_draw():
            pyxel.cls(0)
            
            self.ram.draw_grid.draw_grid()
            self.ram.game_manager.draw_board(self.ram.message)

            if self.remaining > 0:
                self.score_display()

            for y, row in enumerate(self.ram.quartzes_map["map"]):
                for x, item in enumerate(row):
                    pyxel.circ(x * 20 + 10,
                               y * 20 + 10, 
                               (item.size)/2.2,
                               item.color)
                else:
                    self.drawn = True

        def game_going():
            re_draw()

            if self.ram.time_over:
                pyxel.text(140,150,"000.0",8)
                pyxel.text(140,140,str(self.score),3)

            if self.reload:
                pyxel.text(self.ram.last_pos["x"] * 20 + 5,
                       self.ram.last_pos["y"] * 20 + 5,
                       str(self.ram.add_score), 8)
            
            if self.name_enter.name == "CHEETAH":
                self.ram.rank.rank_display(self.ram.ranked)
            self.last_pos = self.ram.draw_grid.now_pos
        
        def title_screen():
            pyxel.blt(0, 0, 2, 0, 0, 160, 160)
            #self.rom.dots_arts.draw(2)

            color_a = 13 - int((self.frame_time / 2) % 2) * 6
            color_b = 13 - int((self.frame_time / 2) % 2) * 11

            pyxel.rect(39, 99, 81, 13, 0)
            pyxel.text(44, 100,"SPACE KEY TO START",color_a)
            pyxel.text(40, 106,"YOUR NAME IS:", color_a)
            pyxel.text(92, 106,self.name_enter.name, color_b)
            self.rom.draw_logo(self.rom.logo,self.frame_time)

        if self.on_goind:
            game_going()
        else:
            pyxel.cls(0)

            if self.pic_view.view_mode:
                pyxel.blt(0, 0, self.pic_view.dial, 0, 0, 160, 160)
            elif self.ram.ranking_mode:
                self.save_data.view_save_data()
            else:
                title_screen()

App()