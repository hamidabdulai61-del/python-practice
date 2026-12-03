
question = "Who do you want to become in future? "

answer = input(question)

if answer.strip().lower() in ["software developer", "video editor"]:
    print("That's not an easy choice. That's a person who is courageous.")
    print("So work hard.")

elif answer.strip().lower() in ["i don't know", "i'll think about it"]:
    question = "How old are you? "
    age = int(input(question))

    if age <= 13 and age >= 0:
        print("Decide your future now.")

    elif age <= 18 and age >= 14:
        print("You have to lock in.")

    elif age >= 19:
        print("It's not too late to change your life.")

    else:
        print("Provide valid answers.")

else:
    print("Provide a valid response")
