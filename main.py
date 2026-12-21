from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "robot": "Pocket Predi",
        "status": "En ligne",
        "mode": "Analyse et simulation"
    })

@app.route("/analyse")
def analyse():
    return jsonify({
        "actifs": ["Bitcoin", "EUR/USD", "Gold"],
        "signal": "En attente de données",
        "mode": "Simulation"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
