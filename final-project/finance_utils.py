def calculate_city(card):
    city = card.copy()

    city["ebitda"] = city["revenue"] - city["operating_costs"]

    if city["revenue"] == 0:
        city["margin"] = None
    else:
        city["margin"] = city["ebitda"] / city["revenue"]

    if city["ebitda"] <= 0:
        city["debt_to_ebitda"] = None
    else:
        city["debt_to_ebitda"] = city["debt"] / city["ebitda"]
    return city

def calculate_cities(cards):
    cities = []
    for card in cards: 
        cities.append(calculate_city(card))
    return cities

def calculate_group(cities):
    group = {"revenue": 0, "operating_costs": 0, "debt": 0}

    for city in cities:
        group["revenue"] += city["revenue"]
        group["operating_costs"] += city["operating_costs"]
        group["debt"] += city["debt"]
    return calculate_city(group)

def add_revenue_shares(cities, group):
    for city in cities: 
        if group["revenue"] == 0:
            city["revenue_share"] = None
        else: 
            city["revenue_share"] = city["revenue"] / group["revenue"]
    return cities

if __name__ == "__main__":
    from data_loader import load_subsidiaries
    cards, problems = load_subsidiaries("subsidiaries.csv")
    for city in calculate_cities(cards):
        print(city)

    cities = calculate_cities(cards)
    print(calculate_group(cities))

    cities = calculate_cities(cards)
    group = calculate_group(cities)
    cities = add_revenue_shares(cities, group)
    for city in cities:
        print(city["city"], city["revenue_share"])