from flask import Flask, render_template, request
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from data import docs

app = Flask(__name__)

# 1. DATA PREPARATION
doc_ids = list(docs.keys())
corpus = list(docs.values())

# 2. TF-IDF MODEL
vectorizer = TfidfVectorizer(lowercase=True)
tfidf_matrix = vectorizer.fit_transform(corpus)

# 3. INVERTED INDEX
inverted_index = {}

for doc_id, text in docs.items():
    for word in text.lower().split():
        if word not in inverted_index:
            inverted_index[word] = []
        if doc_id not in inverted_index[word]:
            inverted_index[word].append(doc_id)

# 4. HOME
@app.route("/")
def home():
    return render_template("index.html")

# 5. SEARCH (TF-IDF + COSINE)
@app.route("/search", methods=["POST"])
def search():
    query = request.form["query"]

    query_vec = vectorizer.transform([query])
    similarity = cosine_similarity(query_vec, tfidf_matrix).flatten()

    results = sorted(
        zip(doc_ids, similarity),
        key=lambda x: x[1],
        reverse=True
    )

    return render_template(
        "index.html",
        results=results,
        query=query,
        inverted_index=inverted_index
    )

# 6. OPTIONAL PAGE
@app.route("/inverted-index")
def show_index():
    return inverted_index

# 7. RUN APP
if __name__ == "__main__":
    app.run(debug=True)