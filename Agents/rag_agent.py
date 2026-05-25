from groq import Groq
from Agents.config import GROQ_API_KEY, LLM_MODEL

client = Groq(api_key=GROQ_API_KEY)


def generate_response(user_query, memories):

    context = "\n".join(memories)

    prompt = f"""
You are a personal AI memory assistant.

Use the following stored memories to answer the user if relevant.

Memories:
{context}

User question:
{user_query}
"""

    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content