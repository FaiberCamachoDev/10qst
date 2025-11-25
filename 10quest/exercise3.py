#Solo leveling fit

val_train = True
point = 1
while val_train:
    days_tr=input("How many days do you trained this week?: ")
    if not days_tr.isdigit():
        print("\n" + "Insert a valid number".center(50,"=") + "\n")
        continue
    days_tr = int(days_tr)
    if 0 <= days_tr <= 1:
        print("\n"+"¡Dont give up, you can do better!".center(50, "=") + "\n")
    elif 2 <= days_tr <= 3:
        print("\n"+"Nice! But you can give more!".center(50,"=")+"\n")
    elif 4 <= days_tr:
        print("\n"+f"Excelent discipline, keep it! +{point} of energy".center(50,"=")+"\n")
    break



