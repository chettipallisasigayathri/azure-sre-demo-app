
from flask import Flask, jsonify
import logging

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)

@app.route("/")
def home():
    app.logger.info("Home page accessed")
    return """
    <h1>Azure SRE Demo Application</h1>
    <p>Welcome to our Azure DevOps POC!</p>
    <p>Application Status: Running</p>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "sre-demo-app"
    }), 200

@app.route("/demo-error")
def demo_error():
    app.logger.error("Demo application failure triggered")
    return jsonify({
        "status": "error",
        "message": "Simulated application failure"
    }), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
