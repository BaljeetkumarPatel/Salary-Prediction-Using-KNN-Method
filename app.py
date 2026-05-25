from __future__ import annotations

from pathlib import Path

import joblib
import numpy as np
from flask import Flask, jsonify, request, send_from_directory


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "best_salary_model.pkl"

app = Flask(__name__)
model = joblib.load(MODEL_PATH)


@app.route("/", methods=["GET"])
def home():
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/predict", methods=["POST"])
def predict():
    payload = request.get_json(silent=True) or {}
    experience = payload.get("experience")

    if experience is None:
        return jsonify({"error": "Missing 'experience' in request body."}), 400

    try:
        years = float(experience)
    except (TypeError, ValueError):
        return jsonify({"error": "Experience must be a valid number."}), 400

    if years < 0:
        return jsonify({"error": "Experience must be non-negative."}), 400

    prediction = model.predict(np.array([[years]], dtype=float))[0]
    return jsonify({"predicted_salary": float(prediction)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
