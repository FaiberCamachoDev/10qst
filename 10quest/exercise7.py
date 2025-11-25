menu = 12000
juice = 3000
iva = 15000 * 0.08
print(f"MENU\n${menu}\n${juice} (optional - drink)")

delivery = input("You want to include drink (optional for $3000, y/n): ").lower()
if delivery == "y":
    total = (menu + juice + iva)
    print(f"Total cost: {total}")
elif delivery == "n":
    print(f"Total cost: {menu}")
else:
    print("insert a valid value. (s/n)")


