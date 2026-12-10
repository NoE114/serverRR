import os
from flask import Flask, request, jsonify

app = Flask(__name__)

# 3 Flex-Tokens: They start as None. 
# The first HWID to use them will LOCK the token to that hardware.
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

    if token not in USER_DATABASE:
        return jsonify({"status": "error", "message": "Invalid Token"}), 401

    user_data = USER_DATABASE[token]

    # If the token is not yet bound to any HWID, bind it now
    if user_data["hwid"] is None:
        USER_DATABASE[token]["hwid"] = user_hwid
        print(f"Token {token} just bound to HWID {user_hwid}")
        return jsonify({"status": "success", "message": "Bound successfully"}), 200

    # If already bound, check if the current HWID matches the stored one
    if user_data["hwid"] == user_hwid:
        return jsonify({"status": "success", "message": "Welcome back"}), 200
    else:
        print(f"Mismatch: Token {token} belongs to {user_data['hwid']}, not {user_hwid}")
        return jsonify({"status": "error", "message": "HWID Mismatch"}), 403

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
