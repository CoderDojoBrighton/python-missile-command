---
title: Sounds
weight: 4
---

# Part 4 - {{< param "title" >}}

Finally, let's add a whoosh when you fire and a boom for every explosion. Check that `launch.wav` and `boom.wav` are in Mu's `sounds` folder (click the **Sounds** button to open it). You can also download them here: [launch.wav](/python-missile-command/sounds/launch.wav) and [boom.wav](/python-missile-command/sounds/boom.wav).

`sounds.boom.play()` plays the sound `sounds/boom.wav`. Sound names must be lowercase, with no spaces.

- In your `on_mouse_down` function, add `sounds.launch.play()` just under `ammo = ammo - 1`:

```python
        ammo = ammo - 1
        sounds.launch.play()
```

Explosions are made in lots of different places: when our missiles land, when enemy missiles land, and when enemy missiles are shot down. Rather than adding a line to all of them, we can put it in the `Explosion` recipe. Then every new explosion goes boom by itself!

- In your `Explosion` class, add `sounds.boom.play()` to the end of `__init__`, so it looks like this:

```python
class Explosion:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 1
        self.growing = True
        sounds.boom.play()
```

- Press **Play** and listen to a chain reaction!

*Can you make your own sound effects? Free websites like jsfxr let you make retro game sounds. Save them as `.wav` files in the `sounds` folder.*
