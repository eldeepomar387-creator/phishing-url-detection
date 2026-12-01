import joblib
from flask import Flask, request, jsonify
from url_features import extract

app = Flask(__name__)
models = joblib.load("models_url.pkl")   # dict: name -> model

@app.after_request
def add_headers(resp):
    resp.headers["Access-Control-Allow-Origin"] = "*"
    resp.headers["Access-Control-Allow-Headers"] = "Content-Type"
    resp.headers["Access-Control-Allow-Methods"] = "POST, OPTIONS"
    resp.headers["Access-Control-Allow-Private-Network"] = "true"
    return resp

@app.route("/predict", methods=["POST", "OPTIONS"])
def predict():
    if request.method == "OPTIONS":
        return "", 204
    url = request.get_json()["url"]
    feats = [extract(url)]
    # NEW: answer from every model, not just one
    results = {}
    for name, model in models.items():
        pred = int(model.predict(feats)[0])
        results[name] = "Phishing" if pred == 1 else "Legit"
    return jsonify({"results": results})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
