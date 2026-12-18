---
title: Hits and Misses
weight: 4
---

# Part 2 - {{< param "title" >}}

Now it becomes a real game. Your explosions will destroy enemy missiles, and enemy missiles that get through will destroy your cities, leaving ruins behind.

First, how do we know if a missile is inside an explosion? A point is inside a circle if its distance from the middle is less than the radius.

- Add this to your `Explosion` class, just above its `def draw(self):` line, indented the same as the other `def`s:

```python
    def touches(self, x, y):
        return math.hypot(x - self.x, y - self.y) < self.radius
```

Now let's shoot them down.

- Add these lines to the end of your `update` function. They check every enemy missile against every explosion.

```python
    for missile in enemy_missiles[:]:
        for explosion in explosions:
            if explosion.touches(missile.x, missile.y):
                enemy_missiles.remove(missile)
                explosions.append(Explosion(missile.x, missile.y))
                break
```

A destroyed enemy missile makes its own explosion, which can take out other missiles nearby. That **chain reaction** is the best part of Missile Command! `break` stops checking that missile once it has been hit, so we never try to remove it twice.

Next, cities that get hit should be destroyed. We'll keep a list of ruins to draw where they were.

- Add this line just under `enemy_missiles = []`

```python
ruins = []
```

- In your `update` function, find the enemy missile loop with `missile.move()` in it (the first of the two enemy missile loops). Change it so it looks like this:

```python
    for missile in enemy_missiles[:]:
        missile.move()
        if missile.arrived():
            enemy_missiles.remove(missile)
            explosions.append(Explosion(missile.x, missile.y))
            for city in cities[:]:
                if city.collidepoint(missile.x, missile.y):
                    cities.remove(city)
                    ruin = Actor("ruin")
                    ruin.pos = city.pos
                    ruins.append(ruin)
```

`collidepoint` asks an Actor whether a point is inside its picture. Enemy missiles aim 10 pixels above the ground, which is inside the city, so a missile that lands on a city knocks it off the list. Then we make a ruin in the same place.

- In your `draw` function, draw the ruins just before the cities:

```python
    for ruin in ruins:
        ruin.draw()
    for city in cities:
        city.draw()
```

- Press **Play**. Shoot slightly ahead of the falling missiles, so your explosion is waiting for them. Let a few through and watch your cities fall.

<img src="/python-missile-command/part-2/hits.webp" alt="Ruined cities" style="width:400px;"/>

*Can you save all six cities for a whole minute?*
