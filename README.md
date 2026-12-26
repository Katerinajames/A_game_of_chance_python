# craps_game.py

A Python simulation of the dice game Craps.

## How it works

The player rolls two dice. The result of the first roll determines what happens next:

### First roll

- **7 or 11 (SEVEN / YO_LEVEN):** Player wins immediately
- **2, 3, or 12 (SNAKE_EYES / TREY / BOX_CARS):** Player loses immediately
- **4, 5, 6, 8, 9, or 10:** This number becomes the player's "point"

### Following rolls

If a point was set, the player keeps rolling until:

- They roll the **point** again: Player wins
- They roll a **7**: Player loses

Any other roll means the game continues.

## Features

- Simulates rolling two 6-sided dice with `random.randint(1, 6)`
- Uses constants for common dice rolls
- Uses a tuple for the game status: `CONTINUE`, `WON`, `LOST`
- Uses a function `rolldice()` to roll and print the result

## How to run

```bash
python craps_game.py
                                                                                                                                 
  Project Structure   

Player rolled 3 + 3 = 6

Point is 6

Player rolled 2 + 3 = 5

Player rolled 1 + 5 = 6

Player wins                                                                                                                           
                                                                    
.
├── craps_game.py
└── README.md

Author
Katherine
Created as a Python learning exercise.




