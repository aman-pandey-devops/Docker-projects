from flask import Flask, render_template, request
import os
import time
import psycopg
from dotenv import load_dotenv

load_dotenv()
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
print("Database Host:", DB_HOST)
print("Database Port:", DB_PORT)
print("Database Name:", DB_NAME)
print("Database User:", DB_USER)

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


def init_db():
    for attempt in range(10):
        try:
            with get_db_connection() as conn:
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS notes (
                        id SERIAL PRIMARY KEY,
                        content TEXT NOT NULL
                    )
                """)
            print("notes table ready")
            return
        except psycopg.OperationalError:
            print("DB abhi ready nahi, 3 sec wait...")
            time.sleep(3)
    raise RuntimeError("Database se connect nahi hua")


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
    init_db()
    app.run(host="0.0.0.0", port=5000)
