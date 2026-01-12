# src/main.py
import pyxel
from src import config
from src.objects.egg import Egg
from src.objects.hand import Hand

class App:
    def __init__(self):
        pyxel.init(config.SCREEN_W, config.SCREEN_H, title="Egg Juggler", fps=config.FPS)
        
        # 音のロードなどをここで行う
        # pyxel.load("assets/my_resource.pyxres") 
        
        self.reset_game()
        pyxel.run(self.update, self.draw)

    def reset_game(self):
        self.hand = Hand()
        self.eggs = [Egg(config.SCREEN_W // 2, -20)]
        self.game_over = False

    def update(self):
        if pyxel.btnp(pyxel.KEY_R):
            self.reset_game()

        self.hand.update()

        # 卵の更新ループ
        for egg in self.eggs:
            egg.update()
            # 手との衝突判定呼び出し
            self.hand.check_collision(egg) 
        
        # ... (卵同士の衝突判定やスポーン処理などはここに書く) ...

    def draw(self):
        pyxel.cls(config.COL_BG)
        self.hand.draw()
        for egg in self.eggs:
            egg.draw()