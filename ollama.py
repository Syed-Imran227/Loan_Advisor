import os
import google.generativeai as genai

# Configure Gemini API
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

def format_prompt(user_data):
    # You can customize this more depending on the fields you need
    return f"""
    Provide financial advice for a person with the following details:
    - Name: {user_data.get('name')}
    - Age: {user_data.get('age')}
    - Occupation: {user_data.get('occupation')}
    - Annual Income: {user_data.get('annualIncome')}
    - Loan Amount: {user_data.get('loanAmount')}
    - Loan Purpose: {user_data.get('loanPurpose')}
    - Credit Score: {user_data.get('creditScore')}
    - Existing Debt: {user_data.get('existingDebt')}
    - Monthly Expenses: {user_data.get('monthlyExpenses')}
    - Savings: {user_data.get('savings')}
    - Loan Type: {user_data.get('loanType')}
    - Repayment Structure: {user_data.get('repaymentStructure')}
    - Risk Tolerance: {user_data.get('riskTolerance')}
    """

def query_ollama(prompt):
    """Query Gemini 2.5 Flash model for financial advice"""
    try:
        if not GEMINI_API_KEY:
            return "⚠️ Error: GEMINI_API_KEY environment variable not set. Please configure it in Render."
        
        # Initialize Gemini 2.5 Flash model
        model = genai.GenerativeModel('gemini-2.0-flash-exp')
        
        # Generate response
        response = model.generate_content(prompt)
        
        return response.text
    except Exception as e:
        return f"⚠️ Error calling Gemini API: {str(e)}"

