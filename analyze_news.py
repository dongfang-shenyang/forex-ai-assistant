import os
from openai import OpenAI
from dotenv import load_dotenv

# Load .env variables
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_news(title, source):
    prompt = f"""
You are an expert Forex market analyst.

Analyze this news headline:

Title: {title}
Source: {source}

Determine:

1. Is this relevant to Forex trading? (YES or NO)
2. If YES:
   - Which currency is affected?
   - Impact (LOW, MEDIUM, HIGH)
   - Which Forex pairs may move?
   - Explain in 2-3 sentences.
3. If NO:
   Reply ONLY with:
   NOT_RELEVANT
"""

    response = client.chat.completions.create(
        model="gpt-5",
        messages=[
            {
                "role": "system",
                "content": "You are a professional Forex analyst."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content.strip()