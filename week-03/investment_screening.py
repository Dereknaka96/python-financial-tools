ebitda_margin = 0.15
debt_ebitda = 3
revenue = 10

ebitda_margin_input = float(input("ebitda margin: "))
debt_ebitda_input = float(input("Deuda ebitda: "))
revenue_input = float(input("Revenue (in millions): "))

if (ebitda_margin_input > ebitda_margin 
    and debt_ebitda_input < debt_ebitda 
    and revenue_input > revenue
    ):
    print("Investment Candidate")
else:
    print("Does not meet investment criteria")