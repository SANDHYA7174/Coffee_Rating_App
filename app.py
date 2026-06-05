from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def create_db():
    conn = sqlite3.connect("notes.db")
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS notes(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        note TEXT
    )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def home():
    conn = sqlite3.connect("notes.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM notes")
    notes = cur.fetchall()
    conn.close()
    return render_template("index.html", notes=notes)

@app.route("/add", methods=["POST"])
def add():
    note = request.form["note"]

    conn = sqlite3.connect("notes.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO notes(note) VALUES(?)", (note,))
    conn.commit()
    conn.close()

    return redirect("/")

if __name__ == "__main__":
    create_db()
    app.run(debug=True)