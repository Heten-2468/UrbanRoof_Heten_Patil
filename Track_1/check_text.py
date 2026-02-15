import pypdf
import sys

try:
    reader = pypdf.PdfReader("Sample Report.pdf")
    if len(reader.pages) > 0:
        print(reader.pages[0].extract_text())
    else:
        print("No pages found.")
except Exception as e:
    print(f"Error: {e}")
