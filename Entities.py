from VectorMath import *

class Circle(object):
    def __init__(self, x, y, r, color, vel=VectorZero()):
        self.radius = r
        self.movable = True
        self.position_current = Vector2D(x, y)
        self.position_old = self.position_current - vel
        self.acceleration = VectorZero()
        self.color = color

    def updatePosition(self, DeltaTime):
        if self.movable:
            velocity = self.position_current - self.position_old
            self.position_old = self.position_current
            self.move(self.position_current + velocity + self.acceleration * DeltaTime * DeltaTime)
            self.acceleration = VectorZero()

    def accelerate(self, acc):
        self.acceleration += acc

    def draw(self, py, win):
        py.draw.circle(win, self.color, self.position_current.get(), self.radius)

    def move(self, vector):
        if self.movable:
            self.position_current = vector

class Link(object):
    def __init__(self, obj1, obj2, target_dist, draw_lines):
        self.obj1 = obj1
        self.obj2 = obj2
        self.target_dist = target_dist
        self.draw_lines = draw_lines

    def apply(self, dt):
        axis = self.obj1.position_current - self.obj2.position_current
        dist = abs(axis)
        n = axis / dist
        delta = self.target_dist - dist
        if self.obj1.movable:
            self.obj1.position_current += 0.5 * delta * n
        if self.obj2.movable:
            self.obj2.position_current -= 0.5 * delta * n

    def draw(self, py, win):
        if self.draw_lines:
            py.draw.line(win, (255, 255, 255), (self.obj1.position_current.x, self.obj1.position_current.y), (self.obj2.position_current.x, self.obj2.position_current.y), 2)
