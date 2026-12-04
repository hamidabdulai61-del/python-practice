# Asks for a name repeatedly until the correct one is entered.

CORRECT_NAME = "hamid"

while True:
    name = input("Please enter your name: ")
    if name.strip().lower() == CORRECT_NAME:
        print("You have successfully logged in")
        break
    print("Wrong name, try again.")