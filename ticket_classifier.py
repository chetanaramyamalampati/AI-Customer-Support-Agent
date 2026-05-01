def classify_ticket(message: str) -> str:
    text = message.lower()
    if any(word in text for word in ["refund", "payment", "invoice", "charge"]):
        return "Billing"
    if any(word in text for word in ["password", "login", "account", "email"]):
        return "Account"
    if any(word in text for word in ["bug", "error", "crash", "not working"]):
        return "Technical"
    return "General"
