=====================================================================
KEPLER STATION - Technical Documentation
Text-based sci-fi mystery adventure game
Author: Aidai Kaparova
Date: November 30, 2026
=====================================================================

This document is for developers joining the project and for
administrators who need to run or maintain the game.


---------------------------------------------------------------------
1. ABOUT THE GAME
---------------------------------------------------------------------
The player is a mechanic on Kepler Station, a space station orbiting a
frozen moon. They wake up from cryosleep too early and the crew is
gone. The player explores five chapters, talks to the station computer
(VEGA) and the last crew member (Dr. Okafor), collects items (flashlight,
oxygen tank, keycard), and tries to find out where a strange signal is
coming from.

The game is played in the terminal by typing the number of an action
and pressing Enter. Typing "i" in any chapter shows the items the
player is carrying.


---------------------------------------------------------------------
2. WHERE THE CODE IS HOSTED
---------------------------------------------------------------------
GitHub repository (non-zipped source):
https://github.com/kaparovaaidai18-tech/KeplerStation
    

A zipped copy (KeplerStation.zip) was also submitted to the course
assignment folder. Both contain the same files.


---------------------------------------------------------------------
3. EXTERNAL SERVICES
---------------------------------------------------------------------
None. The game does not use the internet, a database, an API, or any
third-party packages. Everything runs locally from the .py files.


---------------------------------------------------------------------
4. LANGUAGES AND TECHNOLOGIES
---------------------------------------------------------------------
- Language: Python 3
- Libraries: Python standard library only (built-in input/print).
  No pip installs are needed.
- Python features used: functions with parameters and return values,
  a class (Player) with attributes and methods, modules and import
  statements, lists, a dictionary, while loops, and if/elif/else
  decisions.
- Version control / hosting: Git and GitHub
- Editor used for development: any text editor or IDE (IDLE, VS Code,
  PyCharm, etc.)


---------------------------------------------------------------------
5. SYSTEM REQUIREMENTS AND SUPPORTED APPLICATIONS
---------------------------------------------------------------------
- Python 3.6 or newer (tested on Python 3.13)
- Operating system: Windows, macOS, or Linux
- Runs in any terminal / command prompt, or inside IDLE, VS Code,
  PyCharm, or Replit
- Hardware: any computer that can run Python. The game uses almost no
  memory or disk space (under 50 KB).


---------------------------------------------------------------------
6. CODING / NAMING CONVENTIONS
---------------------------------------------------------------------
- File names: all lowercase. Chapter files are named chapterN.py
  where N is the chapter number (chapter1.py ... chapter5.py).
- Function names: lowercase, matching the file they live in
  (chapter1() is in chapter1.py). Method names use lowercase words
  with underscores (add_item, has_item, show_inventory).
- Class names: CapitalizedWords (Player).
- Constants: ALL CAPS (CHAPTERS in game.py).
- Variables: lowercase with underscores (next_chapter, test_player).
- Indentation: 4 spaces, no tabs.
- Every file starts with a comment header: author name, date,
  project name, and what the module does.
- Comments explain each decision, especially "second decisions" that
  check the player's items.
- Chapter return values: each chapter function returns an int.
      1-5 = the next chapter to play
      0   = game over (the player died or chose to end the game)
- Item names are lowercase strings: "flashlight", "oxygen tank",
  "keycard". They must be spelled the same everywhere.


---------------------------------------------------------------------
7. HOW TO RUN / BUILD / DEPLOY THE PROGRAM
---------------------------------------------------------------------
BUILD: Python is interpreted, so there is nothing to compile or build.

INSTALL / DEPLOY:
  1. Install Python 3.
  2. Get the code, either:
       - Download KeplerStation.zip and unzip it, or
       - Clone it from GitHub:
https://github.com/kaparovaaidai18-tech/KeplerStation
  3. Make sure all seven .py files are in the Same folder:
         game.py, player.py, chapter1.py, chapter2.py,
         chapter3.py, chapter4.py, chapter5.py

TEST ONE MODULE BY ITSELF:
  Every chapter file and player.py can be run alone for testing.
  Each one makes a test Player and runs only that chapter, then
  prints which chapter it would go to next. Example:
         python3 chapter4.py

UPDATE THE GITHUB COPY after making changes:
         git add .
         git commit -m "describe the change"
         git push


---------------------------------------------------------------------
8. HOW TO START THE PROGRAM (START THE GAME)
---------------------------------------------------------------------
  1. Open a terminal / command prompt.
  2. Go to the game folder, for example:
         cd KeplerStation
  3. Run the main file:
         python3 game.py        (macOS / Linux)
         python game.py         (Windows)
     Or open game.py in IDLE and press F5.
  4. Type your name, then type the number of an action and press
     Enter. Type "i" to see your items.
  5. To quit at any time, press Ctrl+C.

Quick walkthrough to the end:
  search lockers -> living area -> talk to Dr. Okafor (get keycard)
  -> follow the tapping -> go down the ladder -> use the keycard
  -> Chapter 5.


---------------------------------------------------------------------
9. OVERVIEW OF THE ARCHITECTURE
---------------------------------------------------------------------
FILES (MODULES)

  game.py     Main file / entry point. Imports the Player class and all
              five chapter functions. Holds the CHAPTERS dictionary
              and the main() function with the game loop.
  player.py   Holds the Player class.
  chapter1.py chapter1(player) - The Sleep Room
  chapter2.py chapter2(player) - The Medical Room / Dr. Okafor
  chapter3.py chapter3(player) - The Window Room / frozen drone
  chapter4.py chapter4(player) - VEGA's Main Computer
  chapter5.py chapter5(player) - Good Morning (waking up again)
  readme.txt  This document.

THE PLAYER CLASS (player.py)
  Attributes:
    name       - the player's name (string, typed at the start)
    inventory  - list of item names the player is carrying
    wake_ups   - how many times the player has woken up (int)
  Methods:
    get_name()         returns the name
    add_item(item)     adds an item if the player doesn't have it yet
    has_item(item)     returns True/False
    show_inventory()   prints the items
    wake_up_again()    adds 1 to wake_ups (called in Chapter 5)
    get_wake_ups()     returns wake_ups
    fullstatus()       returns a one-line summary of the player

GLOBAL VARIABLES
  CHAPTERS (game.py) - dictionary that connects each chapter number
                       to its function: {1: chapter1, 2: chapter2, ...}
  There are no other globals. The player object and the current
  chapter number are local variables inside main(), and the Player
  object is passed as an ARGUMENT to every chapter function.

HOW THE GAME FLOWS
  main() creates one Player object and sets current = 1. Then:

      while current != 0:
          current = CHAPTERS[current](player)

  Each chapter shows its intro, then loops on a menu until the player
  picks an action that leaves the room. That action RETURNS the next
  chapter number. Because the same Player object is passed into every
  chapter, items picked up in one chapter are still there in the next.

CHAPTER MAP (what each chapter can return)
  Chapter 1 -> 2 (living area)
  Chapter 2 -> 3 (follow tapping), 1 (go back, or break the door WITH
               the oxygen tank), 0 (break the door WITHOUT the tank)
  Chapter 3 -> 4 (ladder), 2 (go back), 0 (open the airlock)
  Chapter 4 -> 5 (use keycard), 3 (go back up), 0 (turn off power)
  Chapter 5 -> 2 (explore again), 0 (go back to sleep - the end)

ITEMS AND WHERE THEY MATTER
  flashlight   found in Ch.1 lockers; shows a hidden note in Ch.3
  oxygen tank  found in Ch.1 lockers; saves you in Ch.2 if you break
               the door
  keycard      from Dr. Okafor in Ch.2 (or on the floor in Ch.5);
               needed to reach Ch.5 from Ch.4

ADDING A NEW CHAPTER (for developers)
  1. Copy a chapter file, rename it chapter6.py, and rename the
     function to chapter6(player).
  2. Make its actions return chapter numbers (or 0).
  3. In game.py add:  from chapter6 import chapter6
     and add 6: chapter6 to the CHAPTERS dictionary.
  4. Make an existing chapter return 6 so players can get there.


---------------------------------------------------------------------
10. TROUBLESHOOTING (FOR ADMINISTRATORS)
---------------------------------------------------------------------
  "ModuleNotFoundError: No module named 'chapter1'" (or 'player')
     -> All .py files must be in the same folder, and you must run
        game.py from that folder.

  "python3 is not recognized" / "python is not recognized"
     -> Python isn't installed or isn't on PATH. Reinstall Python and
        check "Add Python to PATH", or try "py game.py" on Windows.

  SyntaxError when starting
     -> You are probably running Python 2. Use python3.

  KeyError: 6 (or another number) in game.py
     -> A chapter returned a number that isn't in the CHAPTERS
        dictionary. Add the chapter to CHAPTERS or fix the return.

  The menu keeps repeating "Please type 1, 2, 3..."
     -> That's normal: the player typed something that isn't a menu
        option. Only the listed numbers and "i" are accepted.

  Game seems stuck / need to quit
     -> Press Ctrl+C. The game closes with a "Game closed" message
        instead of an error.
