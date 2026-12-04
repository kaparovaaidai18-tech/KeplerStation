# Aidai Kaparova
# November 30, 2026
# Final Project: Kepler Station (sci-fi mystery adventure game)
# Main game file: START THE GAME HERE with:  python3 game.py
#
# This file imports the Player class and each chapter module, makes one
# Player object, and runs the chapters in a loop. Each chapter function
# returns the number of the next chapter to play (0 = game over).
# Keep all seven .py files in the same folder.

from player import Player
from chapter1 import chapter1
from chapter2 import chapter2
from chapter3 import chapter3
from chapter4 import chapter4
from chapter5 import chapter5

# Global dictionary: connects each chapter number to its function
CHAPTERS = {1: chapter1, 2: chapter2, 3: chapter3, 4: chapter4, 5: chapter5}


def main():
    print("==================================")
    print("     Welcome to KEPLER STATION")
    print("==================================")
    name = input("What is your name, mechanic? ").strip()
    if name == "":
        name = "Mechanic"   # default name if the player just presses Enter

    player = Player(name)   # one Player object for the whole game
    current = 1             # start at Chapter 1

    # Each chapter returns the next chapter number; 0 means game over
    while current != 0:
        current = CHAPTERS[current](player)

    print("\nFinal stats: " + player.fullstatus())
    print("Thanks for playing, " + player.get_name() + "!")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C (or Ctrl+D) quits the game without an error message
        print("\n\nGame closed. Thanks for playing!")
