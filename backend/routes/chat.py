import re
from utils.nlp import extract_company

def handle_chat(user_input):
    company = extract_company(user_input)

    if not company:
        return {"response": "Please specify a company name."}

    if "news" in user_input.lower():
        return {"intent": "news", "endpoint": f"/news/{company}"}
    elif "predict" in user_input.lower() or "trend" in user_input.lower():
        return {"intent": "predict", "endpoint": f"/predict/{company}"}
    elif "stock" in user_input.lower() or "price" in user_input.lower():
        return {"intent": "stock", "endpoint": f"/stock/{company}"}
    else:
        return {"response": f"Fetching details for {company}..."}
