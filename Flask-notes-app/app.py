from flask import Flask ,render_template, request
import os
import psycopg
from dotenv import load_dotenv

load_dotenv()
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
print("Database Host:", os.getenv("DB_HOST"))
print("Database Port:", os.getenv("DB_PORT"))
print("Database Name:", os.getenv("DB_NAME"))
print("Database User:", os.getenv("DB_USER"))
app = Flask(__name__)
def get_db_connection():
    conn = psycopg.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )
    return conn

@app.route("/")
def home():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM notes")

    notes = cur.fetchall()

    cur.close()
    conn.close()

    return render_template("index.html", notes=notes)
@app.route("/add", methods=["POST"])
def add_note():
    content = request.form["content"] 

    conn = get_db_connection()

    cur = conn.cursor()
    cur.execute(
        "INSERT INTO notes (content) VALUES (%s)",
        (content,)
    )

    conn.commit()

    cur.close()
    conn.close()

    return "Note saved successfully!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
