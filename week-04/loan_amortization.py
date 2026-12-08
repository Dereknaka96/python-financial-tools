loan_amount_input = float(input("Loan amount: "))
installment_amount_input = float(input("Installment amount: "))
annual_interest_rate = 0.12
first_month_interest = loan_amount_input * (annual_interest_rate / 12)

if loan_amount_input <= 0 or installment_amount_input <= 0:
    print("Amounts cannot be zero or less than zero")
elif (installment_amount_input / loan_amount_input) < 0.05:
    print(f"Your installment must be at least: €{loan_amount_input * 0.05:,.2f}")
elif installment_amount_input <= first_month_interest:
    print(f"Your installment must be more than: €{first_month_interest:,.2f}")
else:

    interest_paid = 0
    months = 0

    while loan_amount_input > 0:    
        payment = installment_amount_input
        interest_amount = loan_amount_input * (annual_interest_rate / 12)
        
        if (loan_amount_input + interest_amount) <= payment:
            amortization_amount = loan_amount_input
            payment = amortization_amount + interest_amount
            
            loan_amount_input = 0
        else:
            amortization_amount = payment - interest_amount
            new_amount = loan_amount_input - amortization_amount
            
            loan_amount_input = new_amount
        interest_paid += interest_amount
        months += 1
        print(f"Month {months} | Payment €{payment:,.2f} |  Interest €{interest_amount:,.2f} | Principal €{amortization_amount:,.2f} | Balance €{loan_amount_input:,.2f} ")
    print("----------------------------------------------------------------------------------------------------------------------------------------------------------")
    print(f"Months to repay: {months}")
    print(f"Total interest paid: €{interest_paid:,.2f}")