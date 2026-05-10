from flask import Flask, render_template, request, jsonify
from datetime import datetime
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/store_user", methods=["POST"])
def store_user():
    data = request.get_json()

    uid = data.get("uid")
    email = data.get("email")
    login_time = datetime.now().isoformat()

    with open("users.txt", "a") as file:
        file.write(f"UID: {uid}, Email: {email}, Login Time: {login_time}\n")

    return jsonify({
        "message": "User credentials verified and stored successfully"
    })

@app.route("/success")
def success():
    return render_template("success.html")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)