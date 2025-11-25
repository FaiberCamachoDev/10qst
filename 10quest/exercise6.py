fee = 2000
ticket = 5000

print("Parking fee\n0-5hr: $2000 x hour\n5hr: $2000 x hour + ticket fixed $5000")
hours = input("Hours park: ")
if hours.isdigit():
    hours = int(hours)
    total = fee * hours
    if 0 <= hours < 5:
        print(f"Total cost: {total}")
    elif hours >= 5:
        total = total + ticket
        print(f"Total cost: {total}")
    else:
        print("insert a valid hour.")
else:
    print("Insert a valid number.")    

