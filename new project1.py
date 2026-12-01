name = input("What's your name? ")
age = int(input("How old are you? "))

print(f"Hello {name}!")

if age <= 12:
    print("You are a kid")
elif age <= 17:
    print("You are a teenager")
else:
    print("You are an adult")