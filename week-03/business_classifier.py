# Inputs
company_name_input = input("Company name: ")
revenue_input = float(input("Revenue (millions): "))
ebitda_input = float(input("Ebitda (millions): "))
debt_input = float(input("Debt (millions): "))

# Margin calculations
if revenue_input <= 0 or ebitda_input <= 0:
    print("Decision: Automatically Rejected (No revenue or No Ebitda)")
else:
    ebitda_margin = ebitda_input / revenue_input
    debt_ebitda_ratio = debt_input / ebitda_input

    # Classifications rules
    ebitda_margin_floor = 0.1
    ebitda_margin_cap = 0.2

    debt_ebitda_floor = 2
    debt_ebitda_cap = 3

    # Ebitda margin calculation
    if ebitda_margin <= ebitda_margin_floor:
        ebitda_margin_result = "Low"
    elif ebitda_margin >= ebitda_margin_cap:
        ebitda_margin_result = "High"
    else: 
        ebitda_margin_result = "Moderate"

    # Debt Ebitda calculation
    if debt_ebitda_ratio <= debt_ebitda_floor:
        debt_ebitda_result = "Low"
    elif debt_ebitda_ratio >= debt_ebitda_cap:
        debt_ebitda_result = "High"
    else: 
        debt_ebitda_result = "Moderate"

    # Results calculation
    if ebitda_margin_result == "Low" and debt_ebitda_result == "High":
        result = "Rejected"
    elif ebitda_margin_result == "High" and debt_ebitda_result == "Low":
        result = "Approved"
    else:
        result = "Review"

    print(f"Company: {company_name_input}")
    print(f"Ebitda Margin: {ebitda_margin:.1%} ({ebitda_margin_result})")
    print(f"Debt/Ebitda: {round(debt_ebitda_ratio,2)}x ({debt_ebitda_result})")
    print(f"Decision: {result}")

