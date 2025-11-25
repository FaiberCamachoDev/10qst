age = input("How old are you?: ")

if age.isdigit():
    age = int(age)
    if age >= 18:
        doc = input("Do you have document? (y/n): ")
        if doc == "y":
            print("Welcome to star night!")
        elif doc == "n":
            print("you need to pesent your documents.")
        else:
            pass
    else:
        print("Denied Entry")
else:
    print("Insert a valid age")