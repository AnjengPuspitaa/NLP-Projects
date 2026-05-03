import requests

url = "http://127.0.0.1:5000/process"

texts = [
    "Saya sedang belajar NLP di UNPAM",
    "Saya Mahasiswa UNPAM yang belajar NLP",
    "Saya Menggunakan Flask di Python",
    "Natural Language Processing itu menarik"
]

for t in texts:
    data = {"text": t}
    response = requests.post(url, json=data)
    
    print("INPUT:", t)
    print("OUTPUT:", response.json())
    print("-" * 40)