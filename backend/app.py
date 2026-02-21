from flask import Flask, render_template
from flask_cors import CORS
from backend.config import Config
from backend.models import init_db
from backend.routes.admin_routes import admin_bp

app = Flask(__name__)
app.config.from_object(Config)
app.secret_key = app.config["SECRET_KEY"]

CORS(app, supports_credentials=True)

# Initialize DB
init_db()

# Register Blueprints
app.register_blueprint(admin_bp, url_prefix="/admin")

# ----------------------------
# Frontend Routes
# ----------------------------

@app.route("/")
def home():
    return {"message": "AI Answer Sheet Evaluator Backend Running"}

@app.route("/admin-login")
def admin_login_page():
    return render_template("admin_login.html")

@app.route("/admin-dashboard")
def admin_dashboard_page():
    return render_template("admin_dashboard.html")

# ----------------------------
# Run App
# ----------------------------

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)