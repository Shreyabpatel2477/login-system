git statusfrom flask import Flask, request, jsonify
# Email validation improved
from flask_cors import CORS
import sqlite3
import hashlib
import re

app = Flask(__name__)

CORS(app)


def create_database():

    conn = sqlite3.connect("../database/users.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY,
        email TEXT,
        username TEXT,
        password TEXT
    )
    """)

    password = hashlib.sha256("123456".encode()).hexdigest()

    cursor.execute(
        "INSERT OR IGNORE INTO users VALUES(1,'student@gmail.com','student',?)",
        (password,)
    )

    conn.commit()
    conn.close()


@app.route('/login', methods=['POST'])
def login():

    data = request.json

    email = data["email"]
    username = data["username"]
    password = data["password"]


    # Email validation
    if not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email):
        return jsonify({"message": "Invalid email format"})


    # Password hashing
    password = hashlib.sha256(password.encode()).hexdigest()


    conn = sqlite3.connect("../database/users.db")
    cursor = conn.cursor()


    cursor.execute(
        "SELECT * FROM users WHERE email=? AND username=? AND password=?",
        (email, username, password)
    )


    user = cursor.fetchone()

    conn.close()


    if user:
        return jsonify({"message": "Login Successful"})
    else:
        return jsonify({"message": "Invalid email, username or password"})


if __name__ == "__main__":
    create_database()
    app.run(debug=True)