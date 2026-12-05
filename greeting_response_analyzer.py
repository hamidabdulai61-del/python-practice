
greetings = input("Charlie? ").strip().lower()

if greetings in ["hey", "hi"]:
    print("That is casual and simple")

    question = input("How do you respond? ").strip().lower()

    if question == "yh":
        print("That is a nice way to respond")

    elif question == "what":
        print("That is a rude way to respond")

    else:
        print("I don't understand that response")


elif greetings in ["what's up", "hey nate"]:
    print("That is advanced and popular")

    question = input("How will you respond to this greeting? ").strip().lower()

    if question == "just chilling":
        print("Aura farming 🔥👌")

    elif question == "what's up":
        print("You are a noobie")

    else:
        print("Interesting response!")


else:
    print("I don't understand that greeting")
