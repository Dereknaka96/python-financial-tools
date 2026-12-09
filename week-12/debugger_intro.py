def portfolio_margin(companies):
    total_revenue = 0
    total_ebitda = 0
    for company in companies:
        total_revenue += company["revenue"]
        total_ebitda += company["ebitda"]
    if total_revenue == 0:
        return None
    else:
        return total_ebitda / total_revenue


companies = [
    {"name": "Acme",  "revenue": 1000, "ebitda": 120},
    {"name": "Beta",  "revenue": 500,  "ebitda": 50},
    {"name": "Gamma", "revenue": 2000, "ebitda": 400},
]

average = portfolio_margin(companies)
if average is None: 
    print(f"Average margin: N/A")
else:
    print(f"Average margin: {average:.1%}")