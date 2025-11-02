# parser.py
import pdfplumber, re, json, os

STATEMENTS_DIR = "statements"
RESULTS_DIR = "results"
OUTPUT_FILE = os.path.join(RESULTS_DIR, "parsed_data.json")

def extract_text_from_pdf(filepath):
    text = ""
    with pdfplumber.open(filepath) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

def identify_bank(text):
    txt = text.lower()
    if "hdfc" in txt: return "HDFC Bank"
    if "icici" in txt: return "ICICI Bank"
    if "sbi card" in txt or "sbi" in txt: return "SBI Card"
    if "axis" in txt: return "Axis Bank"
    if "american express" in txt or "amex" in txt: return "American Express"
    return "Unknown"

def find_last4(text):
    m = re.search(r"(?:X{2,4}[-\s]?\d{4}|\b\d{4}\b)", text)
    return m.group(0) if m else "Not Found"

def find_statement_period(text):
    m = re.search(r"\b(\d{1,2}\s+[A-Za-z]{3,}\s+\d{4})\s*(?:to|-|–)\s*(\d{1,2}\s+[A-Za-z]{3,}\s+\d{4})", text, re.IGNORECASE)
    if m:
        return f"{m.group(1)} to {m.group(2)}"
    return "Not Found"

def find_due_date(text):
    m = re.search(r"(?:Due Date[:\s]*|Payment Due Date[:\s]*)(\d{1,2}\s+[A-Za-z]{3,}\s+\d{4})", text, re.IGNORECASE)
    if m: return m.group(1)
    m2 = re.search(r"\bDue[:\s]*(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})", text, re.IGNORECASE)
    if m2: return m2.group(1)
    return "Not Found"

def find_total_amount_due(text):
    m = re.search(r"(?:Total Amount Due|Total Amount|Amount Due)[:\s]*([₹Rs.\$]?\s*[\d,]+(?:\.\d{2})?)", text, re.IGNORECASE)
    if m:
        return m.group(1).strip()
    m2 = re.search(r"(?:Current Outstanding|Outstanding Balance)[:\s]*([₹Rs.\$]?\s*[\d,]+(?:\.\d{2})?)", text, re.IGNORECASE)
    if m2:
        return m2.group(1).strip()
    return "Not Found"

def parse_file(path):
    text = extract_text_from_pdf(path)
    bank = identify_bank(text)
    return {
        "File": os.path.basename(path),
        "Bank": bank,
        "Card_Last4": find_last4(text),
        "Statement_Period": find_statement_period(text),
        "Payment_Due_Date": find_due_date(text),
        "Total_Amount_Due": find_total_amount_due(text),
    }

def main():
    os.makedirs(RESULTS_DIR, exist_ok=True)
    results = []
    for fname in os.listdir(STATEMENTS_DIR):
        if not fname.lower().endswith(".pdf"):
            continue
        path = os.path.join(STATEMENTS_DIR, fname)
        print(f"Processing: {fname}")
        try:
            parsed = parse_file(path)
            results.append(parsed)
        except Exception as e:
            print(f"Error processing {fname}: {e}")

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4, ensure_ascii=False)
    print(f"\n✅ Done. Results saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
