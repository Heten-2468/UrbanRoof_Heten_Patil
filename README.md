# UrbanRoof - AI Solutions (Tracks 1 & 2)

This repository contains two AI solutions developed for the UrbanRoof hackathon challenge.

---

## Track 1: Applied AI Builder (DDR Report Generation)
**Goal**: Convert raw Inspection & Thermal reports into a structured, client-ready "Detailed Diagnostic Report" (DDR).

### Features
- **Multimodal Analysis**: Reads text AND embedded images from PDFs.
- **Student-Friendly Code**: Simple, direct Python script.
- **7-Point Structure**: Guarantees the required output format.
- **Model**: Uses `Gemini 2.5 Flash`.

### How to Run
1. Navigate to `Track_1`:
   ```bash
   cd Track_1
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the generator:
   ```bash
   python ddr_generator.py
   ```
   *Output saved to `Generated_DDR.md`.*

### Output Example
![Track 1 Output](/assets/track1_output.png)

---

## Track 2: Lead Response Assistant
**Goal**: Analyze customer enquiries and draft safe, professional email replies.

### Features
- **Web Interface**: Clean UI built with Flask.
- **Safety Checks**: Detects if a user wants a quote without inspection.
- **Intent Analysis**: Identifies urgency and missing info.

### How to Run
1. Navigate to `Track_2`:
   ```bash
   cd Track_2
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   python app.py
   ```
4. Open browser at `http://127.0.0.1:5000`.

### App Screenshot
![Track 2 Interface](/assets/track2_ui.png)

---

## Technical Details
For a detailed explanation of system architecture, accuracy measures, and limitations, please refer to [DESIGN_REPORT.md](DESIGN_REPORT.md).
