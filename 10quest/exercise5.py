cost_bk = 25000

is_student = input("is student?(y/n): ").lower()
total = cost_bk
if is_student == "y":
    total *= 0.85
    
    cpn = input("Do you have a cupon? insert code: ")
    
    if cpn == "LIBRO10":
        total *= 0.90
    else:
        pass
print(f"total to pay: ${total}")
#i know that the validations are missing, but from here i need to make fast code for the delivery.

