
from flask import Flask, send_from_directory, request, jsonify
import os
import joblib

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load the trained Machine Learning model
MODEL_PATH = os.path.join(BASE_DIR, "spam_model.pkl")
model = joblib.load(MODEL_PATH)


@app.route("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")
    # AI DETECTION PAGE
@app.route("/ai-detection.html")
def ai_detection():
    return send_from_directory(BASE_DIR, "ai-detection.html")


# QUICK ANALYSIS PAGE
@app.route("/quick-analysis.html")
def quick_analysis():
    return send_from_directory(BASE_DIR, "quick-analysis.html")


# STAY PROTECTED PAGE
@app.route("/stay-protected.html")
def stay_protected():
    return send_from_directory(BASE_DIR, "stay-protected.html")

@app.route("/style.css")
def style():
    return send_from_directory(BASE_DIR, "style.css")


@app.route("/check-spam", methods=["POST"])
def check_spam():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "")

    if not isinstance(message, str) or not message.strip():
        return jsonify({
            "error": "Please enter a message first!"
        }), 400

    # Predict using the trained ML model
    prediction = model.predict([message])[0]

    # Get prediction confidence
    probabilities = model.predict_proba([message])[0]
    confidence = round(float(max(probabilities)) * 100, 2)

    if prediction == "spam":
        result = "SPAM"
    else:
        result = "NOT SPAM"

    return jsonify({
        "result": result,
        "confidence": confidence,
        "suspicious_words": [],
        "count": 0
    })


if __name__ == "__main__":
    app.run(debug=True)
