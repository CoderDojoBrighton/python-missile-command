---
title: Starting Point
weight: 1
---

# Part 4 - {{< param "title" >}}

In this part we'll give the game a modern look, by day and by night. Pressing **G** will switch between the classic look, the daytime look and the night-time look. Then we'll add sounds.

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
score = 0
ammo = 30
wave = 1
enemies_left = 10
banner = 120
game_over = False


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
    screen.draw.text("SCORE " + str(score), (10, 10), color="red", fontsize=32)
    screen.draw.text("WAVE " + str(wave), (350, 10), color="red", fontsize=32)
    screen.draw.text("MISSILES " + str(ammo), (620, 10), color="red", fontsize=32)
    if game_over:
        screen.draw.text("THE END", center=(400, 260), color="red", fontsize=100)
        screen.draw.text("Press SPACE to play again", center=(400, 330), color="red", fontsize=36)
    elif banner > 0:
        screen.draw.text("WAVE " + str(wave), center=(400, 250), color="red", fontsize=80)
        screen.draw.text("DEFEND CITIES", center=(400, 310), color="red", fontsize=40)


def on_mouse_move(pos):
    global crosshair
    crosshair = pos


def on_mouse_down(pos):
    global ammo
    if game_over:
        return
    if ammo > 0 and pos[1] < GROUND - 40:
        my_missiles.append(Missile((BASE_X, GROUND - 30), pos, 8, "blue"))
        ammo = ammo - 1


def launch_enemy():
    global enemies_left
    start = (random.randint(0, WIDTH), 0)
    targets = [(BASE_X, GROUND - 30)]
    for city in cities:
        targets.append((city.x, GROUND - 10))
    target = random.choice(targets)
    speed = 0.5 + wave * 0.25
    enemy_missiles.append(Missile(start, target, speed, "red"))
    enemies_left = enemies_left - 1


def next_wave():
    global wave, ammo, enemies_left, score, banner
    score = score + len(cities) * 100 + ammo * 5
    wave = wave + 1
    ammo = 30
    enemies_left = 10 + wave * 2
    banner = 120


def update():
    global score, banner, game_over
    if game_over:
        return
    for missile in my_missiles[:]:
        missile.move()
        if missile.arrived():
            my_missiles.remove(missile)
            explosions.append(Explosion(missile.x, missile.y))

    for explosion in explosions[:]:
        explosion.update()
        if explosion.finished():
            explosions.remove(explosion)

    if banner > 0:
        banner = banner - 1
    elif enemies_left > 0 and random.randint(1, 60) == 1:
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
                score = score + 25
                break

    if len(cities) == 0:
        game_over = True
    elif enemies_left == 0 and len(enemy_missiles) == 0 and len(explosions) == 0:
        next_wave()


def on_key_down(key):
    global score, ammo, wave, enemies_left, banner, game_over
    if game_over and key == keys.SPACE:
        score = 0
        ammo = 30
        wave = 1
        enemies_left = 10
        banner = 120
        game_over = False
        my_missiles.clear()
        enemy_missiles.clear()
        explosions.clear()
        ruins.clear()
        for x in [100, 180, 260, 540, 620, 700]:
            city = Actor("city")
            city.midbottom = (x, GROUND)
            cities.append(city)
```
