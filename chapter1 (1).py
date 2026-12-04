# Aidai Kaparova
# November 30, 2026
# Final Project: Kepler Station (sci-fi mystery adventure game)
# Chapter 1 module: the sleep room
#
# Each chapter is its own module with one main function. The function
# takes the Player object (see player.py), lets the player pick actions,
# and RETURNS the number of the next chapter to play.
# Returning 0 means the game is over.


def chapter1(player):
    print("\n===== CHAPTER 1: THE SLEEP ROOM =====")
    print('"The pod opened way too early. All the lights were red."\n')
    print("You wake up in the sleep room. The station computer, VEGA,")
    print("tells you the crew stopped answering three days ago and a")
    print("strange signal is coming from the moon.")

    # keep asking until the player picks an action that leaves the room
    while True:
        print("\nWhat do you do, " + player.get_name() + "?")
        print("1. Talk to VEGA")
        print("2. Search the lockers")
        print("3. Go back to sleep")
        print("4. Go to the living area")
        print("i. Check your items")
        choice = input("> ").strip().lower()

        if choice == "1":
            print('VEGA: "The signal started three days ago. The main room is locked."')
        elif choice == "2":
            # second decision: only give the items once
            if player.has_item("oxygen tank"):
                print("The lockers are empty now.")
            else:
                print("You dig through the lockers...")
                player.add_item("flashlight")
                player.add_item("oxygen tank")
        elif choice == "3":
            print("You fall asleep... and wake up a week later.")
            # second decision: does the player have the oxygen tank?
            if player.has_item("oxygen tank"):
                print("The air is thin, but your oxygen tank keeps you breathing.")
            else:
                print("The air feels thin. Your oxygen is getting low.")
                print("Maybe there is an oxygen tank somewhere in this room...")
        elif choice == "4":
            print("You head toward the living area.")
            return 2  # move on to Chapter 2
        elif choice == "i":
            player.show_inventory()
        else:
            print("Please type 1, 2, 3, 4, or i.")


# Lets you test this chapter by itself: python3 chapter1.py
if __name__ == "__main__":
    from player import Player
    test_player = Player("Tester")
    next_chapter = chapter1(test_player)
    print("\nNext chapter:", next_chapter, "|", test_player.fullstatus())
