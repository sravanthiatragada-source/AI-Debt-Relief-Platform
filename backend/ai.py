import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load variables from .env
load_dotenv()

# Read API key
api_key = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=api_key)

# Create model
model = genai.GenerativeModel("gemini-2.5-flash")


def get_settlement_recommendation(prompt):
    response = model.generate_content(prompt)
    return response.text
def generate_negotiation_letter(prompt):
    response = model.generate_content(prompt)
    return response.text
def get_financial_analysis(prompt):
    response = model.generate_content(prompt)
    return response.text