import os
from flask import Flask, request, jsonify

app = Flask(__name__)

# Database stays the same
USER_DATABASE = {
    "TOKEN-1234-5678": {"hwid": None, "expired": False}, 
    "TOKEN-ABCD-EFGH": {"hwid": None, "expired": False},
}

@app.route('/authenticate', methods=['POST'])
def authenticate():
    data = request.json
    token = data.get("token")
    user_hwid = data.get("hwid")

    if token not in USER_DATABASE:
        return jsonify({"status": "error", "message": "Invalid Token"}), 401

    user_data = USER_DATABASE[token]

    if user_data["expired"]:
        return jsonify({"status": "error", "message": "Subscription Expired"}), 403

    if user_data["hwid"] is None:
        USER_DATABASE[token]["hwid"] = user_hwid
        return jsonify({"status": "success", "message": "HWID Bound"}), 200
    
    if user_data["hwid"] != user_hwid:
        return jsonify({"status": "error", "message": "HWID Mismatch"}), 403

    return jsonify({"status": "success", "message": "Welcome!"}), 200

if __name__ == '__main__':
    # The cloud provider sets the PORT environment variable
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
