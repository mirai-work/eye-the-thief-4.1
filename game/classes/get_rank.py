import pyxel

class GetRank:
    @classmethod
    def rank_sort(cls, quartzes_2d):
        flat = [q for row in quartzes_2d for q in row]
        return sorted(flat, key=lambda q: q.value, reverse=True)
    
    @classmethod
    def get_point_table(cls, quartzes):
        point_table = [
            [0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0],
            ]
        
        for i, item in enumerate(quartzes):
            point_table[item.y][item.x] = i + 1
            
        return point_table

    @classmethod
    def rank_display(cls, quartzes):
        for i, item in enumerate(quartzes):
            pyxel.text(item.x * 20 + 5, item.y * 20 + 5, str(i + 1), 7)