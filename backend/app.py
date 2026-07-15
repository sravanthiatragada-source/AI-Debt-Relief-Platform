from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

from database import engine, get_db
from models import Base
import schemas
import crud
from ai import (
    get_settlement_recommendation,
    generate_negotiation_letter,
    get_financial_analysis
)
# Create all database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Powered Debt Relief & Financial Recovery Platform"
    }


@app.post("/loan")
def create_loan(loan: schemas.LoanCreate, db: Session = Depends(get_db)):
    return crud.create_loan(db, loan)

@app.get("/loans")
def get_all_loans(db: Session = Depends(get_db)):
    return crud.get_all_loans(db)

@app.get("/loan/{loan_id}")
def get_loan_by_id(loan_id: int, db: Session = Depends(get_db)):
    return crud.get_loan_by_id(db, loan_id)
@app.put("/loan/{loan_id}")
def update_loan(loan_id: int, loan: schemas.LoanCreate, db: Session = Depends(get_db)):
    return crud.update_loan(db, loan_id, loan)
@app.delete("/loan/{loan_id}")
def delete_loan(loan_id: int, db: Session = Depends(get_db)):
    return crud.delete_loan(db, loan_id)
@app.get("/ai/recommendation/{loan_id}")
def ai_recommendation(loan_id: int, db: Session = Depends(get_db)):
    loan = crud.get_loan_by_id(db, loan_id)

    if loan is None:
        return {"error": "Loan not found"}

    prompt = f"""
    Borrower Name: {loan.borrower_name}
    Loan Amount: {loan.loan_amount}
    EMI: {loan.emi}
    Duration: {loan.duration} months
    Monthly Income: {loan.monthly_income}

    Suggest a debt settlement recommendation in simple language.
    """

    recommendation = get_settlement_recommendation(prompt)

    return {
        "loan_id": loan.id,
        "recommendation": recommendation
    }

@app.get("/ai/analysis/{loan_id}")
def financial_analysis(loan_id: int, db: Session = Depends(get_db)):
    loan = crud.get_loan_by_id(db, loan_id)

    if loan is None:
        return {"error": "Loan not found"}

    prompt = f"""
    Analyze this borrower's financial condition.

    Borrower Name: {loan.borrower_name}
    Loan Amount: {loan.loan_amount}
    EMI: {loan.emi}
    Duration: {loan.duration} months
    Monthly Income: {loan.monthly_income}

    Provide:
    1. Debt-to-income ratio
    2. Financial risk level
    3. Suggestions for improving financial health

    Keep the response simple and easy to understand.
    """

    analysis = get_financial_analysis(prompt)

    return {
        "loan_id": loan.id,
        "analysis": analysis
    }
@app.get("/ai/letter/{loan_id}")
def ai_letter(loan_id: int, db: Session = Depends(get_db)):
    loan = crud.get_loan_by_id(db, loan_id)

    if loan is None:
        return {"error": "Loan not found"}

    prompt = f"""
    Write a professional debt settlement request letter.

    Borrower Name: {loan.borrower_name}
    Loan Amount: {loan.loan_amount}
    Monthly EMI: {loan.emi}
    Loan Duration: {loan.duration} months
    Monthly Income: {loan.monthly_income}

    The letter should be polite, professional and request a loan settlement due to financial hardship.
    """

    letter = generate_negotiation_letter(prompt)

    return {
        "loan_id": loan.id,
        "letter": letter
    }
@app.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):
    return crud.get_dashboard_data(db)