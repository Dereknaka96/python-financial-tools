portfolio = [
    {"name": "Acme",      "sector": "Retail",     "revenue": 100, "ebitda": 25,  "debt": 50},
    {"name": "Beta",      "sector": "Tech",       "revenue": 250, "ebitda": 30,  "debt": 120},
    {"name": "Gamma",     "sector": "Retail",     "revenue": 80,  "ebitda": -5,  "debt": 40},
    {"name": "Delta",     "sector": "Energy",     "revenue": 300, "ebitda": 90,  "debt": 450},
    {"name": "Epsilon",   "sector": "Tech",       "revenue": 60,  "ebitda": 0,   "debt": 10},
    {"name": "Zeta",      "sector": "Health",     "revenue": 150, "ebitda": 45,  "debt": 30},
    {"name": "Eta",       "sector": "Energy",     "revenue": 400, "ebitda": 60,  "debt": 300},
    {"name": "Theta",     "sector": "Health",     "revenue": 90,  "ebitda": 18,  "debt": 20},
    {"name": "Iota",      "sector": "Logistics",  "revenue": 120, "ebitda": 12,  "debt": 55},
    {"name": "Kappa",     "sector": "Logistics",  "revenue": 200, "ebitda": 40,  "debt": 100},
]


while True:
    print("=== PORTFOLIO ===")
    print("1. List companies")
    print("2. Add company")
    print("3. Update debt")
    print("4. Delete company")
    print("5. Exit")

    option = int(input("Choose an option: "))

    if option == 1: 
        i = 0
        for c in portfolio:
            i += 1 
            print(f"{i}. {c["name"]}")

    elif option == 2:
        name = input("Company name: ")
        found = False

        for c in portfolio: 
            if c["name"].upper().strip() == name.upper().strip():
                found = True
                break

        if found: 
            print("Company already exists")
            
        else:
            sector = input("Sector: ")
            revenue = float(input("Revenue: "))
            ebitda = float(input("Ebitda: "))
            debt = float(input("Debt: "))

            if ebitda <= 0: 
                debt_ebitda = "N/A"
            else: 
                debt_ebitda = debt / ebitda

            new_company = {"name": name.strip(),
                            "sector": sector.strip(),
                            "revenue": revenue,
                            "ebitda": ebitda,
                            "debt": debt,
                            "debt/ebitda": debt_ebitda}

            portfolio.append(new_company)
            print(f"Added. Portfolio now has {len(portfolio)} companies")

    elif option == 3:
        name = input("Company name: ")
        found = False
        
        for c in portfolio: 
            if c["name"].upper().strip() == name.upper().strip():
                found = True
                break

        if found: 
            new_debt = float(input("New debt: "))
            c["debt"] = new_debt
            print(f"Debt updated: €{new_debt}")
        else:
            print("Company not found")

    elif option == 4: 
        name = input("Company name: ")
        found = False
        company_to_delete = None    
        
        for c in portfolio: 
            if c["name"].upper().strip() == name.upper().strip():
                found = True
                company_to_delete = c
                break

        if found: 
            portfolio.remove(company_to_delete)
            print(f"Deleted. Portfolio has now {len(portfolio)} companies")
        else: 
            print("Company not found")

    elif option == 5:
        print("Goodbye!")
        break

    else: 
        print("Invalid option, try again.")




