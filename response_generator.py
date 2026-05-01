def generate_support_response(customer_message: str, category: str, faq_answer: str) -> str:
    return f"""Hi,

Thank you for reaching out. I understand your request is related to {category}.

Based on the information available, here is the recommended solution:
{faq_answer}

Please let us know if you still need help, and we will be happy to assist further.

Best,
Customer Support Team
"""
