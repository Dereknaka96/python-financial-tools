portfolio = [
    {"name": "Acme",      "sector": "Retail",     "revenue": 100, "ebitda": 25,  "debt": 50},
    {"name": "Beta",      "sector": "Tech",       "revenue": 250, "ebitda": 30,  "debt": 120},
    {"name": "Gamma",     "sector": "Retail",     "revenue": 80,  "ebitda": -5,  "debt": 40},
    {"name": "Delta",     "sector": "Energy",     "revenue": 300, "ebitda": 90,  "debt": 450},
    {"name": "Epsilon",   "sector": "Tech",       "revenue": 60,  "ebitda": 0,   "debt": 10},
    {"name": "Zeta",      "sector": "Health",     "revenue": 150, "ebitda": 45,  "debt": 30},
    {"name": "Eta",       "sector": "Energy",     "revenue": 400, "ebitda": 60,  "debt": 300},
    {"name": "Theta",     "sector": "Health",     "revenue": 90,  "ebitda": 18,  "debt": 20},
    {"name": "Iota",      "sector": "Logistics",  "revenue": 120, "ebitda": 12,  "debt": 55},
    {"name": "Kappa",     "sector": "Logistics",  "revenue": 200, "ebitda": 40,  "debt": 100},
]

# Q1
# name = "N/A"
# debt = 0
# for c in portfolio: 
#     if c["debt"] > debt:
#         debt = c["debt"]
#         name = c["name"]
# print(name)

# Q2
risky_companies = []

for c in portfolio:
    if c["ebitda"] <= 0: 
        c["debt/ebitda"] = "N/A"
        risky_companies.append(c["name"])
    else:
        c["debt/ebitda"] = c["debt"] / c["ebitda"]
        if c["debt/ebitda"] > 3:
            risky_companies.append(c["name"])

# print(risky_companies)
# print(f"Risky companies: {len(risky_companies)}")
    
# Q3 - Listado

# for c in portfolio:
#     if c["debt/ebitda"] == "N/A":
#         ratio_text = "N/A"
#     else: 
#         ratio_text = f"{c["debt/ebitda"]:,.2f}x"

#     print(f"{c['name']:<10}| Revenue €{c['revenue']:>8,.2f}M | Margin {(c["ebitda"] / c["revenue"]):<6,.2%} | Debt/Ebitda {ratio_text}")

# # Q4 
# search = input("Company name: ").upper().strip()
# found = False

# for c in portfolio:
#     if c["debt/ebitda"] == "N/A":
#         ratio_text = "N/A"
#     else: 
#         ratio_text = f"{c["debt/ebitda"]:,.2f}x"
    
#     if c["name"].upper().strip() == search:
#         found = True
#         print(f"{c['name']:<10}| Revenue €{c['revenue']:>8,.2f}M | Margin {(c["ebitda"] / c["revenue"]):<6,.2%} | Debt/Ebitda {ratio_text}")

# if not found:
#     print("Company not found")

# # Q5
# ranking = sorted(portfolio, key=lambda c: c["revenue"], reverse=True)
# position = 0
# for c in ranking[:3]:
#     position += 1
#     print(f"{position}. {c["name"]:<6} €{c["revenue"]:,.2f}M")

# Q6
ratio = []
no_ratio = []

for c in portfolio:
    if c["debt/ebitda"] == "N/A":
        no_ratio.append({"name": c["name"], "debt/ebitda": c["debt/ebitda"]})
    else:
        ratio.append({"name": c["name"], "debt/ebitda": c["debt/ebitda"]})

ratio_ranking = sorted(ratio, key=lambda c: c["debt/ebitda"])
all_list = ratio_ranking + no_ratio 

for n in all_list: 
    if n["debt/ebitda"] == "N/A":
        ratio_text = "N/A"
    else:
        ratio_text = f"{n['debt/ebitda']:,.2f}x"
    print(f"{n["name"]:<8} {ratio_text}")

