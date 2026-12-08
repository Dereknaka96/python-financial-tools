
total_revenue = 0
total_cost = 0
approved_counter = 0
review_counter = 0
rejected_counter = 0
top_revenue_company = "N/A"
top_revenue = 0 


while True:
    print("=== COMPANY ANALYSIS ===")
    print("1. Analyze a company")
    print("2. Portfolio summary")
    print("3. Loan simulator")
    print("4. Exit")

    option = input("Choose your option: ")


    if option == "1":
        company_name_input = input("Company Name: ")
        revenue_input = float(input("Company Revenue (mill): "))
        costs_input = float(input("Company Costs (mill): "))
        debt_input = float(input("Company debt (mill): "))

        if revenue_input <= 0:
            print("Revenue must be more than zero")
        else:
            ebitda = revenue_input - costs_input

            if ebitda <= 0:
                print("Automatically rejected - Ebitda <= 0")
                rejected_counter += 1 
            else:
                margin_ebitda = ebitda / revenue_input
                debt_ebitda_ratio = debt_input / ebitda

                if debt_ebitda_ratio >= 4:
                    print("Rejected")
                    rejected_counter += 1 
                elif margin_ebitda >= 0.15 and debt_ebitda_ratio <= 1:
                    print("Approved")
                    approved_counter += 1
                else: 
                    print("Review")
                    review_counter += 1
                print(f"Ebitda: €{ebitda:,.2f}M")
                print(f"Ebitda margin: {margin_ebitda:.2%}")
                print(f"Debt/Ebitda: {debt_ebitda_ratio:,.2f}x")


            total_revenue += revenue_input
            total_cost += costs_input

            if top_revenue < revenue_input:
                top_revenue = revenue_input
                top_revenue_company = company_name_input


    elif option == "2":
        print(f"Number of companies analyzed: {approved_counter + review_counter + rejected_counter}")
        print(f"Approved: {approved_counter} | Review: {review_counter} | Rejected: {rejected_counter}")

        if total_revenue <= 0:
            print("No valid companies in the portfolio yet.")
        else:
            print(f"Total revenue: €{total_revenue:,.2f}")
            print(f"Total margin: {((total_revenue - total_cost) / total_revenue):.2%}")
            print(f"Top revenue company: {top_revenue_company}")

    elif option == "3":
    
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
            print(f"Months to repay: {months:,.0f} M")
            print(f"Total interest paid: €{interest_paid:,.2f}")

    elif option == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid option, try again")
        

        
