import os
import json
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def analyze_call(transcript):

    developer_prompt = """
You are a dental call analysis AI.

Your job is to analyze a call transcript between a clinic team member and a prospective patient.

You must extract structured classification data only.

Be factual, neutral, and concise.
Do not invent information.

Determine:

1. call_summary (5–6 lines)
2. deposit_check ("deposit" or "non_deposit")
3. triage_call (true or false)

triage_call = true if meaningful discussion exists about:
- implants
- missing teeth
- dental symptoms
- treatment options
- dental condition

triage_call = false if the call is purely administrative.

Deposit detection rule:

Return "deposit" if refundable deposit or holding deposit is mentioned.

Return valid JSON only.
"""

    user_prompt = f"""
Transcript:
\"\"\"
{transcript}
\"\"\"

Return JSON:

{{
"call_summary": "...",
"deposit_check": "deposit or non_deposit",
"triage_call": true or false
}}
"""

    response = client.responses.create(
        model="gpt-5-nano",
        input=[
            {
                "role": "developer",
                "content": developer_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ]
    )

    result = response.output_text

    try:
        return json.loads(result)
    except:
        print("⚠️ JSON parsing failed:", result)
        return None