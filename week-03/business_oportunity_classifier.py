revenue_limit = 100
ebitda_margin_limit = 0.15
debt_ebitda_limit = 3

revenue_input = float(input("Introduce the revenue (millions): "))
ebitda_margin_input = float(input("Introduce the margin: "))
debt_ebitda_input = float(input("Introduce the debt/ebitda ratio: " ))

if ((ebitda_margin_input > ebitda_margin_limit
    and debt_ebitda_input < debt_ebitda_limit)
    or revenue_input > revenue_limit):
    print("Potential investment opportunity")
else:
    print("Not a priority")