# Aidai Kaparova
# November 30, 2026
# Final Project: Kepler Station (sci-fi mystery adventure game)
# Chapter 5 module: waking up again


def chapter5(player):
    player.wake_up_again()   # count this as another wake-up
    print("\n===== CHAPTER 5: GOOD MORNING =====")
    print('"The computers turned off one by one. Then every screen showed')
    print('the same thing: an open pod with someone standing next to it."\n')
    print("You wake up in the pod again, confused.")
    print('VEGA: "Good morning!" it says, like nothing happened.')
    print("(This is wake-up number " + str(player.get_wake_ups()) + ".)")

    while True:
        print("\nWhat do you do, " + player.get_name() + "?")
        print("1. Talk to VEGA")
        print("2. Look for Dr. Okafor")
        print("3. Go back to sleep")
        print("4. Go to the living area")
        print("i. Check your items")
        choice = input("> ").strip().lower()

        if choice == "1":
            print('VEGA: "The crew left on a supply trip. Everything is fine."')
            print("That's not what VEGA said before...")
        elif choice == "2":
            print("The medical room is empty. Dr. Okafor is gone.")
            # second decision: only pick up the keycard if you don't have it
            if player.has_item("keycard"):
                print("Her keycard is gone too. You already have it.")
            else:
                print("Her keycard is lying on the floor.")
                player.add_item("keycard")
        elif choice == "3":
            print("You lie back down and rest in the pod.")
            print("THE END... for now. Kepler Station keeps its secrets.")
            return 0  # the player chooses to stop here
        elif choice == "4":
            print("You head to the living area to start exploring again...")
            return 2  # start a new loop from Chapter 2
        elif choice == "i":
            player.show_inventory()
        else:
            print("Please type 1, 2, 3, 4, or i.")


# Lets you test this chapter by itself: python3 chapter5.py
if __name__ == "__main__":
    from player import Player
    test_player = Player("Tester")
    next_chapter = chapter5(test_player)
    print("\nNext chapter:", next_chapter, "|", test_player.fullstatus())
