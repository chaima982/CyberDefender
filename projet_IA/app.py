from flask import Flask, render_template, request, jsonify
import numpy as np
import pickle
import warnings
from sklearn.exceptions import InconsistentVersionWarning

warnings.filterwarnings("ignore", category=InconsistentVersionWarning)

app = Flask(__name__)


model = pickle.load(open("model/nids_model.pkl", "rb"))
scaler = pickle.load(open("model/scaler.pkl", "rb"))
encoder_attack = pickle.load(open("model/encoder_attack.pkl", "rb"))

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.json

     
        features = np.array([[
            float(data["dur"]),
            float(data["sbytes"]),
            float(data["dbytes"]),
            float(data["sttl"]),
            float(data["dttl"])
        ]])

   
        features_scaled = scaler.transform(features)

  
        pred = model.predict(features_scaled)[0]
        attack_type = encoder_attack.inverse_transform([pred])[0]

        return jsonify({"attack_type": attack_type})

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(debug=True, port=5001)
