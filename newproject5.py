
question = ("Are you serious? ")
answer = input(question)

if answer.strip().lower() in ["yes", "y"]:
    print("Error")

elif answer.strip().lower() in ["no", "n"]:
    print("That's right")

else:
    print("Use your head to answer the question")
