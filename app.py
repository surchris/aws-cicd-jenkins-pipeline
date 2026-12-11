
from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "application": "AWS CI/CD Pipeline",
        "status": "running",
        "version": "1.0.3",
        "environment": os.getenv("APP_ENV", "development"),
        "technologies": [
            "Python",
            "Flask",
            "Jenkins",
            "AWS EC2",
            "Nginx",
            "CloudWatch"
        ]
    })


@app.route("/health")
def health():
    if os.getenv("APP_ENV") == "production":
        return jsonify({
            "status": "unhealthy"
        }), 503

    return jsonify({
        "status": "healthy"
    }), 200

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
