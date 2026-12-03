# Checks a person's birth month and name, then responds with a message.
question = "Enter your date of birth (DD/MM): "
answer = input(question)

day, month = answer.split("/")

day = int(day)
month = int(month)

KNOWN_NAMES = ["hamid", "elijah"]

born_in_january = month == 1 and 1 <= day <= 31

name = input("Who are you? ").strip().lower()

if born_in_january:
    if name in KNOWN_NAMES:
        print("You will succeed")
    else:
        print("I don't recognize you")
else:
    if name not in KNOWN_NAMES:
        print("You must be one of them")

        confirmation = input("Is that clear? ").strip().lower()

        if confirmation == "yes sir":
            print("great!!!!")
        elif confirmation == "no sir":
            print("I don't deal with people who are not in January")
        else:
            print("Enter a valid date of birth")
    else:
        print("Provide a valid alternative answer")