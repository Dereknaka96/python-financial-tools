def calculate_margin(ebitda, revenue):
    if revenue == 0:
        return None
    else:
        return ebitda / revenue


def analyse_company(company):
    margin = calculate_margin(company["ebitda"], company["revenue"])
    return margin


def portfolio_report(companies):
    for company in companies:
        margin = analyse_company(company)
        if margin is None:
            print(f"{company['name']}: N/A")
        else:
            print(f"{company['name']}: {margin:.1%}")


companies = [
    {"name": "Acme", "revenue": 1000, "ebitda": 120},
    {"name": "Beta", "revenue": 0, "ebitda": 50},
]

portfolio_report(companies)