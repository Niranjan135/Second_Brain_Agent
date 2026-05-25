from Agents.rag_agent import generate_response


def should_store_memory(user_input):

    prompt = f"""
You are an AI that decides if a message contains important personal information
that should be stored as memory.

Store memories like:
- dates
- events
- reminders
- personal information
- goals
- plans

User message:
{user_input}

Answer ONLY with:
YES
or
NO
"""

    decision = generate_response(prompt, [])

    decision = decision.strip().upper()

    return decision == "YES"