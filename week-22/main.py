from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class CompanyCreate(BaseModel):
    name: str
    city: str
    revenue: float

companies_db = [{"id": 1, "name": "Derek Co", "city": "Lima", "revenue": 1000},
                {"id": 2, "name": "Kelly Co", "city": "Queretaro", "revenue": 2000},
                {"id": 3, "name": "Ceci Co", "city": "Tokyo", "revenue": 3000}
                ]

@app.get("/")
def home(): 
    return {"message": "Welcome to my first API"}

@app.get("/companies")
def companies(city: str | None = None):
    if city is None:
        return companies_db
    else:
        results = []
        for company in companies_db:
            if company["city"] == city:
                results.append(company)
        return results

@app.get("/companies/{company_id}")
def get_company(company_id: int):
    for company in companies_db: 
        if company["id"] == company_id:
            return company
    raise HTTPException(status_code=404, detail="Company not found")

@app.post("/companies")
def create_company(company: CompanyCreate):
    new_id = max(c["id"] for c in companies_db) + 1
    new_company = company.model_dump()
    new_company["id"] = new_id
    companies_db.append(new_company)
    return new_company

@app.get("/sectors")
def sectors():
    return [{"sector": "Technology"},
            {"sector": "Finance"},
            {"sector": "Psychology"}
            ]

@app.delete("/companies/{company_id}")
def delete_company(company_id: int):
    for company in companies_db:
        if company["id"] == company_id:
            companies_db.remove(company)
            return f"{company} has been deleted"
    raise HTTPException(status_code=404, detail="Company not found")

@app.put("/companies/{company_id}")
def update_company(company_id: int, data: CompanyCreate):
    for company in companies_db: 
        if company["id"] == company_id:
            company["name"] = data.name
            company["city"] = data.city
            company["revenue"] = data.revenue
            return company
    raise HTTPException(status_code=404, detail="Company not found")