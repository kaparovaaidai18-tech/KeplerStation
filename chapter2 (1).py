# Aidai Kaparova
# November 30, 2026
# Final Project: Kepler Station (sci-fi mystery adventure game)
# Chapter 2 module: the medical room and Dr. Okafor


def chapter2(player):
    print("\n===== CHAPTER 2: THE MEDICAL ROOM =====")
    print('"The hallway was really dark. Something was tapping inside the walls."\n')
    print("You find Dr. Okafor, the last crew member, hiding in the")
    print("medical room. She is scared and won't open the door.")

    while True:
        print("\nWhat do you do, " + player.get_name() + "?")
        print("1. Talk her into opening the door")
        print("2. Break the door")
        print("3. Follow the tapping")
        print("4. Go back to the sleep room")
        print("i. Check your items")
        choice = input("> ").strip().lower()

        if choice == "1":
            # second decision: did she already give the keycard?
            if player.has_item("keycard"):
                print('Dr. Okafor: "I already gave you my keycard. Go!"')
            else:
                print("She slowly opens the door and hands you her keycard.")
                player.add_item("keycard")
                print('Dr. Okafor: "Don\'t trust VEGA."')
        elif choice == "2":
            print("You smash the door. Dr. Okafor locks down the whole station!")
            print("The air vents shut off.")
            # second decision: the oxygen tank from Chapter 1 decides if you live
            if player.has_item("oxygen tank"):
                print("You use your oxygen tank and crawl back to the sleep room.")
                return 1  # back to Chapter 1
            else:
                print("You have no oxygen tank. You run out of air.")
                print("GAME OVER")
                return 0
        elif choice == "3":
            print("You follow the tapping down the hallway.")
            return 3  # move on to Chapter 3
        elif choice == "4":
            print("You go back to the sleep room.")
            return 1  # loop back to Chapter 1
        elif choice == "i":
            player.show_inventory()
        else:
            print("Please type 1, 2, 3, 4, or i.")


# Lets you test this chapter by itself: python3 chapter2.py
if __name__ == "__main__":
    from player import Player
    test_player = Player("Tester")
    test_player.add_item("oxygen tank")
    next_chapter = chapter2(test_player)
    print("\nNext chapter:", next_chapter, "|", test_player.fullstatus())
