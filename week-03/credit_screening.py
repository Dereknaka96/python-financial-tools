revenue_limit = 10
ebitda_margin_limit = 0.1
debt_ebitda_tranche_1_limit = 2
debt_ebitda_tranche_2_limit = 4

revenue_input = float(input("Revenue (millions): "))
ebitda_input = float(input("Ebitda (millions): "))
debt_input = float(input("Debt (millions): "))

if revenue_input == 0 or ebitda_input == 0:
    print("Revenue or ebitda cannot be zero")
else:
    ebitda_margin = ebitda_input / revenue_input
    debt_ebitda = debt_input / ebitda_input
    
    if revenue_input < revenue_limit:
        print("Too small")
    elif ebitda_margin < ebitda_margin_limit:
        print("Rejected: low margin")
    elif debt_ebitda <= debt_ebitda_tranche_1_limit:
        print("Approved")
    elif debt_ebitda >= debt_ebitda_tranche_2_limit:
        print("Rejected: high leverage")
    else:
        print("Approved with conditions")