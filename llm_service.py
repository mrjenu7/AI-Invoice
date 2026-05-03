import requests

API_URL = "https://openrouter.ai/api/v1/chat/completions"
API_KEY = "your_api_key_here"

def extract_invoice_data(text):

    prompt = f"""
Extract structured data from this invoice text:

{text}

Return:
- Company Name
- Date
- Total Amount
- List of Items (if available)

Format clearly.
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}]
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    result = response.json()

    return result["choices"][0]["message"]["content"]