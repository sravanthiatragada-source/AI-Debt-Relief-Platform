from pydantic import BaseModel

class LoanCreate(BaseModel):
    borrower_name: str
    loan_amount: float
    emi: float
    duration: int
    monthly_income: float