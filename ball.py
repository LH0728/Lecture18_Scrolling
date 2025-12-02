from pico2d import *
from random import *
import common


class Ball:
    image = None
    def __init__(self):
        if Ball.image == None:
            self.image = load_image('ball21x21.png')
        self.x, self.y = randint(50, common.court.cw), randint(50, common.court.ch)

    def draw(self):
        self.imag