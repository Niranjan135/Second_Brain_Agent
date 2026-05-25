from Agents.intent_analyzer import detect_intent
from Agents.memory_agent import store_memory, retrieve_memories
from Agents.rag_agent import generate_response


def handle_user_query(user_input):

    intent = detect_intent(user_input)

    if intent == "store":
        store_memory(user_input)
        return "🧠 Memory stored."

    memories = retrieve_memories(user_input)

    response = generate_response(user_input, memories)

    return response