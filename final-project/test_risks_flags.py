from risk_flags import check_red_flags


def make_city(name, share, leverage, ebitda=100, debt=100):          # 🧩 helper
    return {"city": name, "revenue_share": share, "debt_to_ebitda": leverage,
            "ebitda": ebitda, "debt": debt}


def test_healthy_city_has_no_flags():                                  # 1️⃣
    assert check_red_flags([make_city("Valencia", 0.125, 1.0)]) == []


def test_concentration_is_flagged():                                   # 2️⃣
    flags = check_red_flags([make_city("Madrid", 0.50, 2.0)])
    assert len(flags) == 1
    assert "Madrid" in flags[0]


def test_exactly_40_percent_is_flagged():                              # 3️⃣ 🚧
    flags = check_red_flags([make_city("Madrid", 0.40, 2.0)])
    assert len(flags) == 1


def test_high_leverage_is_flagged():                                   # 4️⃣
    flags = check_red_flags([make_city("Barcelona", 0.25, 4.0)])
    assert len(flags) == 1
    assert "Barcelona" in flags[0]


def test_exactly_3x_is_not_flagged():                                  # 5️⃣ 🚧
    assert check_red_flags([make_city("Bilbao", 0.10, 3.0)]) == []


def test_negative_ebitda_with_debt_is_flagged():                       # 6️⃣
    flags = check_red_flags([make_city("Sevilla", 0.125, None, ebitda=-50, debt=300)])
    assert len(flags) == 1
    assert "Sevilla" in flags[0]