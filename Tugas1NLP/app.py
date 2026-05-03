from flask import Flask, request, jsonify
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from db import connect_db

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h2>API NLP Berjalan</h2>
    <a href='/data'>Lihat Data</a>
    """

@app.route("/process", methods=["POST"])
def process_text():
    data = request.json
    text = data["text"]

    # NLP
    tokens = word_tokenize(text)

    stop_words = set(stopwords.words("indonesian"))
    filtered = [word for word in tokens if word.lower() not in stop_words]

    # KONEKSI DATABASE
    conn = connect_db()
    cursor = conn.cursor()

    # BUAT TABEL
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS hasil (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT,
            tokens TEXT,
            filtered TEXT
        )
    """)

    # SIMPAN DATA
    cursor.execute("""
        INSERT INTO hasil (text, tokens, filtered)
        VALUES (?, ?, ?)
    """, (text, str(tokens), str(filtered)))

    conn.commit()
    conn.close()

    return jsonify({
        "original": text,
        "tokens": tokens,
        "filtered": filtered
    })


@app.route("/data", methods=["GET"])
def show_data():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM hasil")
    rows = cursor.fetchall()

    conn.close()

    html = """
    <h2>Data Hasil NLP</h2>
    <table border="1" cellpadding="10" style="border-collapse: collapse;">
        <tr>
            <th>ID</th>
            <th>Text</th>
            <th>Tokens</th>
            <th>Filtered</th>
        </tr>
    """

    for row in rows:
        html += f"""
        <tr>
            <td>{row[0]}</td>
            <td>{row[1]}</td>
            <td>{row[2]}</td>
            <td>{row[3]}</td>
        </tr>
        """

    html += "</table>"

    return html

if __name__ == "__main__":
    app.run(debug=True)