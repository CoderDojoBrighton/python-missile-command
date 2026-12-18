---
title: Getting Started
weight: 1
---

# Part 1 - {{< param "title" >}}

## Getting the pictures and sounds

- Download [missile-command-assets.zip](/python-missile-command/missile-command-assets.zip) and unzip it. Inside are two folders, `images` and `sounds`.
- In Mu, click the **Images** button. This opens Mu's `images` folder. Copy all the pictures into it.
- Click the **Sounds** button and copy the sounds into Mu's `sounds` folder. You won't need them until Part 4.

The pictures come in three looks. We'll use the classic ones until Part 4.

| | City | Ruin | Base |
| --- | --- | --- | --- |
| Classic | <img src="/python-missile-command/images/city.png" alt="classic city"/> | <img src="/python-missile-command/images/ruin.png" alt="classic ruin"/> | <img src="/python-missile-command/images/base.png" alt="classic base"/> |
| Day | <img src="/python-missile-command/images/day_city.png" alt="day city"/> | <img src="/python-missile-command/images/day_ruin.png" alt="day ruin"/> | <img src="/python-missile-command/images/day_base.png" alt="day base"/> |
| Night | <img src="/python-missile-command/images/night_city.png" alt="night city"/> | <img src="/python-missile-command/images/night_ruin.png" alt="night ruin"/> | <img src="/python-missile-command/images/night_base.png" alt="night base"/> |

## Setting the scene

- Press the **New** button in Mu to open a new file and enter the following lines:

```python
WIDTH = 800
HEIGHT = 600
TITLE = "Missile Command"
GROUND = 550
BASE_X = 400


def draw():
    screen.fill("black")
    screen.draw.filled_rect(Rect(0, GROUND, WIDTH, HEIGHT - GROUND), "yellow")
```

- Press **Save** and save the file as missile.py
- Press **Play** to see what this code does.

<img src="/python-missile-command/part-1/ground.webp" alt="A black sky and yellow ground" style="width:400px;"/>

You should see a black sky with yellow ground at the bottom, just like the arcade game.

Pygame Zero measures the screen in pixels. `x` counts from the left edge, and `y` counts **down** from the top. So the top-left corner is `(0, 0)` and the bottom-right is `(800, 600)`. Going down the screen means `y` gets bigger, which surprises most people.

- `WIDTH` and `HEIGHT` set the size of the window, and `TITLE` is the name shown at the top of it. Pygame Zero looks for these names.
- `GROUND` is how far down the ground starts. `BASE_X` is where our missile base will sit, halfway across.
- `draw` is a special function. Pygame Zero calls it about 60 times a second, and each time it paints the whole picture from scratch.
- A `Rect` is a rectangle: `Rect(left, top, width, height)`. The ground starts at `GROUND`, goes all the way across, and is `HEIGHT - GROUND` (50 pixels) tall.

- Press the **Stop** button to end your program. You have to do this even if you closed the new window.

*Can you change `"yellow"` to another colour, like `"green"` or `"orange"`?*

- Put it back to `"yellow"` when you've finished.
