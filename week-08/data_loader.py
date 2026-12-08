def load_companies(path):

    # Reading a file
    try:
        with open(path, "r") as file: 
            lines = file.readlines()
    except FileNotFoundError:
        print(f"Error: the file {path} was not found. Check the name and the folder.")
        return []

    portfolio = []

    for line in lines[1:]: 
        parts = line.strip().split(",")
        try:
            company = {
                "name": parts[0],
                "sector": parts[1],
                "revenue": float(parts[2]),
                "ebitda": float(parts[3]),
                "debt": float(parts[4])
            }
            portfolio.append(company)
        except ValueError: 
            print(f"Warning: skipping line (invalid number): {line.strip()}")
            continue
        except IndexError:
            print(f"Warning: skipping line (incomplete data): {line.strip()}")
            continue

    return portfolio

if __name__ == "__main__":
    portfolio = load_companies("companies.csv")
    print(len(portfolio))