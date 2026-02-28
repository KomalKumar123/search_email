from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)

def get_db():
    return sqlite3.connect("students.db")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search")
def search():
    q = request.args.get("q")

    conn = get_db()
    cursor = conn.cursor()

    query = "SELECT * FROM students WHERE email = ?"
    cursor.execute(query, (q,))

    rows = cursor.fetchall()
    columns = [col[0] for col in cursor.description]

    results = [dict(zip(columns, row)) for row in rows]

    return jsonify(results)

if __name__ == "__main__":
    app.run(debug=True)