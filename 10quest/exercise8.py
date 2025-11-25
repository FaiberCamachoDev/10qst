technical = input("Inser a note (0.0 - 5.0): ")
logic = input("Insert a note (0.0 - 5.0): ")

if technical.isnumeric():
    pass
if logic.isnumeric():
    technical = float(technical) 
    logic = float(logic)
    if 0.0 <= technical <= 5.0 and 0.0 <= logic <= 5.0:
        final_note = (technical * 0.7) + (logic * 0.3)
        print(f"Final note: {round(final_note, 2)}")
    if final_note >= 3:
        print("Aprobado")
    elif 2 <= final_note < 3:
        print("revision")
    else:
        print("reprobado")
else:
    print("Insert a valid value.")