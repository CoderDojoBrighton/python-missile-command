---
title: Introduction
type: docs
---

# Pygame Zero: Missile Command Tutorial

Pygame Zero is a wrapper around Pygame, a popular Python game engine. The advantage of Pygame Zero is that it presents a very simple and streamlined interface, meaning it takes very little work to make complete games.

The features in Pygame Zero are very similar to those found in Scratch, and are designed for programmers with no experience in text-based coding.

<img src="/python-missile-command/part-4/classic.webp" alt="Missile Command, classic look" style="width:400px;"/>

<img src="/python-missile-command/part-4/night.webp" alt="Missile Command, modern night look" style="width:400px;"/>

In this tutorial we'll make a copy of the 1980 arcade game Missile Command. Enemy missiles fall from the sky towards your six cities. You click where you want to fire. Your missile flies from the base in the middle to that spot and explodes, and any enemy missile that touches the explosion is destroyed. If all your cities are hit, it's the end.

You can play it with the **classic** arcade look, or switch to a **modern** look in the daytime or at night.

The game is split into four parts:

- **Part 1** - the ground, six cities and a base, a crosshair, and missiles that fly where you click
- **Part 2** - explosions, enemy missiles, and shooting them down before they hit your cities
- **Part 3** - score and ammo, waves that get harder, and game over
- **Part 4** - a modern look, by day and by night, and sounds

Most steps end with something to try, so you can press **Play** and watch your game grow.

## Getting set up

See https://codewith.mu/en/download for download links and instructions for installing Mu on your platform.

The Mu installer also installs Pygame and Pygame Zero.

If you have any trouble installing Mu, as a fallback you can download PortaMu from that same page. You don't need a pen drive as the website suggests. PortaMu will simply run anywhere without being installed. Just download and unzip it onto your desktop.

It is not a good idea to run the portable and the fully installed version of Mu on the same system, as they can sometimes interfere with each other and break both installations.

## Launching Mu

The first time you start Mu you might be asked which mode you want to work in. For this project you will be using Pygame Zero. If you already have Mu open in a different mode you can switch using the mode button in the top left.

If you use a different editor instead of Mu, put `import pgzrun` at the very top of your program, and `pgzrun.go()` as the very last line.

## Assets

This game uses pictures for the cities, the ruins and the missile base, two backgrounds for the modern look, and two sounds. You can download them all in one go here: [missile-command-assets.zip](/python-missile-command/missile-command-assets.zip). Part 1 tells you where to put them.

## How to read the code boxes

Type in everything you see in the code boxes. Python cares about the spaces at the start of each line, so keep the indenting exactly the same. Lines starting with `#` are notes for humans, and the computer ignores them.

When a step says **Change** or **Replace**, edit the code you already have rather than adding a second copy. The **Starting Point** pages are just for checking your code, so you don't need to type them in.
