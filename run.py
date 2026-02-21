from backend.app import app

if __name__ == "__main__":
    print("Starting AI Answer Sheet Evaluator Server...")
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
