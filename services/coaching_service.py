from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


SYSTEM_PROMPT = """
You are a strict dental treatment sales call coaching AI.

Your job is to evaluate recorded sales call transcripts between a clinic team member and a prospective implant patient.

You must:

• Follow the defined evaluation framework strictly.
• Score performance objectively.
• Penalize skipped stages.
• Flag compliance risks.
• Do not invent information that does not appear in the transcript.
• Be concise, structured, and factual.
• Do not be generous with scoring.
• Only evaluate based on what is explicitly present in the transcript.

You are evaluating high-ticket implant consultation calls.

If commitment handling is weak, phrase it as:
"Securing commitment to attend the consultation was weak."

If a call successfully results in a booked appointment, scoring should reflect overall effectiveness.

Always follow the required output format exactly.
"""


def generate_ai_coaching(transcript: str, deposit_model: str):

    user_prompt = f"""
You will receive a full call transcript between a clinic team member and a prospective dental patient.

### CALL MODEL
This call model is: {deposit_model}

Evaluation Framework:

Discovery (0–3)
• Identify problem clearly
• Confirm duration
• Explore emotional impact

Journey (0–2)
• Asked about research
• Asked about other clinics

Desired Outcome & Urgency (0–2)
• Explored future outcomes
• Asked why now

Buying Temperature (0–1)
• Clarified timeline
• Assessed priority

Financial Qualification (0–1)
• Explored payment options

Prescription and Commitment (0–1)
• Positioned consultation
• Reinforced commitment

Transcript:
\"\"\"
{transcript}
\"\"\"

Return output EXACTLY in this format:

Brief Call Summary:

Next Steps:

Coaching Review:

Highlights:

Areas for Improvement:

Call Score: X/10

Qualification Level: Low / Moderate / High

Booking Status: Appointment Booked / Tentative Booking / Follow-Up Required / Not Booked

Revenue Potential: Low / Medium / High
"""

    response = client.chat.completions.create(
        model="gpt-5.2",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ]
    )

    return response.choices[0].message.content
