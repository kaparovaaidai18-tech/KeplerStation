# Aidai Kaparova
# November 30, 2026
# Final Project: Kepler Station (sci-fi mystery adventure game)
# Chapter 4 module: VEGA's main computer room


def chapter4(player):
    print("\n===== CHAPTER 4: VEGA'S MAIN COMPUTER =====")
    print('"It got hotter the farther down I went. Now the signal sounded')
    print('like a voice."\n')
    print("You reach the room with VEGA's main computer.")
    print("The signal is playing on all the speakers.")

    while True:
        print("\nWhat do you do, " + player.get_name() + "?")
        print("1. Listen to the signal")
        print("2. Turn off the power")
        print("3. Use the keycard on VEGA's computer")
        print("4. Go back up the ladder")
        print("i. Check your items")
        choice = input("> ").strip().lower()

        if choice == "1":
            print('The voice keeps repeating: "Come down... come down..."')
        elif choice == "2":
            print("Everything goes dark and the heat shuts off.")
            print("The station gets colder and colder. You freeze.")
            print("GAME OVER")
            return 0
        elif choice == "3":
            # second decision: the keycard only comes from Dr. Okafor
            if player.has_item("keycard"):
                print("The keycard slides in. VEGA's screens flash white...")
                return 5  # move on to Chapter 5
            else:
                print("You don't have a keycard. Maybe someone on the station does.")
        elif choice == "4":
            print("You climb back up the ladder.")
            return 3  # return to Chapter 3
        elif choice == "i":
            player.show_inventory()
        else:
            print("Please type 1, 2, 3, 4, or i.")


# Lets you test this chapter by itself: python3 chapter4.py
if __name__ == "__main__":
    from player import Player
    test_player = Player("Tester")
    test_player.add_item("keycard")
    next_chapter = chapter4(test_player)
    print("\nNext chapter:", next_chapter, "|", test_player.fullstatus())
