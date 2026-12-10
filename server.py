import os
from flask import Flask, request, jsonify

app = Flask(__name__)

# Your available tokens
USER_DATABASE = {
   USER_DATABASE = {
    "TOKEN-1234-5678": {"hwid": None, "expired": False}, 
    "TOKEN-ABCD-EFGH": {"hwid": "d24e4d31", "expired": False}, # <--- Put your HWID here
}

}

@app.route('/authenticate', methods=['POST'])
def authenticate():
    data = request.json
    if not data:
        return jsonify({"status": "error", "message": "No data"}), 400

    token = data.get("token")
    
    # STEP 1: Just check if the token exists in our list
    if token not in USER_DATABASE:
        print(f"Auth Failed: Token {token} does not exist.")
        return jsonify({"status": "error", "message": "Invalid Token"}), 401

    # STEP 2: FOR TESTING - We are ignoring the HWID check entirely
    # Once we move to production, we will put the HWID logic back.
    print(f"Auth Success: Token {token} verified. Skipping HWID check for dev testing.")
    return jsonify({"status": "success", "message": "Developer Access Granted"}), 200

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
