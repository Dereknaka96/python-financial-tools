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

