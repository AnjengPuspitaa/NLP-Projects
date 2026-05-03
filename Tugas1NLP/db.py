import sqlite3
import os

def connect_db():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(base_dir, "data.db")

    print("DB PATH:", db_path) 

    conn = sqlite3.connect(db_path)
    return conn