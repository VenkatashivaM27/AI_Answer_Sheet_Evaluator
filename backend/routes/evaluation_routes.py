# backend/routes/evaluation_routes.py

from flask import Blueprint, request, jsonify
from backend.models import get_db_connection

evaluation_bp = Blueprint("evaluation_bp", __name__)


@evaluation_bp.route("/evaluate", methods=["POST"])
def evaluate():

    # Existing logic for file handling & AI scoring here
    student_id = request.form.get("student_id")
    subject = request.form.get("subject")
    teacher_id = request.form.get("teacher_id")

    # ⚠️ Replace below with your real AI scoring output
    results = [
        {"question_no": 1, "score": 8, "summary": "Good Answer"},
        {"question_no": 2, "score": 6, "summary": "Needs Improvement"}
    ]

    # 🔥 SAVE SCORES TO DATABASE
    conn = get_db_connection()
    cursor = conn.cursor()

    for result in results:
        cursor.execute("""
            INSERT INTO student_results
            (student_id, subject, question_no, score, summary, teacher_id)
            VALUES (%s,%s,%s,%s,%s,%s)
        """, (
            student_id,
            subject,
            result["question_no"],
            result["score"],
            result["summary"],
            teacher_id
        ))

    conn.commit()
    cursor.close()
    conn.close()

    total_score = sum(r["score"] for r in results)

    return jsonify({
        "success": True,
        "results": results,
        "total_score": total_score
    })