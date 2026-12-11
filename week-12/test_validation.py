from validation import validate_company 

def test_valid_company(): 
    assert validate_company({"name": "Acme", "revenue": 1000, "ebitda": 120, "debt": 300}) == []

def test_missing_fields(): 
    assert validate_company({"name": "Beta", "revenue": 500}) == ['Missing field: ebitda', 'Missing field: debt']

def test_wrong_type(): 
    assert validate_company({"name": "Gamma", "revenue": "abc", "ebitda": 50, "debt": 10}) == ['revenue must be a number']

def test_business_rules(): 
    assert len(validate_company({"name": "Delta", "revenue": -100, "ebitda": 50, "debt": -20})) == 3
