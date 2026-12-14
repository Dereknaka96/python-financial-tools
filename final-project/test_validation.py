from validation import validate_all


def make_card(name, city, revenue=1000.0, costs=800.0, debt=100.0):     # 🧩
    return {"name": name, "city": city, "revenue": revenue,
            "operating_costs": costs, "debt": debt}


def test_clean_stack_has_no_problems():                                 # 1️⃣
    cards = [make_card("Madrid Foods", "Madrid"),
             make_card("Valencia Hotels", "Valencia")]
    assert validate_all(cards) == []


def test_problem_names_the_subsidiary():                                # 2️⃣
    problems = validate_all([make_card("Bilbao Tech", "Bilbao", revenue="abc")])
    assert problems == ["Bilbao Tech: revenue must be a number"]


def test_negative_values_are_reported():                                # 3️⃣
    problems = validate_all([make_card("Leon SA", "Leon", revenue=-1.0, costs=-1.0, debt=-1.0)])
    assert len(problems) == 3


def test_duplicate_city_is_reported():                                  # 4️⃣
    cards = [make_card("Madrid Foods", "Madrid"),
             make_card("Madrid Retail", "Madrid")]
    assert validate_all(cards) == ["Duplicate city: Madrid"]


def test_pre_revenue_startup_is_valid():                                # 5️⃣
    assert validate_all([make_card("New Co", "Bilbao", revenue=0.0, costs=50.0)]) == []