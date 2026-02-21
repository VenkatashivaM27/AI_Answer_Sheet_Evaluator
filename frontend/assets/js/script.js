// =======================================
// AI Answer Sheet Evaluator - Frontend
// =======================================

const BASE_URL = "http://127.0.0.1:5000";

console.log("AI Answer Sheet Evaluator Loaded");


// =======================================
// Animation Helpers
// =======================================

function showLoading(button) {
    button.innerHTML = "Processing...";
    button.disabled = true;
}

function showSuccess(button, text = "Success") {
    button.innerHTML = text;
    button.style.background = "green";
}

function showError(button, text = "Error") {
    button.innerHTML = text;
    button.style.background = "red";
}


// =======================================
// REGISTER
// =======================================

async function registerUser(button) {

    showLoading(button);

    const name = document.getElementById("name").value;
    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;
    const role = document.getElementById("role").value;

    try {
        const response = await fetch(`${BASE_URL}/register`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            credentials: "include",
            body: JSON.stringify({ name, email, password, role })
        });

        const data = await response.json();

        if (response.ok) {
            showSuccess(button, "Registered!");
            setTimeout(() => window.location.href = "login.html", 1000);
        } else {
            showError(button, data.error || "Failed");
        }

    } catch (error) {
        showError(button, "Server Error");
    }
}


// =======================================
// LOGIN
// =======================================

async function loginUser(button) {

    showLoading(button);

    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;

    try {
        const response = await fetch(`${BASE_URL}/login`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            credentials: "include",
            body: JSON.stringify({ email, password })
        });

        const data = await response.json();

        if (response.ok) {
            showSuccess(button, "Login Success");

            setTimeout(() => {
                if (data.role === "admin") {
                    window.location.href = "dashboard_admin.html";
                } else if (data.role === "teacher") {
                    window.location.href = "dashboard_teacher.html";
                } else {
                    window.location.href = "dashboard_student.html";
                }
            }, 1000);

        } else {
            showError(button, data.error || "Invalid");
        }

    } catch (error) {
        showError(button, "Server Error");
    }
}


// =======================================
// LOGOUT
// =======================================

async function logoutUser() {

    await fetch(`${BASE_URL}/logout`, {
        method: "POST",
        credentials: "include"
    });

    window.location.href = "login.html";
}


// =======================================
// EVALUATE ANSWER SHEET
// =======================================

async function evaluateSheet(button) {

    showLoading(button);

    const student_id = document.getElementById("student_id").value;
    const subject = document.getElementById("subject").value;

    const question_pdf = document.getElementById("question_pdf").files[0];
    const answer_pdf = document.getElementById("answer_pdf").files[0];

    const formData = new FormData();
    formData.append("student_id", student_id);
    formData.append("subject", subject);
    formData.append("question_pdf", question_pdf);
    formData.append("answer_pdf", answer_pdf);

    try {
        const response = await fetch(`${BASE_URL}/evaluation/evaluate`, {
            method: "POST",
            body: formData,
            credentials: "include"
        });

        const data = await response.json();

        if (data.success) {
            showSuccess(button, "Evaluated!");
            alert("Total Score: " + data.total_score);
        } else {
            showError(button, "Evaluation Failed");
        }

    } catch (error) {
        showError(button, "Server Error");
    }
}
