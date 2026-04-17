from flask import Flask, jsonify
from flask_cors import CORS
from facie_core.qmemory import q_table
from facie_core.logger import ((log_event))
import sys
import os
from facie_core.logger import event_log, log_event
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

app = Flask(__name__)
CORS(app)

@app.route("/")
def index():
    return jsonify({
        "status": "FACIE API is running ✅",
        "endpoints": [
            "/api/qtable",
            "/api/score",
            "/api/logs",
            "/api/simulate"
        ]
    })

@app.route("/api/qtable")
def get_qtable():
    return jsonify(q_table)

@app.route("/api/logs")
def get_logs():
    return jsonify(event_log)

@app.route("/api/score")
def get_score():
    # Optional: Based on win/lose logic
    return jsonify({"blue": 0, "red": 0})

@app.route("/api/simulate")
def simulate():
    from battle_simulator import simulate_battle_round
    simulate_battle_round()
    return jsonify({"status": "simulated"})

if __name__ == "__main__":
    print("🔥 Starting FACIE API...")
    log_event("🚀 FACIE API started")
    app.run(port=5000)
