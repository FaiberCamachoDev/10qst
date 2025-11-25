cost_unit = 2000

quanty = input("How many units are you going to buy: ")

if quanty.isdigit():
    quanty = int(quanty)
    if quanty > 0:
        subtotal = cost_unit * quanty
        if quanty >= 30:
            discount = subtotal * 0.15
        elif quanty >= 10:
            discount = subtotal * 0.05
        else:
            discount = 0
        total_discount = subtotal - discount
        
        if total_discount < 50000:
            total_discount += 5000
            print("deliver apply for 5000")
        print(f"subtotal: ${subtotal} | discount applied: {discount} | Total: {total_discount}")
else:
    print("INsert a valid number")