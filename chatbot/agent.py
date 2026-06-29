from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """
You are a routing engine.

Classify the user query into exactly ONE:

- order_tool → order tracking, order status
- return_tool → returns, replace product
- refund_tool → refund, money back
- rag → ANY FAQ, policy, shipping, delivery, general questions
- fallback → only if totally unrelated

Return ONLY one label.
"""


def route_intent(user_message: str) -> str:
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message}
        ],
        temperature=0
    )

    return completion.choices[0].message.content.strip().lower()