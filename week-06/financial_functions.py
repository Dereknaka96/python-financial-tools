def calculate_debt_ebitda(debt, ebitda):
    if ebitda <= 0: 
        return "N/A"
    else: 
        return debt / ebitda

def format_ratio(value, decimals=2):
    if value == "N/A":
        return "N/A"
    else: 
        return f"{value:,.{decimals}f}x"

def calculate_ebitda(revenue, cost):
    return revenue - cost

def calculate_margin(ebitda, revenue):
    if revenue <= 0: 
        return "N/A"
    else: 
        return ebitda / revenue

def calculate_yoy_growth(current, previous):
    if previous == 0:
        return "N/A"
    elif previous < 0:
        return "not meaningful"
    else:     
        return (current/previous - 1)

def format_percentage(value, decimals=1):
    if value == "N/A":
        return "N/A"
    elif value == "not meaningful":
        return "n.m"
    else: 
        return f"{value:,.{decimals}%}"

## Acme   | EBITDA €25.00M | Margin 25.0% | Growth 25.0%  | Debt/EBITDA 2.00x
## Gamma  | EBITDA €-5.00M | Margin -6.2% | Growth N/A    | Debt/EBITDA N/A


portfolio = [
    {"name": "Acme",  "revenue": 100, "revenue_prev": 80,  "costs": 75,  "debt": 50},
    {"name": "Beta",  "revenue": 250, "revenue_prev": 260, "costs": 220, "debt": 120},
    {"name": "Gamma", "revenue": 80,  "revenue_prev": 0,   "costs": 85,  "debt": 40},
    {"name": "Delta", "revenue": 300, "revenue_prev": 240, "costs": 210, "debt": 450},
]

def print_company_report(c):
    ebitda = calculate_ebitda(c["revenue"], c["costs"])
    margin = format_percentage(calculate_margin(ebitda, c["revenue"]))
    growth = format_percentage(calculate_yoy_growth(c["revenue"], c["revenue_prev"]))
    debt_ebitda = format_ratio(calculate_debt_ebitda(c["debt"], ebitda))
    print(f"{c["name"]:<6} | EBITDA €{ebitda:,.1f}M | Margin {margin:<6} | Growth {growth:<6} | Debt/EBITDA {debt_ebitda}")

for company in portfolio: 
    print_company_report(company)

