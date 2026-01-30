import pyxel

class NameEnter():
    def __init__(self):
        self.name = ""
        self.max_len = 7   # ← ここを 7 に
        self.ready = False
    
    def key_to_char_compat(self, key):
        # A-Z
        if pyxel.KEY_A <= key <= pyxel.KEY_Z:
            return chr(ord('A') + key - pyxel.KEY_A)
        # 0-9
        if pyxel.KEY_0 <= key <= pyxel.KEY_9:
            return chr(ord('0') + key - pyxel.KEY_0)
        return None

    def name_enter(self):
        for key in pyxel.input_keys:
            # Backspace
            if key == pyxel.KEY_BACKSPACE:
                self.name = self.name[:-1]
                continue

            # 文字変換
            ch = self.key_to_char_compat(key)
            if ch:
                # ← ここで 7文字制限
                if len(self.name) < self.max_len:
                    self.name += ch
