"""Draw the Missile Command pictures in three looks: classic (arcade), day and night.

Usage: python make_sprites.py <images folder>
"""
import os, sys, math, random
os.environ["SDL_VIDEODRIVER"] = "dummy"
import pygame

OUT = sys.argv[1] if len(sys.argv) > 1 else "images"
os.makedirs(OUT, exist_ok=True)
pygame.init()
WIDTH, HEIGHT, GROUND = 800, 600, 550


def save(s, name):
    pygame.image.save(s, os.path.join(OUT, name + ".png"))


def art(rows, palette, scale=2):
    w = len(rows[0])
    for r in rows:
        assert len(r) == w, (len(r), w, r)
    s = pygame.Surface((w, len(rows)), pygame.SRCALPHA)
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != ".":
                s.set_at((x, y), palette[ch])
    return pygame.transform.scale(s, (w * scale, len(rows) * scale))


# ---------- classic: arcade-style pixel art ----------
CITY = [
    "........................",
    "....c...........c.......",
    "...ccc..........c.......",
    "...ccc....c....ccc......",
    "...ccc...ccc...ccc...c..",
    ".c.ccc...ccc..cccc..ccc.",
    "cccccc.c.cccc.cccc..ccc.",
    "ccbccccccbcccccbccccbccc",
    "cbbbccbccbbbccbbbccbbbcc",
    "bbbbbbbbbbbbbbbbbbbbbbbb",
    "bbbbbbbbbbbbbbbbbbbbbbbb",
    "bbbbbbbbbbbbbbbbbbbbbbbb",
]
save(art(CITY, {"c": (0, 230, 255), "b": (40, 70, 255)}), "city")

RUIN = [
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
    "..........r.............",
    "....r....rr.....r.......",
    "...rrr..rrrr...rrr..r...",
    ".rrrrrr.rrrrr.rrrrrrrr..",
    "rrrrrrrrrrrrrrrrrrrrrrrr",
    "rrrrrrrrrrrrrrrrrrrrrrrr",
]
save(art(RUIN, {"r": (200, 40, 40)}), "ruin")

BASE = [
    "..........yyyyyyyyyyyy..........",
    ".........yyyyyyyyyyyyyy.........",
    "........yyyyyyyyyyyyyyyy........",
    ".......yyyyyyyyyyyyyyyyyy.......",
    "......yyyyyyyyyyyyyyyyyyyy......",
    ".....yyyyyyyyyyyyyyyyyyyyyy.....",
    "....yyyyyyyyyyyyyyyyyyyyyyyy....",
    "...yyyyyyyyyyyyyyyyyyyyyyyyyy...",
    "..yyyyyyyyyyyyyyyyyyyyyyyyyyyy..",
    ".yyyyyyyyyyyyyyyyyyyyyyyyyyyyyy.",
    "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy",
    "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy",
    "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy",
    "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy",
    "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy",
    "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy",
]
save(art(BASE, {"y": (230, 200, 0)}), "base")


# ---------- modern: day and night ----------
def building_city(night):
    s = pygame.Surface((48, 24), pygame.SRCALPHA)
    rnd = random.Random(4)
    blocks = [(1, 10, 9, 14), (11, 2, 8, 22), (20, 8, 10, 16), (31, 4, 7, 20), (39, 12, 8, 12)]
    for i, (x, y, w, h) in enumerate(blocks):
        if night:
            wall = [(45, 50, 80), (35, 40, 65), (55, 55, 85)][i % 3]
        else:
            wall = [(120, 150, 190), (90, 120, 170), (170, 175, 190)][i % 3]
        pygame.draw.rect(s, wall, (x, y, w, h))
        edge = tuple(min(255, c + 30) for c in wall)
        pygame.draw.rect(s, edge, (x, y, w, 1))
        for wy in range(y + 2, y + h - 1, 3):
            for wx in range(x + 1, x + w - 1, 2):
                if night:
                    lit = rnd.random() < 0.55
                    colour = (255, 220, 110) if lit else (30, 30, 50)
                else:
                    colour = (200, 230, 255) if rnd.random() < 0.7 else (70, 90, 130)
                s.fill(colour, (wx, wy, 1, 1))
    # roof details
    pygame.draw.line(s, (200, 60, 60) if night else (80, 80, 90), (15, 2), (15, 0))
    if night:
        s.fill((255, 60, 60), (15, 0, 1, 1))
    return pygame.transform.scale(s, (48, 24))


def ruin_modern(night):
    s = pygame.Surface((48, 24), pygame.SRCALPHA)
    rnd = random.Random(7)
    base = (70, 65, 70) if night else (120, 110, 105)
    dark = (40, 38, 45) if night else (80, 72, 70)
    pygame.draw.polygon(s, dark, [(0, 24), (6, 17), (12, 19), (18, 13), (23, 16), (30, 12), (36, 17), (42, 15), (48, 20), (48, 24)])
    pygame.draw.polygon(s, base, [(0, 24), (5, 20), (12, 21), (18, 16), (25, 19), (31, 15), (37, 19), (44, 18), (48, 22), (48, 24)])
    for _ in range(14):
        x, y = rnd.randint(2, 45), rnd.randint(17, 22)
        s.fill((255, 120, 40) if night and rnd.random() < 0.4 else dark, (x, y, 2, 1))
    pygame.draw.line(s, dark, (18, 13), (16, 6), 2)
    pygame.draw.line(s, dark, (30, 12), (33, 8), 2)
    return s


def base_modern(night):
    s = pygame.Surface((64, 32), pygame.SRCALPHA)
    concrete = (75, 80, 90) if night else (150, 155, 160)
    light = (100, 105, 115) if night else (190, 195, 200)
    green = (35, 70, 45) if night else (80, 140, 70)
    pygame.draw.polygon(s, green, [(0, 32), (10, 18), (54, 18), (64, 32)])
    pygame.draw.rect(s, concrete, (14, 10, 36, 14), border_radius=3)
    pygame.draw.rect(s, light, (14, 10, 36, 3), border_top_left_radius=3, border_top_right_radius=3)
    pygame.draw.rect(s, (40, 40, 45), (26, 2, 12, 10), border_radius=2)
    pygame.draw.rect(s, (230, 60, 50) if night else (200, 50, 40), (30, 0, 4, 4))
    for x in (18, 42):
        s.fill((255, 210, 90) if night else (60, 70, 90), (x, 15, 4, 3))
    return s


def background(night):
    s = pygame.Surface((WIDTH, HEIGHT))
    top = (10, 15, 45) if night else (70, 140, 215)
    bottom = (40, 50, 100) if night else (190, 225, 250)
    for y in range(GROUND):
        t = y / GROUND
        s.fill(tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)), (0, y, WIDTH, 1))
    rnd = random.Random(3)
    if night:
        for _ in range(140):
            x, y = rnd.randint(0, WIDTH), rnd.randint(0, 420)
            b = rnd.randint(150, 255)
            s.fill((b, b, b), (x, y, 2 if rnd.random() < 0.2 else 1, 2 if rnd.random() < 0.2 else 1))
        pygame.draw.circle(s, (245, 240, 210), (660, 90), 34)
        pygame.draw.circle(s, (220, 215, 190), (650, 80), 7)
        pygame.draw.circle(s, (225, 220, 195), (672, 104), 5)
    else:
        for r, a in ((70, 40), (52, 70)):
            glow = pygame.Surface((2 * r, 2 * r), pygame.SRCALPHA)
            pygame.draw.circle(glow, (255, 250, 200, a), (r, r), r)
            s.blit(glow, (660 - r, 90 - r))
        pygame.draw.circle(s, (255, 240, 150), (660, 90), 36)
        for cx, cy, w in ((150, 110, 1.0), (420, 70, 0.8), (520, 170, 0.6)):
            for dx, dy, r in ((0, 0, 22), (24, -8, 26), (50, 0, 20), (26, 8, 20)):
                pygame.draw.circle(s, (255, 255, 255), (int(cx + dx * w), int(cy + dy * w)), int(r * w))
    # distant hills
    hills = (25, 45, 55) if night else (120, 175, 120)
    pts = [(0, GROUND)]
    for x in range(0, WIDTH + 1, 10):
        pts.append((x, GROUND - 40 - 25 * math.sin(x / 90) - 15 * math.sin(x / 37 + 1)))
    pts.append((WIDTH, GROUND))
    pygame.draw.polygon(s, hills, pts)
    # ground
    ground = (25, 55, 35) if night else (90, 160, 70)
    edge = (35, 75, 45) if night else (120, 190, 90)
    s.fill(ground, (0, GROUND, WIDTH, HEIGHT - GROUND))
    s.fill(edge, (0, GROUND, WIDTH, 4))
    return s


save(building_city(False), "day_city")
save(building_city(True), "night_city")
save(ruin_modern(False), "day_ruin")
save(ruin_modern(True), "night_ruin")
save(base_modern(False), "day_base")
save(base_modern(True), "night_base")
save(background(False), "day_background")
save(background(True), "night_background")
print("ok")
