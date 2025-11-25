price = 300
valid_quanty = True
discount = 0.0

print(f"Welcome to the Pancho Bakery, Bread price: ${price}")


while valid_quanty:
    try:
        delivery = int(input("How many Bread's do you want?: "))
    except ValueError:
        print("Insert a integer number")
        continue
    if delivery < 0:
        print("Negative number's not allowed. Try again")
        continue
    elif delivery > 50:
        discount = float((price * delivery) * 0.2)
        print(f"\nGreat, a 20% of discount applied. :)")
        valid_quanty = False
    elif delivery > 20:
        discount = float((price * delivery) * 0.1)
        print(f"\nGreat, 10% of discount applied. :)")
        valid_quanty = False
    else:
        discount = 0.0
        print("\nDiscount doesn't apply for purchase less or equal than 20 bread's")
        valid_quanty = False
    
    total_cost = delivery * price
    discount_applied = (total_cost - discount)
    print("\n" + "="*25)
    print("Resume of your facture")
    print("="*25)
    
    print(f"""
-------------------------------------------------------        
|        Total cost: {total_cost}                     
|        Discount Applied: {discount_applied}                     
-------------------------------------------------------
""")
    