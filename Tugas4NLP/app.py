from flask import Flask, render_template, request
from sklearn.feature_extraction.text import TfidfVectorizer
from data import docs

app = Flask(__name__)

# MODEL TF-IDF
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(docs)

features = vectorizer.get_feature_names_out()

# HOME
@app.route("/")
def home():
    return render_template("index.html")

# SHOW VECTOR
@app.route("/vector", methods=["POST"])
def vector():

    doc_id = int(request.form["doc_id"])
    vector_values = X[doc_id].toarray()[0]

    result = []

    for word, value in zip(features, vector_values):
        if value > 0:
            result.append((word, round(value, 3)))

    return render_template("index.html", result=result, doc_id=doc_id)

# RUN
if __name__ == "__main__":
    app.run(debug=True)