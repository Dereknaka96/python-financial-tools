companies_quantity = int(input("How many companies do you have: "))

if companies_quantity <= 0:
    print("No evaluation needed")
else: 

    total_revenue = 0
    top_revenue = 0
    top_company = "N/A"

    for i in range(companies_quantity):
        print(f"Company {i+1} of {companies_quantity}")
        name = input("Company name: ")
        company_revenue = float(input("Company revenue (millions): "))
        total_revenue = total_revenue + company_revenue
        
        if company_revenue > top_revenue:
            top_revenue = company_revenue
            top_company = name
    print("----------------------------------")
    print(f"Total revenue: €{total_revenue:,.2f} millions")
    print(f"Average revenue: €{(total_revenue / companies_quantity):,.2f} millions")
    print(f"Largest company: {top_company} (€{top_revenue:,.2f} millions)")