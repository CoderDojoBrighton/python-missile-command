# Python Missile Command

A step-by-step tutorial for building a copy of the 1980 arcade game Missile Command in Python using [Pygame Zero](https://pygame-zero.readthedocs.io/) and the [Mu editor](https://codewith.mu/).

Enemy missiles fall towards your six cities. Click to fire, and your missile explodes where you clicked, destroying any enemy missile it touches. Play with the classic arcade look, or press G to switch to a modern look by day or by night.

The tutorial is published at https://coderdojobrighton.github.io/python-missile-command

## What's in this repository

```text
python-missile-command/
├── code/missile_command.py  # The finished game (with all the Part 4 extras)
├── code/make_sprites.py     # Draws the pictures for all three looks
├── content/                 # The tutorial pages (Markdown, built with Hugo)
├── static/                  # Screenshots, the game's pictures and sounds, and the favicon
├── themes/hugo-book/        # The Hugo theme
└── hugo.toml                # Hugo settings
```

The city, ruin and base pictures come in three versions with the same size: classic (`city.png`), day (`day_city.png`) and night (`night_city.png`), plus an 800 × 600 background for each modern look. They're in `static/images`, and bundled with the sounds in `static/missile-command-assets.zip`. To redraw them, run `python code/make_sprites.py static/images` (needs Pygame).

## The tutorial

1. **Part 1** - the ground, six cities and a base, a crosshair, and missiles that fly where you click
2. **Part 2** - explosions, enemy missiles, and shooting them down before they hit your cities
3. **Part 3** - score and ammo, waves that get harder, and game over
4. **Part 4** - a modern look, by day and by night, and sounds

## Run the finished game

Open `code/missile_command.py` in Mu, switch to **Pygame Zero** mode and press **Play**. The game needs its pictures and sounds, so first copy the files from `static/images` into Mu's images folder and `static/sounds` into Mu's sounds folder (the **Images** and **Sounds** buttons in Mu open them).

Without Mu, install Pygame Zero and run it with `pgzrun`:

```bash
pip install pgzero
cp -r static/images static/sounds code/
pgzrun code/missile_command.py
```

## Controls

| Control | Action |
| --- | --- |
| Mouse | Aim |
| Click | Fire |
| G | Change look: classic, day, night |
| Space | Play again, after THE END |

## Working on the tutorial

The tutorial is built with [Hugo](https://gohugo.io/) and the [hugo-book](https://github.com/alex-shpak/hugo-book) theme. To preview it locally:

```bash
make docs
```

or run `hugo server` and open http://localhost:1313/python-missile-command/

Pushing to `main` builds and deploys the site to GitHub Pages using `.github/workflows/hugo.yaml`.
