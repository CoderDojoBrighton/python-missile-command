---
title: Aiming
weight: 3
---

# Part 1 - {{< param "title" >}}

You'll aim with the mouse, so we need a crosshair that follows it.

- Add this line just under `base.midbottom = (BASE_X, GROUND)`

```python
crosshair = (400, 300)
```

`crosshair` is a pair of numbers: the `x` and `y` of the crosshair. It starts in the middle of the screen.

- Add these lines to the end of your `draw` function. The crosshair is just two short lines that cross.

```python
    x, y = crosshair
    screen.draw.line((x - 10, y), (x + 10, y), "white")
    screen.draw.line((x, y - 10), (x, y + 10), "white")
```

`x, y = crosshair` splits the pair into its two numbers. The first line goes from 10 pixels left of the middle to 10 pixels right. The second goes from 10 pixels above to 10 pixels below.

Pygame Zero calls a special function called `on_mouse_move` whenever the mouse moves. `pos` is where the mouse is.

- Add this function to the end of your file:

```python
def on_mouse_move(pos):
    global crosshair
    crosshair = pos
```

`global` tells Python we want to change the `crosshair` at the top of the file, not make a new one inside the function. Forgetting `global` is the most common bug in this tutorial!

- Press **Play** and move the mouse over the window.

<img src="/python-missile-command/part-1/crosshair.webp" alt="The crosshair" style="width:400px;"/>

The crosshair should follow it.

*Can you make the crosshair bigger, or a different colour?*
