from flask import Flask, request

app = Flask(__name__)



@app.route('/webhook', methods=["GET", "POST", "OPTIONS"])
def webhook(): 
    print(f"Webhook called with method: {request.method}")
    print(f"Request URL: {request.url}")
    print(f"Request headers: {dict(request.headers)}")
    
    if request.method == "GET":
        # GitHub might send GET requests for webhook verification
        return {
            "status": "ok",
            "message": "Webhook endpoint is active",
            "method": "GET"
        }, 200
    
    if request.method == "OPTIONS":
        # Handle preflight requests
        return "", 200
    
    # Handle POST requests (actual webhook data)
    payload = request.json
    print("Received payload:", payload)
    return {
        "status": "success", 
        "message": "Webhook received",
        "received_payload": payload
    }, 200


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)