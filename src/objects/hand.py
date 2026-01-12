# src/objects/hand.py
import pyxel
import math
from src import config

class Hand:
    def __init__(self):
        self.x = config.SCREEN_W // 2
        self.y = config.SCREEN_H // 2
        self.radius = config.HAND_RADIUS
        self.vx = 0
        self.vy = 0

    def update(self):
        prev_x, prev_y = self.x, self.y
        self.x = pyxel.mouse_x
        self.y = pyxel.mouse_y
        
        # 速度の計算
        self.vx = self.x - prev_x
        self.vy = self.y - prev_y

    def check_collision(self, egg):
        # ここに当たり判定と反射のロジックを書く
        # (長くなるので省略しますが、前回のロジックをここに移動します)
        pass

    def draw(self):
        pyxel.circ(self.x, self.y, self.radius, config.COL_HAND)
        pyxel.circb(self.x, self.y, self.radius, 8)