---
title: Cities and a Base
weight: 2
---

# Part 1 - {{< param "title" >}}

We need six cities to protect, three on each side, and a missile base in the middle. In Pygame Zero, a picture that can be moved around is called an **Actor**.

- Add these lines just under `BASE_X = 400`

```python
cities = []
for x in [100, 180, 260, 540, 620, 700]:
    city = Actor("city")
    city.midbottom = (x, GROUND)
    cities.append(city)

base = Actor("base")
base.midbottom = (BASE_X, GROUND)
```

- `cities` is a **list**. A list can hold lots of things.
- The `for` loop goes through the six numbers. Each time round, `x` is the next number. We make a city Actor from the `city` picture and put it there.
- `midbottom` is the middle of the bottom edge of the picture. Setting it to `(x, GROUND)` stands the city on the ground.
- `cities.append(city)` adds the new city to the end of the list. Later we'll take cities out of the list when they're hit.

- Add these lines to the end of your `draw` function:

```python
    for city in cities:
        city.draw()
    base.draw()
```

- Press **Play**

<img src="/python-missile-command/part-1/cities.webp" alt="Six cities and a base" style="width:400px;"/>

You should see three cities on each side, and the base in the middle.

*Can you move a city by changing one of the numbers in the list? What happens if two cities overlap?*

- Put the numbers back when you've finished.
