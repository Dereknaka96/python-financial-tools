def validate_company(company):
    problems = []
    for field in ["name", "revenue", "ebitda", "debt"]:
        if field not in company: 
            problems.append(f"Missing field: {field}")
    for field in ["revenue", "ebitda", "debt"]:
        if field in company and not isinstance(company[field], (float, int)):
            problems.append(f"{field} must be a number")
    if problems:
        return problems
    if company["revenue"] < 0:
        problems.append("Revenue cannot be negative")
    if company["debt"] < 0:
        problems.append("Debt cannot be negative")
    if company["ebitda"] > company["revenue"]:
        problems.append("Ebitda cannot exceed revenue")
    return problems

if __name__ == "__main__":
    print(validate_company({"name": "Acme", "revenue": 1000, "ebitda": 120, "debt": 300}))
    print(validate_company({"name": "Beta", "revenue": 500}))
    print(validate_company({"name": "Gamma", "revenue": "abc", "ebitda": 50, "debt": 10}))
    print(validate_company({"name": "Delta", "revenue": -100, "ebitda": 50, "debt": -20}))
