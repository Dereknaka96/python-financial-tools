from tabulate import tabulate
from finance_utils import calculate_margin, calculate_debt_ebitda, format_ratio, format_percentage

def write_csv_report(portfolio, path):
    # Writing in a file
    with open(path, "w") as file: 
        file.write("name,ebitda_margin,debt_ebitda\n")

        for c in portfolio: 
            margin = format_percentage(calculate_margin(c["ebitda"], c["revenue"]))
            ratio = format_ratio(calculate_debt_ebitda(c["debt"], c["ebitda"]))
            file.write(f"{c["name"]},{margin},{ratio}\n")

def print_table(portfolio):
    rows = []

    for c in portfolio: 
        margin = format_percentage(calculate_margin(c["ebitda"], c["revenue"]))
        ratio = format_ratio(calculate_debt_ebitda(c["debt"], c["ebitda"]))
        rows.append([c["name"], margin, ratio])

    headers = ["Company", "Margin", "Debt/EBITDA"]
    print(tabulate(rows, headers=headers, tablefmt="grid"))

if __name__ == "__main__":
    from data_loader import load_companies
    portfolio = load_companies("companies.csv")
    print_table(portfolio)
    write_csv_report(portfolio, "report.csv")