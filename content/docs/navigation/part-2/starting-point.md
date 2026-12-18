---
title: Starting Point
weight: 1
---

# Part 2 - {{< param "title" >}}

At this point your code should look like this:

```python
import math

WIDTH = 800
HEIGHT = 600
TITLE = "Missile Command"
GROUND = 550
BASE_X = 400

cities = []
for x in [100, 180, 260, 540, 620, 700]:
    city = Actor("city")
    city.midbottom = (x, GROUND)
    cities.append(city)

base = Actor("base")
base.midbottom = (BASE_X, GROUND)

crosshair = (400, 300)
my_missiles = []


class Missile:
    def __init__(self, start, target, speed, colour):
        self.start = start
        self.target = target
        self.colour = colour
        self.x = start[0]
        self.y = start[1]
        distance = math.hypot(target[0] - start[0], target[1] - start[1])
        self.steps_left = max(1, int(distance / speed))
        self.dx = (target[0] - start[0]) / self.steps_left
        self.dy = (target[1] - start[1]) / self.steps_left

    def move(self):
        self.x = self.x + self.dx
        self.y = self.y + self.dy
        self.steps_left = self.steps_left - 1

    def arrived(self):
        return self.steps_left <= 0

    def draw(self):
        screen.draw.line(self.start, (self.x, self.y), self.colour)
        screen.draw.filled_circle((self.x, self.y), 2, "white")


def draw():
    screen.fill("black")
    screen.draw.filled_rect(Rect(0, GROUND, WIDTH, HEIGHT - GROUND), "yellow")
    for city in cities:
        city.draw()
    base.draw()
    for missile in my_missiles:
        missile.draw()
        tx, ty = missile.target
        screen.draw.line((tx - 5, ty - 5), (tx + 5, ty + 5), "white")
        screen.draw.line((tx - 5, ty + 5), (tx + 5, ty - 5), "white")
    x, y = crosshair
    screen.draw.line((x - 10, y), (x + 10, y), "white")
    screen.draw.line((x, y - 10), (x, y + 10), "white")


def on_mouse_move(pos):
    global crosshair
    crosshair = pos


def on_mouse_down(pos):
    if pos[1] < GROUND - 40:
        my_missiles.append(Missile((BASE_X, GROUND - 30), pos, 8, "blue"))


def update():
    for missile in my_missiles[:]:
        missile.move()
        if missile.arrived():
            my_missiles.remove(missile)
```
