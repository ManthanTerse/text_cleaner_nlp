from flask import Flask, render_template, request
from text_cleaner import clean_text

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    text = request.form["text"]

    cleaned = clean_text(text)
    return render_template(
        "index.html",
        cleaned_text=cleaned
    )

app.run(debug=True)