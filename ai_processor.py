import google.generativeai as genai

genai.configure(api_key="AIzaSyAhaOp_nU0rusXpBRe_ardabxIssiAwx5A")

def extract_data(text):
    model = genai.GenerativeModel("gemini-pro")

    prompt = f"""
    Extract:
    - Area
    - Issue
    - Observation
    - Temperature (if available)

    Return in JSON format.

    Text:
    {text}
    """

    response = model.generate_content(prompt)
    return response.text