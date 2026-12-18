---
title: Starting Point
weight: 1
---

# Part 3 - {{< param "title" >}}

At this point your code should look like this:

```python
import math
import random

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
explosions = []
enemy_missiles = []
ruins = []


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


class Explosion:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 1
        self.growing = True

    def update(self):
        if self.growing:
            self.radius = self.radius + 1
            if self.radius >= 40:
                self.growing = False
        else:
            self.radius = self.radius - 1

    def finished(self):
        return self.radius <= 0

    def touches(self, x, y):
        return math.hypot(x - self.x, y - self.y) < self.radius

    def draw(self):
        colour = random.choice(["white", "yellow", "orange", "red"])
        screen.draw.filled_circle((self.x, self.y), self.radius, colour)


def draw():
    screen.fill("black")
    screen.draw.filled_rect(Rect(0, GROUND, WIDTH, HEIGHT - GROUND), "yellow")
    for ruin in ruins:
        ruin.draw()
    for city in cities:
        city.draw()
    base.draw()
    for missile in my_missiles:
        missile.draw()
        tx, ty = missile.target
        screen.draw.line((tx - 5, ty - 5), (tx + 5, ty + 5), "white")
        screen.draw.line((tx - 5, ty + 5), (tx + 5, ty - 5), "white")
    for missile in enemy_missiles:
        missile.draw()
    for explosion in explosions:
        explosion.draw()
    x, y = crosshair
    screen.draw.line((x - 10, y), (x + 10, y), "white")
    screen.draw.line((x, y - 10), (x, y + 10), "white")


def on_mouse_move(pos):
    global crosshair
    crosshair = pos


def on_mouse_down(pos):
    if pos[1] < GROUND - 40:
        my_missiles.append(Missile((BASE_X, GROUND - 30), pos, 8, "blue"))


def launch_enemy():
    start = (random.randint(0, WIDTH), 0)
    targets = [(BASE_X, GROUND - 30)]
    for city in cities:
        targets.append((city.x, GROUND - 10))
    target = random.choice(targets)
    enemy_missiles.append(Missile(start, target, 1, "red"))


def update():
    for missile in my_missiles[:]:
        missile.move()
        if missile.arrived():
            my_missiles.remove(missile)
            explosions.append(Explosion(missile.x, missile.y))

    for explosion in explosions[:]:
        explosion.update()
        if explosion.finished():
            explosions.remove(explosion)

    if random.randint(1, 60) == 1:
        launch_enemy()

    for missile in enemy_missiles[:]:
        missile.move()
        if missile.arrived():
            enemy_missiles.remove(missile)
            explosions.append(Explosion(missile.x, missile.y))
            for city in cities[:]:
                if city.collidepoint(missile.x, missile.y):
                    cities.remove(city)
                    ruin = Actor("ruin")
                    ruin.pos = city.pos
                    ruins.append(ruin)

    for missile in enemy_missiles[:]:
        for explosion in explosions:
            if explosion.touches(missile.x, missile.y):
                enemy_missiles.remove(missile)
                explosions.append(Explosion(missile.x, missile.y))
                break
```
