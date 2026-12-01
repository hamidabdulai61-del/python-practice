
question = "Who do you want to become in future? "

answer = input(question)

if answer.strip().lower() in ["software developer", "video editor"]:
    print("That's not an easy choice. That's a person who is courageous.")
    print("So work hard.")

elif answer.strip().lower() in ["i don't know", "i'll think about it"]:
    question = "How old are you? "
    answer = int(input(question))

    if answer <= 13 and answer >= 0:
        print("Decide your future now.")

    elif answer <= 18 and answer >= 14:
        print("You have to lock in.")

    elif answer >= 19:
        print("It's not too late to change your life.")

    else:
        print("Do you have a brain at all?")

else:
    print("Are you an alien?")
