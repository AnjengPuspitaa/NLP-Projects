from flask import Flask, render_template, request
from gensim import corpora
from gensim.models import LdaModel
from data import docs

app = Flask(__name__)

# PREPROCESS
texts = [doc.lower().split() for doc in docs]

dictionary = corpora.Dictionary(texts)
corpus = [dictionary.doc2bow(text) for text in texts]

# LDA MODEL
lda_model = LdaModel(
    corpus=corpus,
    id2word=dictionary,
    num_topics=3,
    passes=10,
    random_state=42
)

# HOME
@app.route("/")
def home():
    return render_template("index.html")

# PROCESS MODEL
@app.route("/model", methods=["POST"])
def model():
    method = request.form["method"]

    topics = []

    # ===== LDA =====
    if method == "lda":
        for idx, topic in lda_model.show_topics(num_words=10, formatted=False):
            topics.append({
                "id": f"LDA Topic {idx}",
                "words": topic
            })

    # ===== BERTopic (SIMULASI SEDERHANA) =====
    elif method == "bertopic":
        topics = [
            {
                "id": "Topic 0 (AI)",
                "words": [("ai", 0.35), ("machine", 0.25), ("learning", 0.20)]
            },
            {
                "id": "Topic 1 (Data)",
                "words": [("data", 0.40), ("science", 0.30), ("analysis", 0.15)]
            },
            {
                "id": "Topic 2 (Web)",
                "words": [("web", 0.33), ("flask", 0.28), ("python", 0.22)]
            }
        ]

    return render_template("index.html", topics=topics, method=method)

# RUN
if __name__ == "__main__":
    app.run(debug=True)