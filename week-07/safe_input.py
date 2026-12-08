# while True: 
#     try:
#         revenue = float(input("Revenue: ").replace(",","."))
#         costs = float(input("Costs: ").replace(",","."))
#         print(f"EBITDA: {revenue - costs}")
#         break
#     except ValueError:
#         print("Please enter a valid number.")

def ask_float(message):
    while True: 
        try: 
            result = float(input(message).replace(",","."))
            return result
        except ValueError:
            print("Please enter a valid number.")

revenue = ask_float("Revenue: ")
costs = ask_float("Costs: ")
print(f"EBITDA: {revenue - costs}")