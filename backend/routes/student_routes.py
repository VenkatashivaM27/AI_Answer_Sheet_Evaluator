from flask import Blueprint, request, jsonify
import sqlite3
import os

student_bp = Blueprint("student_bp", __name__)

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "database.db")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


# ======================
# STUDENT REGISTER
# ======================

@student_bp.route("/register", methods=["POST"])
def student_register():

    data = request.get_json()

    reg_no = data.get("reg_no")
    name = data.get("name")

    conn = get_db()
    cursor = conn.cursor()

    try:

        cursor.execute(
            "INSERT INTO students(reg_no,name) VALUES(?,?)",
            (reg_no, name)
        )

        conn.commit()

        return jsonify({
            "success": True,
            "message": "Student registered successfully"
        })

    except:

        return jsonify({
            "success": False,
            "message": "Student already exists"
        })

    finally:
        conn.close()


# ======================
# GET ALL STUDENTS
# ======================

@student_bp.route("/all", methods=["GET"])
def get_all_students():

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    conn.close()

    student_list = []

    for s in students:

        student_list.append({
            "reg_no": s["reg_no"],
            "name": s["name"]
        })

    return jsonify(student_list)
