# Asteroids (Python, pygame)

A simple implementation of the classic Asteroids arcade game, written in Python using the [pygame](https://www.pygame.org/) library.

## Features
- Classic Asteroids gameplay: shoot and dodge asteroids
- Player ship with rotation, movement, and shooting
- Asteroids split into smaller pieces when shot

## Requirements
- Python 3.13+
- pygame 2.6.1

## Installation
1. Clone this repository:
   ```sh
   git clone https://github.com/SLajuwomi/asteroids.git
   cd asteroids
   ```
2. (Optional) Create and activate a virtual environment:
   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```sh
   pip install .
   ```

## Running the Game
Run the main script:
```sh
python main.py
```

## Controls
- `W` / `S`: Move forward / backward
- `A` / `D`: Rotate left / right
- `Space`: Shoot
- Close window or `Ctrl+C` in terminal to quit

## File Structure
- `main.py` — Game entry point and main loop
- `player.py` — Player ship logic
- `asteroid.py` — Asteroid object logic
- `asteroidfield.py` — Asteroid spawning and management
- `shot.py` — Projectile logic
- `circleshape.py` — Base class for circular game objects
- `constants.py` — Game constants
- `pyproject.toml` — Project metadata and dependencies
