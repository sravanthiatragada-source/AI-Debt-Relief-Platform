from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Loan(Base):
    __tablename__ = "loans"

    id = Column(Integer, primary_key=True, index=True)
    borrower_name = Column(String)
    loan_amount = Column(Float)
    emi = Column(Float)
    duration = Column(Integer)
    monthly_income = Column(Float)