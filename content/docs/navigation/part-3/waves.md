---
title: Waves
weight: 3
---

# Part 3 - {{< param "title" >}}

The arcade game comes in **waves**. Each wave sends a fixed number of enemy missiles. When the wave is over you get a bonus, fresh missiles, and the next wave is a bit harder. Each wave starts with a message for a couple of seconds.

- Add these lines just under `ammo = 30`

```python
wave = 1
enemies_left = 10
banner = 120
```

- `enemies_left` is how many enemy missiles this wave still has to send.
- `banner` counts down the frames that the "WAVE" message shows for. 120 frames is 2 seconds.

Enemies should get faster each wave, and stop when the wave has sent them all.

- Change your `launch_enemy` function, so it looks like this:

```python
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
```

On wave 1 the speed is `0.5 + 1 * 0.25`, which is 0.75. On wave 2 it's 1, on wave 3 it's 1.25, and so on.

- Add this function just above `def update():`. It starts the next wave and gives a bonus: 100 points for every city still standing, and 5 for every missile you didn't need.

```python
def next_wave():
    global wave, ammo, enemies_left, score, banner
    score = score + len(cities) * 100 + ammo * 5
    wave = wave + 1
    ammo = 30
    enemies_left = 10 + wave * 2
    banner = 120
```

`len(cities)` is how many cities are left in the list. Wave 1 has 10 enemy missiles, wave 2 has 14, wave 3 has 16, and so on.

Now change `update`. While the banner is showing, it counts down and no enemies are launched.

- Add `banner` to the `global` line at the top of your `update` function:

```python
    global score, banner
```

- Find the two lines that launch enemies, and change them to these four lines:

```python
    if banner > 0:
        banner = banner - 1
    elif enemies_left > 0 and random.randint(1, 60) == 1:
        launch_enemy()
```

- Add these lines to the end of your `update` function:

```python
    if enemies_left == 0 and len(enemy_missiles) == 0 and len(explosions) == 0:
        next_wave()
```

A wave is over when there are no enemies left to launch, none are still falling and every explosion has faded.

- In your `draw` function, add the `WAVE` line between the score and missiles lines, and add the banner lines at the end, so the end of the function looks like this:

```python
    screen.draw.text("SCORE " + str(score), (10, 10), color="red", fontsize=32)
    screen.draw.text("WAVE " + str(wave), (350, 10), color="red", fontsize=32)
    screen.draw.text("MISSILES " + str(ammo), (620, 10), color="red", fontsize=32)
    if banner > 0:
        screen.draw.text("WAVE " + str(wave), center=(400, 250), color="red", fontsize=80)
        screen.draw.text("DEFEND CITIES", center=(400, 310), color="red", fontsize=40)
```

- Press **Play** and see how many waves you can survive.

<img src="/python-missile-command/part-3/banner.webp" alt="The WAVE 1 banner" style="width:400px;"/>

*Each wave after the first adds 2 more missiles and makes them a little faster. Is that too hard or too easy? Change `wave * 2` and `wave * 0.25` to tune it.*
