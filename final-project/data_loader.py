def to_number(text):
    try: 
        return float(text)
    except ValueError: 
        return text

def load_subsidiaries(path):

    try:
        with open(path, "r") as file: 
            lines = file.readlines()
    except FileNotFoundError:
        print(f"Error, the file {path} was not found, check the name of the folder")
        return [], []
        
    portfolio = []
    problems = []
    header = lines[0].strip().split(",")

    for line in lines[1:]:
        parts = line.strip().split(",")
        if len(parts) != len(header):
            problems.append(f"{parts[0]}: expected {len(header)} columns, found {len(parts)}")
            continue
        
        company = {
                "name": parts[0],
                "city": parts[1],
                "revenue": to_number(parts[2]),
                "operating_costs": to_number(parts[3]),
                "debt": to_number(parts[4])
            }
        portfolio.append(company)

    return portfolio, problems

if __name__ == "__main__":
    cards, problems = load_subsidiaries("subsidiaries.csv")
    print(cards)
    print(problems)
    