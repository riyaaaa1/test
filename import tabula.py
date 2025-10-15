import pdfplumber
import pandas as pd

pdf_file = "/Users/riyashrestha/Downloads/Clients Details confidential - Sheet 1.pdf"
tables = []

with pdfplumber.open(pdf_file) as pdf:
    for page in pdf.pages:
        table = page.extract_table()
        if table:
            df = pd.DataFrame(table[1:], columns=table[0])  # first row as header
            tables.append(df)

# Save to Excel
with pd.ExcelWriter("output.xlsx") as writer:
    for i, df in enumerate(tables):
        df.to_excel(writer, sheet_name=f"Table_{i+1}", index=False)

print("✅ PDF converted to Excel successfully!")
