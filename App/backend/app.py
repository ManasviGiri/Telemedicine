from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
import joblib
import pandas as pd
from difflib import get_close_matches

# -----------------------------
# Load Model + Encoder
# -----------------------------
bundle = joblib.load("disease_model.pkl")
model = bundle["model"]
disease_encoder = bundle["encoder"]

# -----------------------------
# Load disease-specialist mapping
# -----------------------------
specialist_df = pd.read_csv("Disease_Specialists.csv")
specialist_df.columns = [c.strip().lower() for c in specialist_df.columns]
specialist_map = {
    str(d).strip().lower(): s
    for d, s in zip(specialist_df[specialist_df.columns[0]], specialist_df[specialist_df.columns[1]])
}

# -----------------------------
# Load extra disease info dataset
# -----------------------------
info_df = pd.read_csv("diseases_dataset_full.csv")
info_df.columns = [c.strip().lower() for c in info_df.columns]
print("✅ CSV Columns detected:", info_df.columns.tolist())

disease_col = next((c for c in info_df.columns if "disease" in c), None)
desc_col = next((c for c in info_df.columns if "desc" in c), None)
sym_col = next((c for c in info_df.columns if "symptom" in c), None)

if not disease_col:
    raise ValueError("❌ No disease column found in CSV!")

print(f"📌 Using columns → Disease: {disease_col}, Desc: {desc_col}, Sym: {sym_col}")

info_map = {
    str(row[disease_col]).strip().lower(): {
        "description": row.get(desc_col, "No description available") if desc_col else "No description available",
        "symptoms": row.get(sym_col, "N/A") if sym_col else "N/A"
    }
    for _, row in info_df.iterrows()
}

# -----------------------------
# Load Doctor info dataset
# -----------------------------
doctor_df = pd.read_csv("Doctors_Contact.csv")  # <-- updated file name
doctor_df.columns = [c.strip().lower() for c in doctor_df.columns]

# -----------------------------
# Flask App
# -----------------------------
app = Flask(__name__)
CORS(app)

# -----------------------------
# Prediction Endpoint
# -----------------------------
@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    mapping = {"yes": 1, "no": 0, "male": 1, "female": 0, "high": 1, "normal": 0}

    features = np.array([[ 
        mapping.get(data["fever"].lower(), 0),
        mapping.get(data["cough"].lower(), 0),
        mapping.get(data["fatigue"].lower(), 0),
        mapping.get(data["breathing"].lower(), 0),
        int(data["age"]),
        mapping.get(data["gender"].lower(), 0),
        mapping.get(data["bp"].lower(), 0),
        mapping.get(data["cholesterol"].lower(), 0)
    ]])

    prob = model.predict_proba(features)[0]
    top3_idx = np.argsort(prob)[-3:][::-1]

    results = []
    for idx in top3_idx:
        disease_name = disease_encoder.inverse_transform([idx])[0]
        disease_key = disease_name.strip().lower()
        doctor = specialist_map.get(disease_key, "General Physician")
        results.append({
            "disease": disease_name,
            "confidence": round(prob[idx] * 100, 2),
            "specialist": doctor
        })

    return jsonify(results)

# -----------------------------
# Know More Endpoint
# -----------------------------
@app.route("/know_more", methods=["GET"])
def know_more():
    disease = request.args.get("disease", "").strip().lower()
    print("\n🔍 Requested disease:", disease)

    if disease in info_map:
        print("✅ Exact match found")
        return jsonify(info_map[disease])

    close = get_close_matches(disease, info_map.keys(), n=1, cutoff=0.5)
    if close:
        print("🤏 Using fuzzy match:", close[0])
        return jsonify(info_map[close[0]])

    print("❌ No match found")
    return jsonify({
        "description": "Information not available",
        "symptoms": "N/A"
    })

# -----------------------------
# Doctor Details Endpoint
# -----------------------------
@app.route("/doctor_details", methods=["GET"])
def doctor_details():
    specialist = request.args.get("specialist", "").strip().lower()
    print("\n🔍 Requested specialist:", specialist)

    matched = doctor_df[doctor_df['speciality'].str.lower() == specialist]
    if not matched.empty:
        doctors = matched.to_dict(orient="records")
        return jsonify(doctors)

    return jsonify([{
        "doctor name": "No doctor found",
        "speciality": specialist.title(),
        "phone no": "N/A",
        "location": "N/A",
        "email": "N/A"
    }])

# -----------------------------
# Run App
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
