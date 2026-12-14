MAX_CITY_SHARE = 0.4
MAX_DEBT_TO_EBITDA = 3

def check_red_flags(cities):
    flags = []
    for city in cities: 
        name = city["city"]

        share = city["revenue_share"]
        if share is not None and share >= MAX_CITY_SHARE: 
            flags.append(f"{name} concentration risk, {share:.0%} of group revenue (limit {MAX_CITY_SHARE:.0%})")

        leverage = city["debt_to_ebitda"]
        if leverage is not None and leverage > MAX_DEBT_TO_EBITDA:
            flags.append(f"{name}: high leverage, Debt/EBITDA {leverage:.1f}x (limit {MAX_DEBT_TO_EBITDA}X)")

        if city["ebitda"] <= 0 and city["debt"] > 0: 
            flags.append(f"{name}: EBITDA is {city["ebitda"]:,.0f} with debt of {city["debt"]:,.0f}")

    return flags

if __name__ == "__main__":
    from data_loader import load_subsidiaries
    from finance_utils import calculate_cities, calculate_group, add_revenue_shares
    cards, problems = load_subsidiaries("subsidiaries.csv")
    cities = calculate_cities(cards)
    group = calculate_group(cities)
    cities = add_revenue_shares(cities, group)
    for flag in check_red_flags(cities):
        print(flag)