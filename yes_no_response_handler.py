
question = ("Are you serious? ")
answer = input(question)

if answer.strip().lower() in ["yes", "yh"]:
    print("Keep it up!!")

elif answer.strip().lower() in ["no", "I don't know"]:
    print("Then you must sit up and think about it.")

else:
    print("Please provide a valid response.")