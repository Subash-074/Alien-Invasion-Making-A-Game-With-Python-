Project Structure: 

Alien-Invasion/


│
├── alien_invasion.py      # Main game loop and overall game controller

├── settings.py            # All game configuration values

├── ship.py                # Player ship class

├── bullet.py              # Bullet behavior and rendering

├── alien.py               # Alien behavior and movement

├── game_stats.py          # Tracks score, level, ships left, game state

├── scoreboard.py          # Renders score, high score, level, ships

├── button.py              # Play button UI
├── ship.bmp               # Ship image

├── alien.bmp              # Alien image

└── README.md              # Project documentation





🎮 How the Game Works
1. Game Start
The game begins in an inactive state.

A Play button appears on the screen.

Clicking the button starts a new game.

2. Player Controls
Right Arrow → Move ship right

Left Arrow → Move ship left

Spacebar → Fire bullets

Q → Quit the game

3. Gameplay Mechanics
The player fires bullets upward to destroy aliens.

Aliens move horizontally and drop down when reaching an edge.

If an alien hits the ship or reaches the bottom:

The player loses one ship.

The fleet resets.

When all aliens are destroyed:

A new, faster fleet appears.

The level increases.

The score increases based on alien point values.

4. Scoring
Each alien destroyed gives points.

High score is tracked across the session.

Scoreboard displays:

Current score

High score

Level

Remaining ships  


This project is done with the guided assistance of Book called Python Crash course by Eric Mathews. 
All the code and chapters exercise needed to do this project individually upto this level are  here in this repository which is public. I recommend completing 11 Chapters from this book before starting this project. 
https://github.com/Subash-074/Python-CrashCB_PS
