import google.generativeai as genai

genai.configure(api_key="AIzaSyAhaOp_nU0rusXpBRe_ardabxIssiAwx5A")

def generate_report(data):
    model = genai.GenerativeModel("gemini-pro")

    prompt = f"""
    Generate a Detailed Diagnostic Report (DDR) with:

    1. Property Issue Summary
    2. Area-wise Observations
    3. Probable Root Cause
    4. Severity Assessment (with reasoning)
    5. Recommended Actions
    6. Additional Notes
    7. Missing Information

    Rules:
    - Do NOT assume missing data
    - If missing → write "Not Available"
    - Use simple language

    Data:
    {data}
    """

    response = model.generate_content(prompt)
    return response.text