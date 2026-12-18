---
title: Boom!
weight: 2
---

# Part 2 - {{< param "title" >}}

Our missiles should explode where they land, in a flashing ball that grows and then shrinks away. Picking a random colour for every frame makes it flash, like the arcade game.

- Add this line just under `import math`

```python
import random
```

- Add this line just under `my_missiles = []`

```python
explosions = []
```

We need a second recipe, this time for explosions.

- Add this class just under your `Missile` class, above `def draw():`

```python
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

    def draw(self):
        colour = random.choice(["white", "yellow", "orange", "red"])
        screen.draw.filled_circle((self.x, self.y), self.radius, colour)
```

An explosion is a circle. The **radius** is how far it is from the middle of the circle to the edge. It starts at 1 and grows by 1 pixel every frame until it reaches 40, then it shrinks back to nothing. `random.choice` picks one colour from the list.

Now let's make our missiles explode when they arrive.

- In your `update` function, add a line just under `my_missiles.remove(missile)`, lined up with it:

```python
            my_missiles.remove(missile)
            explosions.append(Explosion(missile.x, missile.y))
```

- Add these lines to the end of your `update` function, so the explosions grow and shrink:

```python
    for explosion in explosions[:]:
        explosion.update()
        if explosion.finished():
            explosions.remove(explosion)
```

- In your `draw` function, draw the explosions just before the crosshair. Add these lines just above `x, y = crosshair`:

```python
    for explosion in explosions:
        explosion.draw()
```

- Press **Play** and click.

<img src="/python-missile-command/part-2/boom.webp" alt="Flashing explosions" style="width:400px;"/>

Each missile should end in a flashing ball.

*Can you change `40` to `80` for giant explosions? Change it back afterwards, or the game will be too easy!*
