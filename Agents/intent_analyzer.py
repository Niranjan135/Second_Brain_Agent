def detect_intent(user_input):

    text = user_input.lower()

    store_words = [
        "remember",
        "save",
        "note",
        "store"
    ]

    retrieve_words = [
        "what",
        "when",
        "where",
        "who",
        "recall"
    ]

    for word in store_words:
        if word in text:
            return "store"

    for word in retrieve_words:
        if word in text:
            return "retrieve"

    return "chat"