from flask import Flask, jsonify
import json, os

app = Flask(__name__)

@app.route("/")
def home():
    return "Mini EDR Dashboard - visit /alerts to view alerts"

@app.route("/alerts")
def get_alerts():
    alerts_file = "storage/alerts.json"
    if not os.path.exists(alerts_file):
        return jsonify({"error": "No alerts file found"}), 404
    with open(alerts_file, "r") as f:
        alerts = [json.loads(line) for line in f if line.strip()]
    return jsonify(alerts)

if __name__ == "__main__":
    app.run(port=5000, debug=True)
