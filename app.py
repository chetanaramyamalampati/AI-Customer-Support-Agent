import streamlit as st
import pandas as pd
from src.ticket_classifier import classify_ticket
from src.faq_retriever import retrieve_faq_answer
from src.response_generator import generate_support_response

st.set_page_config(page_title="AI Customer Support Agent", layout="wide")

st.title("AI Customer Support Agent")

faq_file = st.file_uploader("Upload FAQ CSV", type=["csv"])
customer_message = st.text_area("Customer Message", height=150)

if faq_file:
    faq_df = pd.read_csv(faq_file)
else:
    faq_df = pd.DataFrame({
        "question": ["How do I reset my password?", "How do I request a refund?"],
        "answer": ["Go to Settings and click Reset Password.", "Open a billing ticket with your order ID."]
    })

if st.button("Analyze Ticket"):
    if not customer_message:
        st.warning("Please enter a customer message.")
    else:
        category = classify_ticket(customer_message)
        faq_answer = retrieve_faq_answer(customer_message, faq_df)
        response = generate_support_response(customer_message, category, faq_answer)

        st.metric("Ticket Category", category)
        st.subheader("Suggested FAQ Answer")
        st.write(faq_answer)
        st.subheader("Draft Response")
        st.write(response)
