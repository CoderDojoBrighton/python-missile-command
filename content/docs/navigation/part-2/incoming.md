---
title: Incoming!
weight: 3
---

# Part 2 - {{< param "title" >}}

Now for the enemy! Red enemy missiles will fall from random places at the top of the sky towards your cities and base. They can't do any damage yet. That comes on the next page.

The good news is that an enemy missile behaves exactly like ours. It starts somewhere, flies to a target and leaves a trail. So we can use the same `Missile` recipe, just with a different start, a slower speed and the colour red.

- Add this line just under `explosions = []`

```python
enemy_missiles = []
```

- Add this function just above `def update():`

```python
def launch_enemy():
    start = (random.randint(0, WIDTH), 0)
    targets = [(BASE_X, GROUND - 30)]
    for city in cities:
        targets.append((city.x, GROUND - 10))
    target = random.choice(targets)
    enemy_missiles.append(Missile(start, target, 1, "red"))
```

- `start` is a random spot along the top edge, where `y` is 0.
- `targets` is a list of places worth aiming at: the top of the base, plus the middle of every city that's still standing. `city.x` is the middle of the city, from left to right.
- `random.choice` picks one of them. The enemy speed is `1`, much slower than our `8`.

- Add these lines to the end of your `update` function, to launch enemies now and then, and move them:

```python
    if random.randint(1, 60) == 1:
        launch_enemy()

    for missile in enemy_missiles[:]:
        missile.move()
        if missile.arrived():
            enemy_missiles.remove(missile)
            explosions.append(Explosion(missile.x, missile.y))
```

`random.randint(1, 60)` picks a number from 1 to 60. It's only 1 about once every 60 frames, so on average one enemy missile appears every second.

- In your `draw` function, draw the enemy missiles just before the explosions, so the explosions cover them:

```python
    for missile in enemy_missiles:
        missile.draw()
    for explosion in explosions:
        explosion.draw()
```

- Press **Play**

<img src="/python-missile-command/part-2/incoming.webp" alt="Red enemy trails falling" style="width:400px;"/>

Red trails creep down the screen and explode when they reach a city or the base. Your missiles still pass straight through them for now.

*Can you change `60` to `20`? How many missiles can the screen hold?*

- Put it back to `60` when you've finished.
