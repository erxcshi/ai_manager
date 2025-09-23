from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return 'lets see if this works'


@app.route('/webhook', methods=["GET", "POST"])
def webhook(): 
    if request.method == "GET":
        # GitHub might send GET requests for webhook verification
        return {
            "status": "ok",
            "message": "Webhook endpoint is active",
            "method": "GET"
        }, 200
    
    # Handle POST requests (actual webhook data)
    payload = request.json
    print("Received payload:", payload)
    return {
        "status": "success", 
        "message": "Webhook received",
        "received_payload": payload
    }, 200


if __name__ == '__main__':
    app.run(debug=True, port=5000)