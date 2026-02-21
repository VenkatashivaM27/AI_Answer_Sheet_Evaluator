# backend/config.py

class Config:
    SECRET_KEY = "super-secret-key"

    DB_HOST = "localhost"
    DB_USER = "root"
    DB_PASSWORD = ""
    DB_NAME = "ai_evaluator"

    # ======================
    # EMAIL CONFIG (GMAIL)
    # ======================
    MAIL_SERVER = "smtp.gmail.com"
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = "your_email@gmail.com"       # 🔴 replace
    MAIL_PASSWORD = "your_app_password"          # 🔴 use Gmail App Password

    # ======================
    # TWILIO SMS CONFIG
    # ======================
    TWILIO_ACCOUNT_SID = "your_twilio_sid"
    TWILIO_AUTH_TOKEN = "your_twilio_auth_token"
    TWILIO_PHONE_NUMBER = "+1234567890"