from flask import Flask, request

app = Flask(__name__)



@app.route('/webhook', methods=["GET", "POST", "OPTIONS"])
def webhook(): 
    
    # Handle POST requests (actual webhook data)
    payload = request.json
    return {
        "status": "success", 
        "message": "Webhook received",
        "received_payload": payload
    }, 200


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)