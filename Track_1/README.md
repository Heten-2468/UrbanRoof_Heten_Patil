# DDR Generator (Track 1)

This tool automates the creation of a **Detailed Diagnostic Report (DDR)** from raw Inspection and Thermal reports.

## Architecture
- **Input**: `Sample Report.pdf` and `Thermal Images.pdf`.
- **Processing**:
  - Uses **PyMuPDF** to convert every PDF page into a high-resolution image.
  - Sends these images to a **Multimodal LLM** (OpenAI GPT-4o or similar) to visually analyze defects and thermal anomalies.
- **Output**: A structured Markdown report (`Generated_DDR.md`).

## Setup

1. **Install Dependencies**:
   ```bash
   pip install pypdf google-generativeai python-dotenv
   ```

2. **Set API Key**:
   You must set your Google Gemini API key as an environment variable in a `.env` file or directly in the shell.
   ```powershell
   $env:GEMINI_API_KEY="AIza..."
   ```

## Usage

Run the script:
```bash
python ddr_generator.py
```

- **Mock Mode**: If no API key is set, the script runs in "Simulation Mode".
- **Real Mode**: With a valid `GEMINI_API_KEY`, it generates the full analysis using **Gemini 2.5 Flash**.

## Approach Verification
- **Strategy**: We use **Multimodal Long-Context Prompting** with Gemini 2.5 Flash.
- **Why Gemini 2.5 Flash?** It balances performance with higher rate limits, while still offering a massive context window (1M+ tokens). This allows us to feed in the *entire* raw text and all extracted images from both reports without any lossy retrieval (RAG) steps.
- **Extraction**: We use `pypdf` to extract text and embedded thermal images/diagrams.
