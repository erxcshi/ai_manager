from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return 'shit works'


@app.route('/webhook', methods=["POST"])
def webhook(): 
    payload = request.json
    print("Received payload:", payload)
    return {
        "status": "success", 
        "message": "Webhook received",
        "received_payload": payload
    }, 200


if __name__ == '__main__':
    app.run(debug=True, port=5000)