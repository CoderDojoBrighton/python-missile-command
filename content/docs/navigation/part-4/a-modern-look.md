---
title: A Modern Look
weight: 2
---

# Part 4 - {{< param "title" >}}

Let's add a modern daytime look, with a blue sky, a sun, green hills, glass buildings and a concrete missile launcher. The pictures for it all start with `day_`, like `day_city` and `day_background`.

Each look needs its own colours for the writing, the crosshair and our missile trails. Red writing looks great on a black sky, but not so good on a blue one! We'll keep the colours for every look in a **dictionary**. A dictionary stores things by name, so `LOOKS["day"]["text"]` is the colour of the writing in the daytime look.

- Add these lines just under `BASE_X = 400`

```python
# ---------- The looks ----------
LOOKS = {
    "classic": {"text": "red", "ink": "white", "trail": "blue"},
    "day": {"text": (20, 40, 90), "ink": (20, 40, 90), "trail": "white"},
}
look = "classic"
```

`look` remembers which look we're using. `(20, 40, 90)` is a dark navy blue: colours can be names or a mix of **red, green and blue**, each from 0 to 255.

Now we need two helper functions. They work out which picture to draw for the look we're using.

- Add these functions just above `class Missile:`

```python
def pic(name):
    if look == "classic":
        return name
    return look + "_" + name


def draw_actor(actor):
    screen.blit(pic(actor.image), actor.topleft)
```

- `pic` gives the name of the right picture. In the classic look, `pic("city")` gives `"city"`. In the daytime look, it gives `"day_city"`.
- `draw_actor` draws an Actor using the right picture. `screen.blit` draws a picture with its top-left corner at that spot.

The clever thing is that the rest of the game doesn't change. Every city is still called `"city"` in the code. `draw_actor` just swaps in the right picture when it draws it. Every picture is the same size in every look, so they all fit in the same place.

Modern explosions should glow orange instead of flashing.

- Change the `draw` part of your `Explosion` class, so it looks like this:

```python
    def draw(self):
        if look == "classic":
            colour = random.choice(["white", "yellow", "orange", "red"])
            screen.draw.filled_circle((self.x, self.y), self.radius, colour)
        else:
            screen.draw.filled_circle((self.x, self.y), self.radius, (255, 120, 30))
            screen.draw.filled_circle((self.x, self.y), int(self.radius * 0.6), (255, 220, 120))
```

The modern explosion is an orange circle with a smaller, paler circle in the middle, so it looks like it's glowing. `int()` turns `self.radius * 0.6` into a whole number.

Now change the main `draw` function to use the looks.

- Replace your whole `draw` function with this one:

```python
def draw():
    if look == "classic":
        screen.fill("black")
        screen.draw.filled_rect(Rect(0, GROUND, WIDTH, HEIGHT - GROUND), "yellow")
    else:
        screen.blit(look + "_background", (0, 0))
    colours = LOOKS[look]
    for ruin in ruins:
        draw_actor(ruin)
    for city in cities:
        draw_actor(city)
    draw_actor(base)
    for missile in my_missiles:
        missile.draw()
        tx, ty = missile.target
        screen.draw.line((tx - 5, ty - 5), (tx + 5, ty + 5), colours["ink"])
        screen.draw.line((tx - 5, ty + 5), (tx + 5, ty - 5), colours["ink"])
    for missile in enemy_missiles:
        missile.draw()
    for explosion in explosions:
        explosion.draw()
    x, y = crosshair
    screen.draw.line((x - 10, y), (x + 10, y), colours["ink"])
    screen.draw.line((x, y - 10), (x, y + 10), colours["ink"])
    screen.draw.text("SCORE " + str(score), (10, 10), color=colours["text"], fontsize=32)
    screen.draw.text("WAVE " + str(wave), (350, 10), color=colours["text"], fontsize=32)
    screen.draw.text("MISSILES " + str(ammo), (620, 10), color=colours["text"], fontsize=32)
    screen.draw.text("G: change look", (10, 40), color=colours["text"], fontsize=20)
    if game_over:
        screen.draw.text("THE END", center=(400, 260), color=colours["text"], fontsize=100)
        screen.draw.text("Press SPACE to play again", center=(400, 330), color=colours["text"], fontsize=36)
    elif banner > 0:
        screen.draw.text("WAVE " + str(wave), center=(400, 250), color=colours["text"], fontsize=80)
        screen.draw.text("DEFEND CITIES", center=(400, 310), color=colours["text"], fontsize=40)
```

- The modern looks draw a whole background picture, with the sky, the hills and the ground.
- `colours = LOOKS[look]` picks out the colours for the look we're using, so `colours["ink"]` is the colour for the crosshair and the X marks.
- The ruins, cities and base use `draw_actor` instead of `.draw()`.
- There's a new line telling the player about the G key.

Our missiles' trails should use the colour for the look, too.

- In your `on_mouse_down` function, change the line that fires a missile to:

```python
        my_missiles.append(Missile((BASE_X, GROUND - 30), pos, 8, LOOKS[look]["trail"]))
```

Finally, the G key. It should change to the next look, and after the last look go back to the first one.

- Change the start of your `on_key_down` function, so it looks like this:

```python
def on_key_down(key):
    global score, ammo, wave, enemies_left, banner, game_over, look
    if key == keys.G:
        names = list(LOOKS)
        look = names[(names.index(look) + 1) % len(names)]
```

Leave the rest of the function as it is.

- `list(LOOKS)` makes a list of the looks' names: `["classic", "day"]`.
- `names.index(look)` finds where the current look is in that list. `+ 1` moves on to the next one.
- `% len(names)` is the remainder after dividing by the number of looks. It makes the number go back to 0 after the last look, so the looks go round and round.

- Press **Play** and press **G**.

<img src="/python-missile-command/part-4/day.webp" alt="The daytime look" style="width:400px;"/>
