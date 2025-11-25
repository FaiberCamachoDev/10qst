#ice cream shop Frosty #NOT WORKING
flavors = {
    "chocolate": 4000,
    "vanilla": 3500
}
topping = 1000
print("\n"+"Welcome to Frosty".center(50, "=") + "\n")
print(f"""
===========================
    Flavor's & Prices
    
    1. chocolate: ${flavors['chocolate']}
    2. vanilla: ${flavors['vanilla']}
    Toppping: ${topping}
===========================
""")
frosty = True
tpp_valid = True
while frosty:
    flavor = input("What flavor do you want (vanilla or chocolate): ").lower()
    if flavor in flavors:
        while tpp_valid:
            slct_tpp = input("Do you want add toppins? (y/n): ").lower()
            total = flavors[flavor]
            if slct_tpp == "y":
                total += topping
                print(f"Thanks for your purchase, the total receipt is: {total}")
                tpp_valid = False
            elif slct_tpp == "n":
                print(f"Total recepit is: {total}")
                tpp_valid = False
            else:
                print("Select a valid option(y/n).")
    else:
        print("Flavor not avaliable.")
    frosty = False

