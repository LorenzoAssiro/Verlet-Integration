from Entities import *

object_array = []
link_array = []

rgb_rainbow_gradient = ((255, 30, 0), (255, 60, 0), (255, 90, 0), (255, 120, 0), (255, 150, 0), (255, 171, 0), (255, 192, 0), (255, 213, 0), (255, 234, 0), (255, 255, 0), (204, 255, 0), (153, 255, 0), (102, 255, 0), (51, 255, 0), (0, 255, 0), (0, 255, 51), (0, 255, 102), (0, 255, 153), (0, 255, 204), (0, 255, 255), (0, 204, 255), (0, 153, 255), (0, 102, 255), (0, 51, 255), (0, 0, 255), (32.6, 8.8, 243.2), (65.2, 17.6, 231.4), (97.8, 26.4, 219.6), (130.4, 35.2, 207.8), (163, 44, 196), (181.4, 35.2, 156.8), (199.8, 26.4, 117.6), (218.2, 17.6, 78.4), (236.6, 8.8, 39.2), (255, 0, 0))

class Solver:
    def __init__(self):
        self.gravity = Vector2D(0, 9.8)

    def update(self, DeltaTime):
        self.applyCostraint()
        self.applyGravity(DeltaTime)
        self.applylinks(DeltaTime)
        self.solveCollisions()
        self.updatePosition(DeltaTime)

    def applylinks(self, dt):
        for link in link_array:
            link.apply(dt)

    def updatePosition(self, DeltaTime):
        for ball in object_array:
            ball.updatePosition(DeltaTime)
            if ball.position_current.x >= 1110 or ball.position_current.x <= -30 or ball.position_current.y >= 900:
                object_array.pop(object_array.index(ball))

    def applyGravity(self, dt):
        for ball in object_array:
            if ball.movable:
                ball.accelerate(self.gravity / dt)

    def applyCostraint(self):
        position = Vector2D(540, 360)
        radius = 330
        for ball in object_array:
            if ball.movable:
                dist = position.distance_to(ball.position_current)

                if dist > radius - ball.radius:
                    n = (ball.position_current - position) / dist
                    ball.position_current = position + n * (radius - ball.radius)

    def solveCollisions(self):
        for i in range(len(object_array)):
            obj1 = object_array[i]
            for j in range(i + 1, len(object_array)):
                obj2 = object_array[j]
                collision_axis = obj1.position_current - obj2.position_current
                dist = abs(collision_axis)
                if dist < obj1.radius + obj2.radius:
                    n = collision_axis / dist
                    delta = obj1.radius + obj2.radius - dist
                    if obj1.movable:
                        obj1.position_current += 0.5 * delta * n
                    if obj2.movable:
                        obj2.position_current -= 0.5 * delta * n



def create_link(start, end, point_number, r, anchored, draw_line):
    for i in range(point_number):
        if i == 0:
            object_array.append(Circle(start.x, start.y, r, (255, 255, 255)))
            object_array[len(object_array)-1].movable = False
        elif anchored and i == point_number - 1:
            object_array.append(Circle(end.x, end.y, r, (255, 255, 255)))
            object_array[len(object_array)-1].movable = False
        else:
            dist = end-start
            pos = start + dist/point_number * (i + 1)
            object_array.append(Circle(pos.x, pos.y, r, (255, 255, 255)))

    for i in range(0, point_number):
        obj1_index = len(object_array) - (point_number - i)

        obj2_index = obj1_index + 1
        try:
            link_array.append(Link(object_array[obj1_index], object_array[obj2_index], abs((end - start) / point_number), draw_line))
        except:
            pass
