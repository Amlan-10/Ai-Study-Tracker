# import google.generativeai as genai
from dotenv import load_dotenv
import os
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
# genai.configure(api_key="YOUR_GEMINI_API_KEY")

model = genai.GenerativeModel("gemini-3-flash-preview")

def generate_feedback(data):

    prompt = f"""
    You are a strict mentor helping a developer switch to a product-based company (15-20 LPA).

    User Routine:
    - 2 hrs DSA daily
    - 3 SQL questions daily
    - Learning Python
    - Weak in System Design

    Study Logs:
    {data}

    Give output in this EXACT format:

    Score: <number out of 100>

    Progress:
    ...

    Weak Areas:
    ...

    Next Actions:
    1.
    2.
    3.

    Feedback:
    ...
    """

    response = model.generate_content(prompt)
    return response.text