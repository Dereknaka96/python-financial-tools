from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import engine, Base, SessionLocal
from models import Company
from sqlalchemy import select

Base.metadata.create_all(bind=engine)

app = FastAPI()

class CompanyCreate(BaseModel):
    name: str
    city: str
    revenue: float

@app.get("/")
def home(): 
    return {"message": "Welcome to my first API"}

@app.get("/companies")
def get_companies(city: str | None = None):
    with SessionLocal() as session:
        query = select(Company)
        if city:
            query = query.where(Company.city == city)
        companies = session.scalars(query).all()
        return [
            {"id": c.id, "name": c.name, "city": c.city, "revenue": c.revenue}
            for c in companies
        ]

@app.get("/companies/{company_id}")
def get_company(company_id: int):
    with SessionLocal() as session:
        company = session.get(Company, company_id)
        if company is None:
            raise HTTPException(status_code=404, detail="Company not found")
        return {"id": company.id, "name": company.name, "city": company.city, "revenue": company.revenue}

@app.post("/companies")
def create_company(data: CompanyCreate):
    with SessionLocal() as session:
        new_company = Company(name=data.name, city=data.city, revenue=data.revenue)
        session.add(new_company)
        session.commit()
        session.refresh(new_company)
        return {"id": new_company.id, "name": new_company.name, "city": new_company.city, "revenue": new_company.revenue}

@app.get("/sectors")
def sectors():
    return [{"sector": "Technology"},
            {"sector": "Finance"},
            {"sector": "Psychology"}
            ]

@app.delete("/companies/{company_id}")
def delete_company(company_id: int):
    with SessionLocal() as session:
        company = session.get(Company, company_id)
        if company is None:
            raise HTTPException(status_code=404, detail="Company not found")
        session.delete(company)
        session.commit()
        return {"message": f"Company {company.name} has been deleted"}

@app.put("/companies/{company_id}")
def update_company(company_id: int, data: CompanyCreate):
    with SessionLocal() as session:
        company = session.get(Company, company_id)
        if company is None:
            raise HTTPException(status_code=404, detail="Company not found")
        company.name = data.name
        company.city = data.city
        company.revenue = data.revenue
        session.commit()
        session.refresh(company)
        return {"id": company.id, "name": company.name, "city": company.city, "revenue": company.revenue}

@app.get("/companies/{company_id}/revenue")
def get_company_revenue(company_id: int):
    with SessionLocal() as session:
        company = session.get(Company, company_id)
        if company is None: 
            raise HTTPException(status_code=404, detail="Company not found")
        return {"revenue": company.revenue}
        