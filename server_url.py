import joblib
from flask import Flask, request, jsonify
from url_features import extract

app = Flask(__name__)
model = joblib.load("model_url.pkl")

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
    pred = int(model.predict([extract(url)])[0])
    return jsonify({"result": "Phishing" if pred == 1 else "Legit"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
