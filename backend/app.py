from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Allow cross-origin requests from Flutter

# ----------------------------
# Tank data (example)
# ----------------------------
tank_positions = {
    "Tank-1": {"lat": 22.5726, "lng": 88.3639, "level": 0, "status": "GRAY"},
    "Tank-2": {"lat": 22.5944, "lng": 88.415, "level": 0, "status": "GRAY"},
    "Tank-3": {"lat": 22.54,   "lng": 88.372, "level": 0, "status": "GRAY"},
    "Tank-4": {"lat": 22.62,   "lng": 88.4,   "level": 0, "status": "GRAY"},
}

# ----------------------------
# POST: Update tank status
# ----------------------------
@app.route('/update_status', methods=['POST'])
def update_status():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No JSON received"}), 400

    tank_name = data.get("location")
    status = data.get("status", "GRAY")
    level = data.get("level", 0)  # optional, default 0

    if tank_name in tank_positions:
        tank_positions[tank_name]["status"] = status.upper()
        tank_positions[tank_name]["level"] = level
        print(f"✅ Updated {tank_name} -> status: {status.upper()}, level: {level}")
        return jsonify({"message": "Status updated", "tank": tank_name, "status": status.upper(), "level": level}), 200
    else:
        print(f"⚠️ Unknown tank: {tank_name}")
        return jsonify({"error": f"Unknown tank {tank_name}"}), 400

# ----------------------------
# GET: Return all tanks
# ----------------------------
@app.route('/get_tanks', methods=['GET'])
def get_tanks():
    return jsonify(tank_positions)

@app.route('/tanks', methods=['GET'])
def tanks_alias():
    return jsonify(tank_positions)

# ----------------------------
# Run the server
# ----------------------------
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
