from finance_utils import calculate_city, calculate_group, add_revenue_shares


def make_card(revenue, costs, debt, city="Madrid"):                  # 🧩 helper
    return {"name": "Test Co", "city": city, "revenue": revenue,
            "operating_costs": costs, "debt": debt}


def test_healthy_city():                                             # 1️⃣
    city = calculate_city(make_card(1000, 880, 300))
    assert city["ebitda"] == 120
    assert city["margin"] == 0.12
    assert city["debt_to_ebitda"] == 2.5


def test_zero_revenue_has_no_margin():                               # 2️⃣
    city = calculate_city(make_card(0, 0, 0))
    assert city["margin"] is None


def test_negative_ebitda_has_no_leverage_ratio():                    # 3️⃣
    city = calculate_city(make_card(500, 550, 300))
    assert city["margin"] == -0.1
    assert city["debt_to_ebitda"] is None


def test_original_card_is_not_changed():                             # 4️⃣
    card = make_card(1000, 880, 300)
    calculate_city(card)
    assert "ebitda" not in card


def test_group_adds_raw_figures():                                   # 5️⃣
    cities = [calculate_city(make_card(1000, 900, 200, "Madrid")),
              calculate_city(make_card(1000, 700, 400, "Bilbao"))]
    group = calculate_group(cities)
    assert group["revenue"] == 2000
    assert group["ebitda"] == 400
    assert group["margin"] == 0.2


def test_shares_add_up_to_100_percent():                             # 6️⃣
    cities = [calculate_city(make_card(2000, 1700, 600, "Madrid")),
              calculate_city(make_card(1000, 850, 600, "Barcelona")),
              calculate_city(make_card(1000, 900, 100, "Valencia"))]
    group = calculate_group(cities)
    cities = add_revenue_shares(cities, group)
    total = 0
    for city in cities:
        total += city["revenue_share"]
    assert total == 1.0