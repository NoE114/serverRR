import os
from flask import Flask, request, jsonify

app = Flask(__name__)

USER_DATABASE = {
    "TOKEN-001": {"hwid": None, "expired": False},
    "TOKEN-002": {"hwid": None, "expired": False},
    "TOKEN-003": {"hwid": None, "expired": False}
}

@app.route('/authenticate', methods=['POST'])
def authenticate():
    data = request.json
    if not data:
        return jsonify({"status": "error", "message": "No data"}), 400

    token = data.get("token")
    user_hwid = data.get("hwid")

    # --- SERVER DEBUG LOG ---
    # This will appear in your Render logs so you can see exactly what the loader sent
    print(f"LOGIN ATTEMPT -> Token: {token} | HWID received: {user_hwid}")
    # ------------------------

    if token not in USER_DATABASE:
        return jsonify({"status": "error", "message": "Invalid Token"}), 401

    user_data = USER_DATABASE[token]

    if user_data["hwid"] is None:
        USER_DATABASE[token]["hwid"] = user_hwid
        print(f"SESSON: Token {token} bound to {user_hwid}")
        return jsonify({"status": "success", "message": "Bound successfully"}), 200

    if user_data["hwid"] == user_hwid:
        print(f"SESSION: Token {token} authorized for {user_hwid}")
        return jsonify({"status": "success", "message": "Welcome back"}), 200
    else:
        print(f"ERROR: HWID mismatch for {token}. Stored: {user_data['hwid']} vs Received: {user_hwid}")
        return jsonify({"status": "error", "message": "HWID Mismatch"}), 403

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
