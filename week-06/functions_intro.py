def calculate_ebitda(revenue, cost):
    return revenue - cost

def calculate_margin(ebitda, revenue):
    return ebitda / revenue

def ebitda_with_print(revenue, cost):
    print(revenue - cost)

# A
print(calculate_ebitda(100, 75))

# B
e = calculate_ebitda(200, 150)
print(calculate_margin(e, 200))

# C
x = ebitda_with_print(100, 75)

# D
print(x)

# E
print(calculate_ebitda(75, 100))