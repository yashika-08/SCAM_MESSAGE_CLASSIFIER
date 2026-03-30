from flask import Flask, render_template, request, jsonify
import pickle
import os

app = Flask(__name__)

# Load model + vectorizer
model = pickle.load(open("model/model.pkl", "rb"))
vectorizer = pickle.load(open("model/vectorizer.pkl", "rb"))


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/classify", methods=["POST"])
def classify():
    data = request.get_json()
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"error": "No message provided"}), 400

    msg_lower = message.lower()

    # 🚨 RULE-BASED DETECTION
    red_flags = []
    keywords = [
        "urgent", "verify", "click", "login",
        "bank", "account", "suspended",
        "otp", "win", "prize", "free",
        ".xyz", ".ru", "lottery"
    ]

    for word in keywords:
        if word in msg_lower:
            red_flags.append(word)

    # ✅ Strong rule trigger
    if len(red_flags) >= 2:
        return jsonify({
            "verdict": "SCAM",
            "confidence": "HIGH",
            "reason": "Multiple scam indicators detected (urgency, links, or rewards).",
            "red_flags": red_flags
        })

    # 🤖 ML MODEL (fallback)
    vec = vectorizer.transform([message])
    prob = model.predict_proba(vec)[0]

    scam_prob = prob[1]
    ham_prob = prob[0]

    verdict = "SCAM" if scam_prob > 0.5 else "SAFE"
    confidence = round(max(prob) * 100)

    return jsonify({
        "verdict": verdict,
        "confidence": f"{confidence}%",
        "reason": "Prediction based on trained ML model (TF-IDF + Naive Bayes).",
        "red_flags": red_flags
    })


if __name__ == "__main__":
    app.run(debug=True)