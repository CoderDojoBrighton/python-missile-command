---
title: Night Time
weight: 3
---

# Part 4 - {{< param "title" >}}

Now for a night-time look, with a starry sky, the moon, and buildings with their lights on. The pictures for it all start with `night_`, like `night_city` and `night_background`.

Because of the way we built the looks on the last page, adding a new one is easy. We just need to add it to the `LOOKS` dictionary!

- Add a `"night"` line to your `LOOKS` dictionary, so it looks like this:

```python
LOOKS = {
    "classic": {"text": "red", "ink": "white", "trail": "blue"},
    "day": {"text": (20, 40, 90), "ink": (20, 40, 90), "trail": "white"},
    "night": {"text": (255, 220, 120), "ink": "white", "trail": "cyan"},
}
```

At night the writing is a warm yellow, the crosshair is white, and our missile trails are cyan, so they stand out against the dark sky.

- Press **Play** and press **G** twice.

<img src="/python-missile-command/part-4/night.webp" alt="The night-time look" style="width:400px;"/>

`pic("city")` now gives `"night_city"`, and `look + "_background"` gives `"night_background"`. The G key goes round all three looks, because `list(LOOKS)` now has three names in it.

*Can you make your own look? Draw a background 800 × 600 pixels, and pictures for the city, ruin and base the same size as the classic ones. Give them all the same start, like `space_`, and add a `"space"` line to `LOOKS`.*
