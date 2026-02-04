# service_b.py
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello from Service B! I'm running on port 5001"

@app.route('/hello')
def hello():
    """Respond with a hello message"""
    return jsonify({
        'message': 'Hello from Service B!',
        'status': 'success',
        'service': 'B'
    })

@app.route('/ping')
def ping():
    """Simple endpoint to check if service is alive"""
    return jsonify({
        'message': 'Pong from Service B!',
        'status': 'alive'
    })

@app.route('/greet/<name>')
def greet(name):
    """Personalized greeting"""
    return jsonify({
        'message': f'Hello {name} from Service B!',
        'greeting': 'Nice to meet you!'
    })

@app.route('/hi')
def hi():
    """Another simple endpoint"""
    return jsonify({
        'message': 'Hi there! This is Service B speaking.',
        'simple': True
    })

if __name__ == '__main__':
    app.run(debug=True, port=5001, host='0.0.0.0')