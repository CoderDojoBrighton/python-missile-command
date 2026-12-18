---
title: Score and Ammo
weight: 2
---

# Part 3 - {{< param "title" >}}

You'll score 25 points for every enemy missile you shoot down. But in the arcade game you can't fire for ever. You only have 30 missiles, so make every shot count!

- Add these lines just under `ruins = []`

```python
score = 0
ammo = 30
```

- In your `update` function, find the loop that shoots down enemy missiles. Add a line to score 25 points, just above `break`:

```python
                explosions.append(Explosion(missile.x, missile.y))
                score = score + 25
                break
```

`update` changes `score`, which lives at the top of the file, so it needs a `global` line.

- Add `global score` as the first line inside your `update` function:

```python
def update():
    global score
```

- Change your `on_mouse_down` function, so it stops you firing when you run out:

```python
def on_mouse_down(pos):
    global ammo
    if ammo > 0 and pos[1] < GROUND - 40:
        my_missiles.append(Missile((BASE_X, GROUND - 30), pos, 8, "blue"))
        ammo = ammo - 1
```

Now let's show them. In the arcade game, the writing is red.

- Add these lines to the end of your `draw` function:

```python
    screen.draw.text("SCORE " + str(score), (10, 10), color="red", fontsize=32)
    screen.draw.text("MISSILES " + str(ammo), (620, 10), color="red", fontsize=32)
```

`str()` turns a number into text, so it can be joined onto a word with `+`. Watch out: Pygame Zero uses the American spelling `color`, not `colour`. If you spell it the British way here, you'll get an error!

- Press **Play**

<img src="/python-missile-command/part-3/score.webp" alt="The score and missiles left" style="width:400px;"/>

The score goes up when you hit something, and the missile count goes down each time you fire. When you run out, you can't fire any more. We'll fix that with waves on the next page.
