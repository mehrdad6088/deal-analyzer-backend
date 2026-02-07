from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Deal(BaseModel):
    price: float
    rent: float
    expenses: float

@app.get("/")
def home():
    return {"message": "Backend is alive"}

@app.post("/analyze")
def analyze_deal(deal: Deal):
    cashflow = deal.rent - deal.expenses
    verdict = "GOOD DEAL" if cashflow > 300 else "BAD DEAL"
    return {
        "cashflow": cashflow,
        "verdict": verdict
    }
