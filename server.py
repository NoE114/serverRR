import os
from flask import Flask, request, jsonify

app = Flask(__name__)

# Use a simple dict for now, but we've added print statements for debugging
USER_DATABASE = {
    "TOKEN-1234-5678": {"hwid": None, "expired": False}, 
    "TOKEN-ABCD-EFGH": {"hwid": None, "expired": False},
}

@app.route('/authenticate', methods=['POST'])
def authenticate():
    print("--- Incoming Request ---")
    data = request.json
    if not data:
        print("Error: No JSON data received")
        return jsonify({"status": "error", "message": "No data"}), 400

    token = data.get("token")
    user_hwid = data.get("hwid")
    
    print(f"Attempting login with Token: {token} and HWID: {user_hwid}")

    if token not in USER_DATABASE:
        print("Result: Token not found in database")
        return jsonify({"status": "error", "message": "Invalid Token"}), 401

    user_data = USER_DATABASE[token]

    if user_data["expired"]:
        print("Result: Token expired")
        return jsonify({"status": "error", "message": "Expired"}), 403

    if user_data["hwid"] is None:
        USER_DATABASE[token]["hwid"] = user_hwid
        print(f"Result: Token {token} successfully bound to {user_hwid}")
        return jsonify({"status": "success", "message": "Bound"}), 200
    
    if user_data["hwid"] != user_hwid:
        print(f"Result: HWID Mismatch! Database has {user_data['hwid']}, but request was {user_hwid}")
        return jsonify({"status": "error", "message": "Mismatch"}), 403

    print("Result: Success! User already bound and authorized")
    return jsonify({"status": "success", "message": "Welcome"}), 200

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
