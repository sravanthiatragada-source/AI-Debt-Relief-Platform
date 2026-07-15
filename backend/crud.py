from sqlalchemy.orm import Session
from sqlalchemy import func
import models
import schemas


def create_loan(db: Session, loan: schemas.LoanCreate):
    new_loan = models.Loan(
        borrower_name=loan.borrower_name,
        loan_amount=loan.loan_amount,
        emi=loan.emi,
        duration=loan.duration,
        monthly_income=loan.monthly_income
    )

    db.add(new_loan)
    db.commit()
    db.refresh(new_loan)

    return new_loan

def get_all_loans(db: Session):
    return db.query(models.Loan).all()

def get_loan_by_id(db: Session, loan_id: int):
    return db.query(models.Loan).filter(models.Loan.id == loan_id).first()

def update_loan(db: Session, loan_id: int, loan: schemas.LoanCreate):
    existing_loan = db.query(models.Loan).filter(models.Loan.id == loan_id).first()

    if existing_loan:
        existing_loan.borrower_name = loan.borrower_name
        existing_loan.loan_amount = loan.loan_amount
        existing_loan.emi = loan.emi
        existing_loan.duration = loan.duration
        existing_loan.monthly_income = loan.monthly_income

        db.commit()
        db.refresh(existing_loan)

    return existing_loan
def delete_loan(db: Session, loan_id: int):
    loan = db.query(models.Loan).filter(models.Loan.id == loan_id).first()

    if loan:
        db.delete(loan)
        db.commit()

    return {"message": "Loan deleted successfully"}
def get_dashboard_data(db: Session):
    total_loans = db.query(models.Loan).count()

    total_loan_amount = db.query(
        func.sum(models.Loan.loan_amount)
    ).scalar() or 0

    average_emi = db.query(
        func.avg(models.Loan.emi)
    ).scalar() or 0

    average_monthly_income = db.query(
        func.avg(models.Loan.monthly_income)
    ).scalar() or 0

    return {
        "total_loans": total_loans,
        "total_loan_amount": total_loan_amount,
        "average_emi": round(average_emi, 2),
        "average_monthly_income": round(average_monthly_income, 2)
    }