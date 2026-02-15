
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)

MODEL_NAME = "models/gemini-2.5-flash"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    if not api_key:
        return jsonify({"error": "API Key not found in .env"}), 500

    data = request.json
    customer_text = data.get('enquiry', '')

    try:
        model = genai.GenerativeModel(MODEL_NAME)
        
        # 1. Analyze
        analysis_prompt = f"""
        Analyze this customer enquiry for a roofing/maintenance company.
        
        Enquiry: "{customer_text}"
        
        Identify:
        1. Core Intent
        2. Urgency
        3. Missing Information
        4. Safety Check (Is user asking for quote without inspection?)
        
        Output format: Concise text summary.
        """
        analysis_response = model.generate_content(analysis_prompt)
        analysis_text = analysis_response.text

        # 2. Reply
        reply_prompt = f"""
        You are a helpful customer support AI for "UrbanRoof".
        Enquiry: "{customer_text}"
        Analysis: {analysis_text}
        
        Draft a professional reply email.
        - Empathize.
        - Ask for 1-2 clarifying details if needed.
        - If asking for a quote, explain site visit policy.
        - Propose a diagnostic visit.
        """
        reply_response = model.generate_content(reply_prompt)
        
        return jsonify({
            "reply": reply_response.text,
            "analysis": analysis_text
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("Starting Flask app on http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
