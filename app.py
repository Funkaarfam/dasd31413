
from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "secretkey"

def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    conn = get_db()
    settings = conn.execute("SELECT * FROM settings WHERE id=1").fetchone()
    conn.close()
    return render_template("index.html", settings=settings)

@app.route("/login", methods=["GET","POST"])
def login():
    error = ""
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_db()

        # Intentionally vulnerable query for SQL injection practice
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        result = conn.execute(query).fetchone()

        if result:
            session["user"] = username
            return redirect("/dashboard")
        else:
            error = "Invalid credentials"

        conn.close()

    return render_template("login.html", error=error)

@app.route("/dashboard", methods=["GET","POST"])
def dashboard():
    if "user" not in session:
        return redirect("/login")

    conn = get_db()

    if request.method == "POST":
        bg = request.form["bg_color"]
        heading = request.form["heading_text"]

        conn.execute("UPDATE settings SET bg_color=?, heading_text=? WHERE id=1",(bg,heading))
        conn.commit()

    settings = conn.execute("SELECT * FROM settings WHERE id=1").fetchone()
    conn.close()

    return render_template("dashboard.html", settings=settings)

if __name__ == "__main__":
    app.run(debug=True)
