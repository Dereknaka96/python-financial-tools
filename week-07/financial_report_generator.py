# Funciones
def calculate_margin(ebitda, revenue):
    if revenue <= 0: 
        return "N/A"
    else: 
        return ebitda / revenue

def calculate_debt_ebitda(debt, ebitda):
    if ebitda <= 0: 
        return "N/A"
    else: 
        return debt / ebitda

def format_percentage(value, decimals=1):
    if value == "N/A":
        return "N/A"
    elif value == "not meaningful":
        return "n.m"
    else: 
        return f"{value:,.{decimals}%}"

def format_ratio(value, decimals=2):
    if value == "N/A":
        return "N/A"
    else: 
        return f"{value:,.{decimals}f}x"

# Reading a file
try:
    with open("companies.csv", "r") as file: 
        lines = file.readlines()
except FileNotFoundError:
    print("Error: the file was not found. Check the name and the folder.")
    exit()

portfolio = []

for line in lines[1:]: 
    parts = line.strip().split(",")
    try:
        company = {
            "name": parts[0],
            "sector": parts[1],
            "revenue": float(parts[2]),
            "ebitda": float(parts[3]),
            "debt": float(parts[4])
        }
        portfolio.append(company)
    except ValueError: 
        print(f"Warning: skipping line (invalid number): {line.strip()}")
        continue
    except IndexError:
        print(f"Warning: skipping line (incomplete data): {line.strip()}")
        continue

# Writing in a file
with open("report.csv", "w") as file: 
    file.write("name,ebitda_margin,debt_ebitda\n")

    for c in portfolio: 
        margin = format_percentage(calculate_margin(c["ebitda"], c["revenue"]))
        ratio = format_ratio(calculate_debt_ebitda(c["debt"], c["ebitda"]))
        file.write(f"{c["name"]},{margin},{ratio}\n")
