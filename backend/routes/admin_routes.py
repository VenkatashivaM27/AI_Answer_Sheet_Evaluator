from backend.utils.jwt_auth import verify_password, generate_token
from flask import request, jsonify
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "database.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@admin_bp.route("/login", methods=["POST"])
def admin_login():

    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE username=? AND role='admin'", (username,))
    user = cursor.fetchone()
    conn.close()

    if user and verify_password(password, user["password"]):

        token = generate_token(user["id"], "admin")

        return jsonify({
            "success": True,
            "token": token
        })

    return jsonify({"success": False})