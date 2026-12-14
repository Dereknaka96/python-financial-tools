from tabulate import tabulate

def as_percent(value): 
    if value is None: 
        return "N/A"
    return f"{value:.1%}"

def as_multiple(value): 
    if value is None: 
        return "N/A"
    return f"{value:.1f}x"


def build_report(group, cities, flags):
    lines = []                                               

    lines.append("MONTHLY GROUP REPORT")                     
    lines.append("=" * 40)
    lines.append("")

    lines.append("1. CONSOLIDATED GROUP")                     
    group_table = [
        ["Revenue", f"{group['revenue']:,.0f}"],
        ["Operating costs", f"{group['operating_costs']:,.0f}"],
        ["EBITDA", f"{group['ebitda']:,.0f}"],
        ["Debt", f"{group['debt']:,.0f}"],
        ["EBITDA margin", as_percent(group["margin"])],
        ["Debt/EBITDA", as_multiple(group["debt_to_ebitda"])],
    ]
    lines.append(tabulate(group_table))
    lines.append("")

    lines.append("2. BY CITY")                               
    rows = []
    for city in cities:
        rows.append([
            city["city"],
            f"{city['revenue']:,.0f}",
            f"{city['ebitda']:,.0f}",
            as_percent(city["margin"]),
            as_multiple(city["debt_to_ebitda"]),
            as_percent(city["revenue_share"]),
        ])
    headers = ["City", "Revenue", "EBITDA", "Margin", "Debt/EBITDA", "Share"]
    lines.append(tabulate(rows, headers=headers))
    lines.append("")

    lines.append("3. RED FLAGS")                              
    if flags:
        for flag in flags:
            lines.append(f"- {flag}")
    else:
        lines.append("No red flags.")

    return "\n".join(lines)                 

def build_problems_report(problems):
    lines = []
    lines.append("MONTHLY GROUP REPORT")
    lines.append("=" * 40)
    lines.append("")
    lines.append("REPORT NOT PRODUCED: the data has problems.")       
    lines.append("Please fix the following and run it again:")
    lines.append("")
    lines.append("4. DATA PROBLEMS")
    for problem in problems:
        lines.append(f"- {problem}")
    return "\n".join(lines)


def write_report(text, path):
    with open(path, "w") as file:                                   
        file.write(text)                

if __name__ == "__main__":
    from data_loader import load_subsidiaries
    from finance_utils import calculate_cities, calculate_group, add_revenue_shares
    from risk_flags import check_red_flags
    cards, problems = load_subsidiaries("subsidiaries.csv")
    cities = calculate_cities(cards)
    group = calculate_group(cities)
    cities = add_revenue_shares(cities, group)
    flags = check_red_flags(cities)
    print(build_report(group, cities, flags))
    write_report(build_report(group, cities, flags), "report.txt")