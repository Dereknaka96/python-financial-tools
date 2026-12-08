companies = ["Acme", "Beta", "Gamma", "Delta"]
revenues = [100, 250, 80, 300]

# A
print(companies[0])
print(companies[-1])

# B
print(len(companies))

# C
companies.append("Epsilon")
print(len(companies))

# D
print(revenues[1] + revenues [3])

# E
total = 0 
for r in revenues: 
    total += r
print(total)

# F
print(companies[4])
print(companies[5])

