def calculate_margin(ebitda, revenue):
    if revenue == 0:
        return None
    else:
        return ebitda / revenue 