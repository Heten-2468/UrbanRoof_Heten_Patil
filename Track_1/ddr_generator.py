import os
import pypdf
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def get_text(pdf):
    try:
        reader = pypdf.PdfReader(pdf)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    except:
        return ""

def get_images(pdf):
    images = []
    try:
        reader = pypdf.PdfReader(pdf)
        for page in reader.pages:
            for img in page.images:
                try:
                    images.append({
                        "mime_type": "image/png",
                        "data": img.data
                    })
                except:
                    pass
    except:
        pass
    return images

def main():
    insp_file = "Data/Sample Report.pdf"
    therm_file = "Data/Thermal Images.pdf"
    
    print("Reading files...")
    insp_text = get_text(insp_file)
    therm_text = get_text(therm_file)
    
    insp_imgs = get_images(insp_file)
    therm_imgs = get_images(therm_file)
    
    model = genai.GenerativeModel("models/gemini-2.5-flash")
    
    prompt = """
    Generate a Main DDR based on these reports.
    
    Output Requirements (DDR Structure):
    1. Property Issue Summary
    2. Area-wise Observations
    3. Probable Root Cause
    4. Severity Assessment (with reasoning)
    5. Recommended Actions
    6. Additional Notes
    7. Missing or Unclear Information (explicitly mention "Not Available" if needed)
    
    Important Rules:
    - Do NOT invent facts not present in the documents.
    - If information conflicts -> mention the conflict.
    - If information is missing -> write "Not Available".
    - Use simple, client-friendly language.
    - Avoid unnecessary technical jargon.
    - Combine visual observations and thermal data logically.
    """
    
    content = [prompt, "Inspection Report:", insp_text, *insp_imgs[:15], "Thermal Report:", therm_text, *therm_imgs[:15]]
    
    try:
        print("Generating report...")
        response = model.generate_content(content)
        with open("Generated_DDR.md", "w", encoding="utf-8") as f:
            f.write(response.text)
        print("Done. Saved to Generated_DDR.md")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
