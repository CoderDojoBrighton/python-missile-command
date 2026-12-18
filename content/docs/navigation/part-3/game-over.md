---
title: Game Over
weight: 4
---

# Part 3 - {{< param "title" >}}

When every city has been destroyed, the game is over. The arcade game says "THE END". Then you can press SPACE to play again.

- Add this line just under `banner = 120` near the top of your file (the one with no spaces in front of it, not the one inside `next_wave`)

```python
game_over = False
```

- Change the start of your `update` function, so everything freezes when the game is over:

```python
def update():
    global score, banner, game_over
    if game_over:
        return
```

`return` leaves the function straight away, so nothing moves.

- Change the lines at the end of your `update` function that start the next wave, so they look like this:

```python
    if len(cities) == 0:
        game_over = True
    elif enemies_left == 0 and len(enemy_missiles) == 0 and len(explosions) == 0:
        next_wave()
```

You shouldn't be able to fire when the game is over.

- Change the start of your `on_mouse_down` function, so it looks like this:

```python
def on_mouse_down(pos):
    global ammo
    if game_over:
        return
```

- In your `draw` function, change the `if banner > 0:` part so the game over message comes first, like this:

```python
    if game_over:
        screen.draw.text("THE END", center=(400, 260), color="red", fontsize=100)
        screen.draw.text("Press SPACE to play again", center=(400, 330), color="red", fontsize=36)
    elif banner > 0:
        screen.draw.text("WAVE " + str(wave), center=(400, 250), color="red", fontsize=80)
        screen.draw.text("DEFEND CITIES", center=(400, 310), color="red", fontsize=40)
```

Finally, playing again. Everything needs to go back to how it was at the start, with six new cities.

- Add this function to the end of your file:

```python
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

`clear()` empties a list. The `for` loop at the end builds six new cities, just like at the top of the file.

- Press **Play**. Let all your cities be destroyed, then press SPACE.

<img src="/python-missile-command/part-3/the_end.webp" alt="THE END" style="width:400px;"/>

You now have the whole arcade game!

*Can you keep a `high_score` and show it at the top of the screen?*
