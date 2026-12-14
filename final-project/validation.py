def validate_company(company):
    problems = []
    for field in ["name", "city", "revenue", "operating_costs", "debt"]:
        if field not in company: 
            problems.append(f"Missing field: {field}")
    for field in ["revenue", "operating_costs", "debt"]:
        if field in company and not isinstance(company[field], (float, int)):
            problems.append(f"{field} must be a number")
    if problems:
        return problems
    if company["revenue"] < 0:
        problems.append("Revenue cannot be negative")
    if company["debt"] < 0:
        problems.append("Debt cannot be negative")
    if company["operating_costs"] < 0:
        problems.append("Operating costs cannot be negative")
    return problems

def validate_all(subsidiaries):
    all_problems = []
    seen_cities = set()
    for card in subsidiaries: 
        problems = validate_company(card)
        name = card.get("name", "Unknown")
        for problem in problems:
            all_problems.append(f"{name}: {problem}")

        city = card.get("city")
        if city in seen_cities:
            all_problems.append(f"Duplicate city: {city}")
        else:
            seen_cities.add(city)
    return all_problems

if __name__ == "__main__":
    from data_loader import load_subsidiaries
    cards, load_problems = load_subsidiaries("subsidiaries.csv")
    print(validate_all(cards))