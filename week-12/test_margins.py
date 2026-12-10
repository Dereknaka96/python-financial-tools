from margins import calculate_margin

def test_normal_margin():
    assert calculate_margin(120, 1000) == 0.12

def test_zero_revenue():
    assert calculate_margin(50, 0) is None

def test_negative_ebitda():
    assert calculate_margin(-50, 500) == -0.10