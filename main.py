import pygame as py
from Solver import *
from random import randint
from math import sin, cos

# create_link(Vector2D(540, 60), Vector2D(1040, 60), 3, 0, False, True)
# create_link(Vector2D(140, 360), Vector2D(940, 360), 30, 15, True, False)

import pygame as pg
import sys

class App:
    def __init__(self, WIDTH = 1080, HEIGHT = 720, FPS = 60,  FPSlock = True):
        self.res = self.width, self.height = (WIDTH, HEIGHT)
        self.screen = pg.display.set_mode(self.res)
        self.clock = pg.time.Clock()
        self.target_fps = FPS
        self.time = 0
        self.FPSlock = FPSlock
        self.dt = self.clock.tick(self.target_fps) * 0.0001
        self.solver = Solver()
        self.i = 0
        self.nObj = 120

    def update(self):
        sub_step = 1
        sub_dt = self.dt / sub_step
        for i in range(0, sub_step):
            self.solver.update(sub_dt)
            print(len(object_array))

        if round(self.clock.get_fps()) >= self.target_fps-1 and py.time.get_ticks() / 100 > self.i:
            i = self.i / 15
            vel = Vector2D((cos(i) - sin(i)) * 4, abs(cos(i) + sin(i)) * 5)
            object_array.append(Circle(540, 250, randint(8, 20), rgb_rainbow_gradient[self.i%35], vel=vel))
            self.i += 1

    def draw(self):
        self.screen.fill((15, 15, 15))
        py.draw.circle(self.screen, (0, 0, 0), (540, 360), 330)

        for ball in object_array:
            ball.draw(py, self.screen)

        for link in link_array:
            link.draw(py, self.screen)

        pg.display.flip()

    def run(self):
        while True:
            self.get_time()
            self.check_events()

            self.update()
            self.draw()

            if self.FPSlock:
                self.dt = self.clock.tick(self.target_fps+1) * 0.001
            else:
                self.dt = self.clock.tick() * 0.001
            pg.display.set_caption(f'FPS: {round(self.clock.get_fps(), 2)}')


    def check_events(self):
        for event in pg.event.get():
            if event.type == pg.QUIT or (event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE):
                pg.quit()
                sys.exit()

    def get_time(self):
        self.time = pg.time.get_ticks() * 0.001

if __name__ == '__main__':
    app = App()
    app.run()
