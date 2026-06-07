from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# DATABASE CONNECTION
def get_db_connection():
    conn = sqlite3.connect("school_tests.db")
    conn.row_factory = sqlite3.Row
    return conn

# CREATE TABLE AUTOMATICALLY
def init_db():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            link TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

init_db()

# STUDENT PAGE
@app.route("/")
def index():
    conn = get_db_connection()
    tests = conn.execute("SELECT * FROM tests ORDER BY id DESC").fetchall()
    conn.close()
    return render_template("index.html", tests=tests)

# ADMIN PAGE
@app.route("/admin")
def admin():
    conn = get_db_connection()
    tests = conn.execute("SELECT * FROM tests ORDER BY id DESC").fetchall()
    conn.close()
    return render_template("admin.html", tests=tests)

# ADD TEST
@app.route("/add", methods=["POST"])
def add():
    title = request.form["title"]
    link = request.form["link"]

    conn = get_db_connection()
    conn.execute("INSERT INTO tests (title, link) VALUES (?, ?)", (title, link))
    conn.commit()
    conn.close()

    return redirect(url_for("admin"))

# DELETE TEST
@app.route("/delete/<int:id>")
def delete(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM tests WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return redirect(url_for("admin"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)