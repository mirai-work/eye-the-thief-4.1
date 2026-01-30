import pyxel

class InputDetector:
    UP = [
        pyxel.KEY_UP,
        pyxel.GAMEPAD1_BUTTON_DPAD_UP,
        pyxel.KEY_W,
    ]

    DOWN = [
        pyxel.KEY_DOWN,
        pyxel.GAMEPAD1_BUTTON_DPAD_DOWN,
        pyxel.KEY_S,
    ]

    LEFT = [
        pyxel.KEY_LEFT,
        pyxel.GAMEPAD1_BUTTON_DPAD_LEFT,
        pyxel.KEY_A,
    ]

    RIGHT = [
        pyxel.KEY_RIGHT,
        pyxel.GAMEPAD1_BUTTON_DPAD_RIGHT,
        pyxel.KEY_D,
    ]

    JUMP = [
        pyxel.KEY_SPACE,
        pyxel.GAMEPAD1_BUTTON_A,   # ← ゲームパッド用（必要なら）
    ]

    SCREENSHOT = [pyxel.KEY_F1,]

    DIRECTIONS = {
        "UP": UP,
        "DOWN": DOWN,
        "LEFT": LEFT,
        "RIGHT": RIGHT,
    }

    @classmethod
    def GetDirection(cls):
        for direction, keys in cls.DIRECTIONS.items():
            for key in keys:
                if pyxel.btnp(key):
                    return direction
        return None

    @classmethod
    def IsJump(cls):
        for key in cls.JUMP:
            if pyxel.btnp(key):
                return True
        return False
    
    @classmethod
    def IsSS(cls):
        for key in cls.SCREENSHOT:
            if pyxel.btnp(key):
                print("it was screenshotted!!")
                return True
            return False
