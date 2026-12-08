def find_duplicates(names):
    seen = set()
    duplicates = set()
    for name in names: 
        if name in seen:
            duplicates.add(name)
        else:
            seen.add(name)
    return list(duplicates)

print(find_duplicates(["Acme", "Beta", "Gamma", "Acme", "Delta", "Beta"]))
print(find_duplicates(["Acme", "Acme", "Acme"]))