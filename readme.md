# Credit Card Statement Parser
Internship Assignment – kavya_70552200091

# Objective

This project extracts key financial data points from credit card statements (PDFs) issued by five major banks.
It demonstrates document parsing, pattern recognition, and data extraction using Python.

# Features

Supports 5 major issuers: HDFC, ICICI, SBI, Axis, and American Express

Extracts 5 key data points:

Card Number (last 4 digits)

Statement Period

Payment Due Date

Total Amount Due

Current Outstanding Balance

Handles varied real-world PDF layouts

Outputs structured JSON results for analysis or UI display

# Project Structure

kavya_70552200091/
├── statements/          ← input PDF statements  
├── results/             ← extracted JSON results  
├── parser.py            ← main parsing logic  
├── app.py               ← optional Streamlit demo  
└── README.md            ← documentation

⚙️ Setup & Usage
Prerequisites

Install required libraries:
pip install PyPDF2 streamlit

Run the Parser
python parser.py
 Output: results/parsed_data.json

 (Optional) Run Demo UI
streamlit run app.py

Implementation Details

Uses PyPDF2 for text extraction from PDFs

Applies Regular Expressions (regex) to locate target fields

Supports flexible statement formats with minor variations

Stores structured output in JSON for easy inspection

# Sample Output
[
  {
    "Bank": "HDFC",
    "Card Number": "XXXX-1234",
    "Statement Period": "01-Oct-2024 to 31-Oct-2024",
    "Payment Due Date": "20-Nov-2024",
    "Total Amount Due": "12,345.67",
    "Current Outstanding": "5,678.00"
  }
]

