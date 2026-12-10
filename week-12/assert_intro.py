def calculate_margin(ebitda, revenue):
    if revenue == 0:
        return None
    else:
        return ebitda / revenue

assert calculate_margin(120, 1000) == 0.12
assert calculate_margin(50, 0) is None