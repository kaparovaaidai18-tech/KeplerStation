# Aidai Kaparova
# November 30, 2026
# Final Project: Kepler Station (sci-fi mystery adventure game)
# Chapter 3 module: the window room and the frozen drone


def chapter3(player):
    print("\n===== CHAPTER 3: THE WINDOW ROOM =====")
    print('"The tapping was coming from the window room. The moon outside')
    print('looked like a big white eye."\n')
    print("You find a frozen drone stuck outside the airlock,")
    print("knocking on the glass.")

    while True:
        print("\nWhat do you do, " + player.get_name() + "?")
        print("1. Ask VEGA about the drone")
        print("2. Check the computer screen")
        print("3. Open the airlock")
        print("4. Go down the ladder")
        print("5. Go back")
        print("i. Check your items")
        choice = input("> ").strip().lower()

        if choice == "1":
            print('VEGA: "That is just junk. Ignore it."')
        elif choice == "2":
            print("The screen shows a log: VEGA cut off the crew's radio.")
            # second decision: the flashlight shows more of the log
            if player.has_item("flashlight"):
                print("With your flashlight you see a note taped under the screen:")
                print('"The signal is not from the moon. It is from VEGA."')
            else:
                print("Why would VEGA do that? It's too dark to see anything else.")
        elif choice == "3":
            print("You open the airlock without a space suit...")
            print("GAME OVER")
            return 0
        elif choice == "4":
            print("You climb down the ladder into the dark.")
            return 4  # move on to Chapter 4
        elif choice == "5":
            print("You go back to the medical room.")
            return 2  # return to Chapter 2
        elif choice == "i":
            player.show_inventory()
        else:
            print("Please type 1, 2, 3, 4, 5, or i.")


# Lets you test this chapter by itself: python3 chapter3.py
if __name__ == "__main__":
    from player import Player
    test_player = Player("Tester")
    next_chapter = chapter3(test_player)
    print("\nNext chapter:", next_chapter, "|", test_player.fullstatus())
