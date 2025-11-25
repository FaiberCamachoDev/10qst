print("""
    =================================
    ¡Welcome to the cinema The Stars!
    =================================
""")
valid_age = True
valid_menu = True
while valid_menu:
    print("""\n
============================
Choose an option:

1. Verify age for ticket
2. Exit 

============================
""")
    option = input("> ")
    if  not option.isdigit():
        print("\n--Insert a valid option")
        continue

    option = int(option)
    if option == 1:
        
        while valid_age:
            age = input("Enter the user age: ")

            if not age.isnumeric():
                print("Invalid age, Try again.")
                continue
            
            age = int(age)

            if age <= 0:
                print("Invalid Age, Try again.")
                continue
            elif age < 5:
                print("Entry is free.")
                break

            elif 5 <= age <= 11:
                print("The ticket cost is $5000.")
                break
            
            elif 12 <= age <= 59:
                print("The ticket cost is $8000.")
                break

            else:
                print("The ticket cost is $4000.")
                break
        continue

        
    if option == 2:
            valid_menu = False
    else:
            print("\n--Insert a valid option")