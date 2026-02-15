# Lead Response Assistant (Track 2)

An AI workflow that reads customer enquiries and drafts helpful, safe replies using **Flask** and **Gemini 2.5 Flash**.

## Features
- **Intent Detection**: Identifies urgency and core issues.
- **Safety Rails**: Prevents "sight-unseen" quotes.
- **Web UI**: Simple, clean interface for demonstration.

## Setup

1. **Install Dependencies**:
   ```bash
   pip install flask google-generativeai python-dotenv
   ```

2. **Set API Key**:
   Ensure `Track_2/.env` has your key:
   ```
   GEMINI_API_KEY=AIza...
   ```

## Usage

1. Run the app:
   ```bash
   python app.py
   ```
2. Open your browser to: `http://127.0.0.1:5000`

## How it Works
1. Frontend sends text to `/generate` endpoint.
2. Backend calls Gemini to analyze intent and draft a response.
3. Results are displayed side-by-side.
