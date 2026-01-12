# src/objects/egg.py
import pyxel
from src import config

class Egg:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vx = pyxel.rndf(-1.0, 1.0)
        self.vy = 0
        self.radius = config.EGG_RADIUS
        self.is_broken = False
        self.active = True

    def update(self):
        if not self.active or self.is_broken:
            return

        # 物理計算に config の値を使う
        self.vy += config.GRAVITY
        self.vx *= config.AIR_RESISTANCE
        self.x += self.vx
        self.y += self.vy

        # 壁判定
        if self.x < self.radius:
            self.x = self.radius
            self.vx *= -0.8
        elif self.x > config.SCREEN_W - self.radius:
            self.x = config.SCREEN_W - self.radius
            self.vx *= -0.8

        # 床判定
        if self.y > config.SCREEN_H - self.radius:
            self.break_egg()

    def break_egg(self):
        if not self.is_broken:
            self.is_broken = True
            pyxel.play(0, 1)

    def draw(self):
        if self.is_broken:
            # 割れた卵の描画
            pyxel.circ(self.x, self.y, self.radius, 10) # 黄身
            pyxel.pset(self.x-2, self.y-3, 7)
            pyxel.pset(self.x+3, self.y+2, 7)
        else:
            # 通常の卵
            pyxel.circ(self.x, self.y, self.radius, config.COL_EGG)
            pyxel.pset(self.x-2, self.y-2, 1) # ツヤ