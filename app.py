import streamlit as st
from parser import extract_text_from_pdf, identify_bank, find_last4, find_statement_period, find_due_date, find_total_amount_due

st.title("💳 Credit Card Statement Parser")
uploaded_file = st.file_uploader("Upload Credit Card Statement PDF", type=["pdf"])

if uploaded_file:
    text = extract_text_from_pdf(uploaded_file)
    st.subheader("Detected Bank")
    st.write(identify_bank(text))
    st.subheader("Extracted Data")
    st.json({
        "Card_Last4": find_last4(text),
        "Statement_Period": find_statement_period(text),
        "Payment_Due_Date": find_due_date(text),
        "Total_Amount_Due": find_total_amount_due(text)
    })
