import os
import pypdf

def extract_text(pdf_path):
    print(f"--- Extracting from {os.path.basename(pdf_path)} ---")
    try:
        reader = pypdf.PdfReader(pdf_path)
        text = ""
        for i, page in enumerate(reader.pages):
            page_text = page.extract_text()
            print(f"Page {i+1}:")
            print(page_text[:500] + "..." if len(page_text) > 500 else page_text)
            text += page_text + "\n"
        return text
    except Exception as e:
        print(f"Error reading {pdf_path}: {e}")
        return ""

base_dir = r"c:\Users\heten\OneDrive\Desktop\Urbanroof\Track_1"
files = ["Sample Report.pdf", "Thermal Images.pdf", "Main DDR.pdf"]

for f in files:
    path = os.path.join(base_dir, f)
    if os.path.exists(path):
        extract_text(path)
    else:
        print(f"File not found: {path}")
