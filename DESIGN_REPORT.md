# Technical Design Report

## Track 1: DDR Generator (Applied AI Builder)

### a. How your system works
The system is a Python-based utility that automates the creation of Detailed Diagnostic Reports (DDR).
1.  **Input Processing**: It accepts PDF Inspection Reports and Thermal Imaging Reports.
2.  **Extraction**: Uses `pypdf` to extract raw text and embedded images (thermal photos, diagrams) from the documents.
3.  **Multimodal Synthesis**: It constructs a massive context window prompt containing *all* extracted text and images.
4.  **AI Generation**: This payload is sent to **Google Gemini 2.5 Flash**. The model correlates the visual data (thermal anomalies) with the textual observations (dampness locations) to diagnose root causes.
5.  **Output**: The model generates a structured Markdown report strictly adhering to the 7-point format.

### b. How you ensured accuracy and reliability
-   **Long-Context Window**: Instead of RAG (Retrieval Augmented Generation), which can "miss" context, we feed the *entire* document set to Gemini. This ensures the model sees every detail.
-   **Strict Prompting**: The system uses a "Role-Based" and "Constraint-Driven" prompt. It is explicitly forbidden from inventing facts ("hallucinating") and is forced to write "Not Available" for missing data.
-   **Hardcoded Structure**: The output format (Sections 1-7) is enforced in the prompt, ensuring every report looks identical in structure.

### c. Known limitations
-   **Scanned PDFs**: The current text extraction relies on the PDF having a text layer. Purely scanned image-based PDFs would require an additional OCR (Optical Character Recognition) step.
-   **Image Context**: While we extract images, their precise location on a page relative to text is sometimes lost in extraction, requiring the AI to infer context from captions or surrounding text.

### d. What you would improve with more time
-   **OCR Integration**: Add `pytesseract` or Google Vision API to handle scanned/handwritten reports.
-   **Interactive Review UI**: Build a Streamlit/Flask UI for Track 1 (like Track 2) to allow human auditors to tweak the report before saving.
-   **Batch Processing**: Enable processing of folders containing hundreds of reports at once.

---

## Track 2: Lead Response Assistant

### a. How your system works
The system is a Flask-based Web Application that acts as a first-line support agent.
1.  **User Interface**: A clean HTML/CSS frontend allows staff to paste customer enquiries.
2.  **Dual-Step AI Pipeline**:
    *   **Step 1 (Analysis)**: Gemini analyzes the text to determine Intent (Leak/Quote/General), Urgency, and Missing Info.
    *   **Step 2 (Drafting)**: Using the analysis from Step 1, it drafts a polite, professional email.
3.  **Safety Layer**: A programmatic check ensures that if the customer asks for a "Quote," the AI strictly replies that an "Inspection is required first" (preventing blind pricing).

### b. How you ensured accuracy and reliability
-   **Chain-of-Thought**: We separate "Analysis" from "Drafting". By forcing the model to first "think" (identify intent/urgency) and output that logic, the subsequent draft is much more grounded and accurate.
-   **Safety Rails**: The prompt explicitly forbids diagnosing root causes definitively from text alone, preventing liability issues.

### c. Known limitations
-   **No memory**: The current system treats every request as isolated; it does not remember previous emails from the same customer (Stateless).
-   **No Knowledge Base**: It relies on general roofing knowledge. It doesn't know UrbanRoof's specific pricing list or technician availability.

### d. What you would improve with more time
-   **RAG Integration**: Connect it to UrbanRoof's specific formatting guidelines and past successful email examples.
-   **CRM Integration**: Automatically log the lead and the drafted response into a CRM (like Salesforce or HubSpot).
-   **Email Automation**: Add a "Send" button that connects to Gmail/Outlook APIs to send the draft directly.
