# streamlit_app.py

import streamlit as st
import requests
import pandas as pd

BASE_URL = "http://127.0.0.1:5000"

st.set_page_config(page_title="AI Answer Sheet Evaluator", layout="wide")

st.title("🎓 AI Answer Sheet Evaluator")

# Sidebar Role Selection
role = st.sidebar.selectbox(
    "Select Role",
    ["Admin", "Teacher", "Student"]
)

# =====================================
# ADMIN PANEL
# =====================================
if role == "Admin":

    st.header("🛠 Admin Dashboard")

    tab1, tab2, tab3 = st.tabs(["Create Teacher", "Evaluate Student", "Analytics"])

    # -----------------------------
    # Create Teacher
    # -----------------------------
    with tab1:
        st.subheader("Create Teacher")

        name = st.text_input("Teacher Name")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Create Teacher"):
            try:
                response = requests.post(
                    f"{BASE_URL}/admin/create-teacher",
                    json={
                        "name": name,
                        "username": username,
                        "password": password
                    }
                )
                data = response.json()

                if data.get("success"):
                    st.success("Teacher Created Successfully")
                else:
                    st.error(data.get("message", "Error creating teacher"))

            except Exception as e:
                st.error(f"Backend not running: {e}")

    # -----------------------------
    # Evaluate Student
    # -----------------------------
    with tab2:
        st.subheader("Evaluate Student Answer Sheet")

        student_id = st.text_input("Student ID")
        subject = st.selectbox("Subject", ["Python", "Java", "DBMS"])

        question_pdf = st.file_uploader("Upload Question Paper PDF", type=["pdf"])
        answer_pdf = st.file_uploader("Upload Answer Sheet PDF", type=["pdf"])

        if st.button("Evaluate Now"):

            if not student_id:
                st.warning("Enter Student ID")
            elif not question_pdf or not answer_pdf:
                st.warning("Upload both PDFs")
            else:
                try:
                    files = {
                        "question_pdf": (
                            question_pdf.name,
                            question_pdf.getvalue(),
                            "application/pdf"
                        ),
                        "answer_pdf": (
                            answer_pdf.name,
                            answer_pdf.getvalue(),
                            "application/pdf"
                        )
                    }

                    data = {
                        "student_id": student_id,
                        "subject": subject
                    }

                    response = requests.post(
                        f"{BASE_URL}/evaluation/evaluate",
                        data=data,
                        files=files
                    )

                    result = response.json()

                    if result.get("success"):
                        st.success(f"✅ Total Score: {result['total_score']}")

                        df = pd.DataFrame(result["results"])
                        st.dataframe(df)

                    else:
                        st.error(result.get("error") or result.get("message"))

                except Exception as e:
                    st.error(f"Evaluation failed: {e}")

    # -----------------------------
    # Analytics
    # -----------------------------
    with tab3:
        st.subheader("📊 Subject Analytics")

        try:
            response = requests.get(f"{BASE_URL}/evaluation/analytics")
            data = response.json()

            if data:
                df = pd.DataFrame(data)
                st.dataframe(df)
            else:
                st.info("No analytics available")

        except Exception as e:
            st.error(f"Backend not running: {e}")


# =====================================
# TEACHER PANEL
# =====================================
elif role == "Teacher":

    st.header("📊 Teacher Dashboard")

    if st.button("Load All Results"):
        try:
            response = requests.get(f"{BASE_URL}/evaluation/all-results")
            data = response.json()

            if data:
                df = pd.DataFrame(data)
                st.dataframe(df)
            else:
                st.info("No results found")

        except Exception as e:
            st.error(f"Backend not running: {e}")


# =====================================
# STUDENT PANEL
# =====================================
elif role == "Student":

    st.header("🎓 Student Dashboard")

    student_id = st.text_input("Enter Your Student ID")

    if st.button("Check Results"):

        if not student_id:
            st.warning("Enter Student ID")
        else:
            try:
                response = requests.get(
                    f"{BASE_URL}/evaluation/results/{student_id}"
                )

                data = response.json()

                if data.get("results"):
                    df = pd.DataFrame(data["results"])
                    st.dataframe(df)
                else:
                    st.warning("No Results Found")

            except Exception as e:
                st.error(f"Backend not running: {e}")
