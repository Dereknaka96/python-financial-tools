companies_quantity = int(input("Number of companies: ")) 

if companies_quantity <= 0:
    print("No evaluation needed.")
else: 

    portfolio_revenue = 0
    portfolio_operating_costs = 0

    ebitda_margin_cap = 0.2
    ebitda_margin_floor = 0.1

    high_counter = 0
    moderate_counter = 0
    low_counter = 0
    negative_counter = 0

    for i in range(companies_quantity):

        print(f"Company {i + 1} of {companies_quantity}")

        company_name = input("Company name: ")
        company_revenue = float(input("Revenue (mill): "))
        company_operating_costs = float(input("Operating costs (mill): "))

        company_ebitda = company_revenue - company_operating_costs
        if company_revenue < 0:
            print("Revenue cannot be negative")
        else:
            portfolio_revenue += company_revenue
            portfolio_operating_costs += company_operating_costs

            if company_revenue == 0:
                ebitda_margin_result = "Negative"
                negative_counter += 1
                margin_text = "N/A"
            else:
                company_margin_ebitda = company_ebitda / company_revenue 
                margin_text = f"{company_margin_ebitda:.1%}"

                if company_margin_ebitda >= ebitda_margin_cap:
                    ebitda_margin_result = "High"
                    high_counter += 1
                elif company_margin_ebitda < 0:
                    ebitda_margin_result = "Negative"
                    negative_counter += 1
                elif company_margin_ebitda <= ebitda_margin_floor:
                    ebitda_margin_result = "Low"
                    low_counter += 1
                else:
                    ebitda_margin_result = "Moderate"
                    moderate_counter += 1

            print(f"{company_name} | EBITDA €{company_ebitda:,.1f}M | Margin {margin_text} | {ebitda_margin_result}")
            print("----------------------------------------")

    portfolio_ebitda = portfolio_revenue - portfolio_operating_costs
    if portfolio_revenue <= 0:
        print(f"High: {high_counter} | Moderate: {moderate_counter} | Low: {low_counter} | Negative: {negative_counter}")
        print(f"Portfolio Ebitda: {portfolio_ebitda:,.1f}")
    else:   
        portfolio_margin_ebitda = portfolio_ebitda / portfolio_revenue
        print(f"High: {high_counter} | Moderate: {moderate_counter} | Low: {low_counter} | Negative: {negative_counter}")
        print(f"Portfolio EBITDA margin: {portfolio_margin_ebitda:.1%}")

