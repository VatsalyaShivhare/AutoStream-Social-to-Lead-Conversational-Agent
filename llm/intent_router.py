def detect_intent(message: str) -> str:
    msg = message.lower()

    # Thank-you intent
    if any(word in msg for word in ["thank", "thanks", "thank you"]):
        return "thanks"

    # Greeting intent
    if any(word in msg for word in ["hi", "hello", "hey"]):
        return "greeting"

    # High intent (ready to sign up)
    if any(word in msg for word in ["try", "start", "sign up", "buy", "pro plan"]):
        return "high_intent"

    # Product inquiry
    if any(word in msg for word in ["price", "pricing", "cost", "plan", "feature"]):
        return "product_inquiry"

    return "product_inquiry"
