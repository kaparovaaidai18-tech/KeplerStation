# Aidai Kaparova
# November 30, 2026
# Final Project: Kepler Station (sci-fi mystery adventure game)
# Player module: holds the Player class
#
# The Player class keeps track of everything about the player in one
# object: their name, the items they are carrying, and how many times
# they have woken up from the cryopod. One Player object is made in
# game.py and passed into every chapter function.


class Player:
    def __init__(self, name):
        # attributes (data the object stores)
        self.name = name
        self.inventory = []      # list of item names, like "keycard"
        self.wake_ups = 1        # goes up each time Chapter 5 is reached

    # methods (things the object can do)
    def get_name(self):
        return self.name

    def add_item(self, item):
        # only add the item if the player doesn't already have it
        if item not in self.inventory:
            self.inventory.append(item)
            print("** You got: " + item + " **")

    def has_item(self, item):
        return item in self.inventory

    def show_inventory(self):
        if len(self.inventory) == 0:
            print("You aren't carrying anything.")
        else:
            print("You are carrying: " + ", ".join(self.inventory))

    def wake_up_again(self):
        self.wake_ups = self.wake_ups + 1

    def get_wake_ups(self):
        return self.wake_ups

    def fullstatus(self):
        return (self.name + " | items: " + str(len(self.inventory)) +
                " | wake-ups: " + str(self.wake_ups))


# Lets you test this class by itself: python3 player.py
if __name__ == "__main__":
    test = Player("Test")
    test.show_inventory()
    test.add_item("flashlight")
    test.add_item("flashlight")   # should not add twice
    print(test.has_item("flashlight"))
    print(test.fullstatus())
