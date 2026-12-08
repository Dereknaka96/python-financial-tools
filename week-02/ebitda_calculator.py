try:
    revenue = float(input("Enter company revenue: "))
    cost_of_sales = float(input("Enter company cost of sales: "))
    personnel_expenses = float(input("Enter company personnel expenses: "))
    other_operating_expenses = float(input("Enter company operating expenses: "))
    
    if revenue <= 0:
        print("Revenue must be positive")
    else:
        total_expenses = cost_of_sales + personnel_expenses + other_operating_expenses
        ebitda = revenue - total_expenses
        ebitda_margin = ebitda / revenue
        print(f"Ebitda: €{ebitda:,.0f}")
        print(f"Ebitda margin: {ebitda_margin:.1%}")
        
        if ebitda > 0:
             print("Profitable Company")
        elif ebitda == 0:
            print("Break-even")
        else:
            print("Loss-making Company")
except ValueError:
    print("Introduce a valid number")


