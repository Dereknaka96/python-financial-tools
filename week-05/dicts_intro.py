company = {"name": "Acme", "revenue": 100, "ebitda": 25, "debt": 50}

# A
print(company["ebitda"])

# B
company["debt"] = 75
print(company["debt"] / company["ebitda"])

# C
company["sector"] = "Retail"
print(len(company))

portfolio = [
    {"name": "Acme", "revenue": 100, "ebitda": 25}, 
    {"name": "Beta", "revenue": 250, "ebitda": 30}, 
    {"name": "Gamma", "revenue": 80, "ebitda": -5}
    ]

# D
print(portfolio[1]["name"])

# E
for c in portfolio:
    if c["ebitda"] < 0:
        print(c["name"])

# F
print(company["margin"])