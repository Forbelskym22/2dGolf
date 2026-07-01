# 2D Minigolf

A 2D minigolf game written in Python (pygame). Custom physics,
collision detection, and support for up to four players locally.

## Running

### requirements
Python 3
pygame

### running

#### windows
```
pip install pygame
python golf.py
```

#### debian
```
python -m venv .venv
source .venv/bin/activate
pip install pygame
python golf.py
```

## Features

- Ball physics – friction, wall bouncing, elastic collisions between balls
  (computed via impact angle and projecting velocity onto the collision axis)
- Collision detection with obstacles and different tile types (sand slows the ball down)
- Level generation from a text-based map definition
- Multiplayer for 1–4 players with turn-taking and a scoreboard

## Authorship

Game logic, physics, collisions, level generation and the scoreboard are mine.
The UI menu was made by my classmate jezekj22.

## Known issues / what I'd improve

- **Wall collision at high speed (tunneling):** a ball moving too fast, or hitting
  the edge of an obstacle, can bypass collision detection and pass through walls.
  This could be solved by checking collisions ahead of the move: treating the ball's
  movement as a line (from its current position along its velocity vector)
  and testing whether that line intersects any obstacle edge, then reflecting at
  the intersection point.
- **Scoreboard:** player ranking is done by manually listing all combinations.
  It could be replaced by saving a dictionary of players and stroke counts and
  sorting it with `sorted()`.

## Built with

Python, pygame