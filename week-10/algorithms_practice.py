applications = [
    {"name": "PayFlow",   "sector": "Fintech", "ask": 500},
    {"name": "MediTrack", "sector": "Health",  "ask": 1200},
    {"name": "AgroBox",   "sector": "Agro",    "ask": 300},
    {"name": "PayFlow",   "sector": "Fintech", "ask": 500},
    {"name": "EduPlus",   "sector": "EdTech",  "ask": 800},
    {"name": "AgroBox",   "sector": "Agro",    "ask": 300},
]

def find_duplicate_applications(applications):
    seen = set()
    duplicates = set()
    for application in applications: 
        name = application["name"]
        if name in seen: 
            duplicates.add(name)
        else: 
            seen.add(name)
    return list(duplicates)

def ask_range(applications):
    if not applications:
        return None 
    top = applications[0]["ask"]
    bottom = applications[0]["ask"]
    for application in applications[1:]: 
        ask = application["ask"]
        if ask > top:
            top = ask
        elif ask < bottom: 
            bottom = ask 
    return (bottom, top)

def rank_by_ask(applications):
    items = applications[:]
    for i in range(1, len(items)):
        j = i
        while j > 0 and items[j]["ask"] > items[j-1]["ask"]:
            items[j], items[j-1] = items[j-1], items[j]
            j -= 1
    return items

def build_index(applications):
    index = {}
    for application in applications: 
        name = application["name"]
        index[name] = application
    return index




if __name__ == "__main__":
    
    print(f"Duplicates: {find_duplicate_applications(applications)}")

    lowest, highest = ask_range(applications)
    print(f"Smallest ask: {lowest} | Largest ask: {highest}")

    ranking = rank_by_ask(applications)
    position = 1
    for application in ranking: 
        print(f"{position}. {application['name']} - {application['ask']}")
        position += 1 

    index = build_index(applications)
    name = input("Company name: ").strip()
    try:
        app = index[name]
        print(f"{app['name']} | {app['sector']} | {app['ask']}")
    except KeyError:
        print(f"{name}: Not found")


    
