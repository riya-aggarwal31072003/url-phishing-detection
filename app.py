from flask import Flask, render_template, request
import joblib
from feature_extraction import extract_features

app = Flask(__name__)
model = joblib.load("model/phishing_model.pkl")

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    if request.method == "POST":
        url = request.form["url"]
        features = extract_features(url)
        prediction = model.predict([features])[0]
        result = "⚠️ Phishing URL" if prediction == 1 else "✅ Legitimate URL"
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
