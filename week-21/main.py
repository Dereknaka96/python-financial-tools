from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home(): 
    return {"message": "Welcome to my first API"}


@app.get("/companies")
def companies():
    return [{"name": "Derek Co", "city": "Lima", "revenue": 1000},
            {"name": "Kelly Co", "city": "Queretaro", "revenue": 2000},
            {"name": "Ceci Co", "city": "Tokyo", "revenue": 3000}
            ]