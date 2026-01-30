import copy
import pyxel

from datetime import datetime
from classes.resource_path import ResourcePath

class HS_Entry():
    def __init__(self,rank,score,name):
        self.rank = rank
        self.score = score
        self.name = name

class OverWrite():
    def __init__(self,o_w = False,
                 entry = HS_Entry(
                     rank = 0,score = 0,name = "KAITO"
                 )):
        self.o_w = o_w
        self.entry = entry

class SaveData:
    def view_save_data(self):
        for i in range(3):
            pyxel.text(52,71 + i * 6,self.entry_before[i].name,2)
            pyxel.text(84,71 + i * 6,str(self.entry_before[i].score),2)

    def get_hs_entry(self):
        hs_entry = []
        for item in self.save_data:
            entry = item.split(",")
            hs_entry.append(
                HS_Entry(
                    rank=int(entry[0]),
                    score=int(entry[2]),
                    name=entry[1]
                )
            )
        return hs_entry

    def get_new_hs(self):
        enter = self.over_write.entry
        after = copy.deepcopy(self.entry_before)
        after.append(enter)
        return sorted(after, key=lambda q: q.score, reverse=True)[:3]

    def save_to_file(self):
        """HS_Entryオブジェクトを文字列化して上書き保存"""
        with open(self.path, "w", encoding="utf-8") as f:
            for entry in self.entry_after:
                line = f"{entry.rank},{entry.name},{entry.score}\n"
                f.write(line)
            
            f.write(str(datetime.now()))
    
    def data_remove(self):
        with open(self.path, "w", encoding="utf-8") as f:
            for i in range(3):
                line = f"0,KAITO,0\n"
                f.write(line)
        
        with open(self.path, "r", encoding="utf-8") as f:
            self.save_data = f.read().splitlines()[:3]

        
        self.entry_before = self.get_hs_entry()

    def __init__(self, over_write):
        self.path = ResourcePath("savedata/savedata.txt").path

        # ファイル読み込み
        with open(self.path, "r", encoding="utf-8") as f:
            self.save_data = f.read().splitlines()[:3]

        self.entry_before = self.get_hs_entry()
        self.over_write = over_write

        if over_write.o_w:
            self.entry_after = self.get_new_hs()
            # 上書き保存
            self.save_to_file()
            self.entry_before = self.entry_after
        else:
            self.entry_after = self.entry_before

