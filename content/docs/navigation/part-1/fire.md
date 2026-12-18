---
title: Fire!
weight: 4
---

# Part 1 - {{< param "title" >}}

When you click, a missile should fly from the top of the base to where you clicked, leaving a trail behind it.

We'll have lots of missiles, ours and the enemy's, and they all behave the same way. They start somewhere, fly in a straight line to a target, and draw a trail. So we'll write one **class**. A class is a recipe for making things. Once we have the recipe, we can make as many missiles as we like.

We'll need some maths to work out how far a missile has to fly.

- Add this line at the very top of your file:

```python
import math
```

- Add this line just under `crosshair = (400, 300)`

```python
my_missiles = []
```

- Add this class just above `def draw():`

```python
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
```

That's quite a lot, so let's go through it.

- `__init__` runs when a new missile is made. It remembers where the missile started, where it's going, and its colour. `self` means "this missile", so each missile has its own `self.x` and `self.y`.
- `math.hypot` works out how long the straight line from the start to the target is. (Grown-ups: this is Pythagoras.)
- Dividing the distance by the speed tells us how many steps the journey takes. `dx` and `dy` are how far to move across and up or down on each step.
- `move` takes one step. `arrived` answers `True` when there are no steps left.
- `draw` draws the trail from the start to where the missile is now, with a white dot at the tip.

Now we need to fire one when you click, and move it.

- Add these functions to the end of your file:

```python
def on_mouse_down(pos):
    if pos[1] < GROUND - 40:
        my_missiles.append(Missile((BASE_X, GROUND - 30), pos, 8, "blue"))


def update():
    for missile in my_missiles[:]:
        missile.move()
        if missile.arrived():
            my_missiles.remove(missile)
```

- Pygame Zero calls `on_mouse_down` when you click. `pos[1]` is the `y` of the click. The `if` stops you firing at the ground, the cities or the base.
- `Missile((BASE_X, GROUND - 30), pos, 8, "blue")` makes a new missile, starting at the top of the base, flying to where you clicked, at a speed of 8 pixels a step, with a blue trail.
- `update` is another special function. Pygame Zero calls it 60 times a second, just before `draw`, so it's where things move.
- `my_missiles[:]` makes a copy of the list to loop over. We need that because we remove missiles while we're looping, and Python gets muddled if you change a list while walking through it.

Finally, draw the missiles. The arcade game also shows a little X where each missile is heading.

- In your `draw` function, add these lines just under `base.draw()`:

```python
    for missile in my_missiles:
        missile.draw()
        tx, ty = missile.target
        screen.draw.line((tx - 5, ty - 5), (tx + 5, ty + 5), "white")
        screen.draw.line((tx - 5, ty + 5), (tx + 5, ty - 5), "white")
```

- Press **Play** and click around the sky.

<img src="/python-missile-command/part-1/fire.webp" alt="Missiles flying to their targets" style="width:400px;"/>

Missiles fly from the top of the base to wherever you clicked, then disappear.

*Can you change the speed `8` to `2` or `20`? Which feels best?*

- Put it back to `8` when you've finished.
