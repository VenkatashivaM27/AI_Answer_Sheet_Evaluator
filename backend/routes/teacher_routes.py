# backend/routes/teacher_routes.py

from flask import Blueprint, request, jsonify, session
from backend.models import get_db_connection
import random
from datetime import datetime, timedelta

teacher_bp = Blueprint("teacher_bp", __name__)


# ============================
# LOGIN (SESSION BASED)
# ============================

@teacher_bp.route("/login", methods=["POST"])
def teacher_login():

    data = request.json
    username = data.get("username")
    password = data.get("password")

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, name, username, password FROM teachers WHERE username=%s",
        (username,)
    )

    teacher = cursor.fetchone()

    cursor.close()
    conn.close()

    if teacher and teacher[3] == password:   # ⚠️ Use bcrypt if hashed

        session["teacher_id"] = teacher[0]
        session["teacher_name"] = teacher[1]

        return jsonify({
            "success": True,
            "teacher": {
                "id": teacher[0],
                "name": teacher[1]
            }
        })

    return jsonify({"success": False, "message": "Invalid Credentials"})


# ============================
# CHECK SESSION
# ============================

@teacher_bp.route("/check-session", methods=["GET"])
def check_session():

    if "teacher_id" not in session:
        return jsonify({"authenticated": False})

    return jsonify({
        "authenticated": True,
        "teacher_id": session["teacher_id"],
        "teacher_name": session["teacher_name"]
    })


# ============================
# LOGOUT
# ============================

@teacher_bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"success": True})


# ============================
# GET TEACHER RESULTS (SESSION PROTECTED)
# ============================

@teacher_bp.route("/results", methods=["GET"])
def teacher_results():

    if "teacher_id" not in session:
        return jsonify({"success": False, "message": "Unauthorized"}), 401

    teacher_id = session["teacher_id"]

    conn = get_db_connection()
    cursor = conn.cursor()

    # Get individual question results
    cursor.execute("""
        SELECT id, student_id, subject, question_no, score, summary
        FROM student_results
        WHERE teacher_id=%s
    """, (teacher_id,))
    rows = cursor.fetchall()

    # Get total marks per student
    cursor.execute("""
        SELECT student_id, SUM(score)
        FROM student_results
        WHERE teacher_id=%s
        GROUP BY student_id
    """, (teacher_id,))
    totals = cursor.fetchall()

    cursor.close()
    conn.close()

    total_dict = {}
    for t in totals:
        total_dict[t[0]] = t[1]

    results = []
    for r in rows:
        results.append({
            "result_id": r[0],
            "student_id": r[1],
            "subject": r[2],
            "question_no": r[3],
            "score": r[4],
            "summary": r[5],
            "total_marks": total_dict.get(r[1], 0)
        })

    return jsonify({"success": True, "results": results})


# ============================
# UPDATE SCORE (SESSION PROTECTED)
# ============================

@teacher_bp.route("/update-score", methods=["POST"])
def update_score():

    if "teacher_id" not in session:
        return jsonify({"success": False, "message": "Unauthorized"}), 401

    data = request.json
    result_id = data.get("result_id")
    new_score = data.get("new_score")

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE student_results
        SET score=%s
        WHERE id=%s
    """, (new_score, result_id))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"success": True})


# ============================
# SEND EMAIL OTP
# ============================

@teacher_bp.route("/send-email-otp", methods=["POST"])
def send_email_otp():

    data = request.json
    username = data.get("username")

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT email FROM teachers WHERE username=%s", (username,))
    teacher = cursor.fetchone()

    if not teacher:
        return jsonify({"success": False, "message": "User not found"})

    otp = str(random.randint(100000, 999999))
    expiry = datetime.now() + timedelta(minutes=5)

    cursor.execute("""
        INSERT INTO otp_verification(username, otp, expiry_time)
        VALUES (%s,%s,%s)
    """, (username, otp, expiry))

    conn.commit()
    cursor.close()
    conn.close()

    # For now returning OTP (for testing)
    return jsonify({"success": True, "otp": otp})


# ============================
# VERIFY OTP
# ============================

@teacher_bp.route("/verify-otp", methods=["POST"])
def verify_otp():

    data = request.json
    username = data.get("username")
    otp = data.get("otp")

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM otp_verification
        WHERE username=%s AND otp=%s AND expiry_time > NOW()
    """, (username, otp))

    record = cursor.fetchone()

    cursor.close()
    conn.close()

    if not record:
        return jsonify({"success": False, "message": "Invalid or Expired OTP"})

    return jsonify({"success": True})