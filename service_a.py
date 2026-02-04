# service_a.py
from flask import Flask, jsonify
import requests

app = Flask(__name__)
SERVICE_B_URL = "http://localhost:5001"  # Service B's address

@app.route('/')
def home():
    return "Hello from Service A! I'm running on port 5000"

@app.route('/call-service-b')
def call_service_b():
    """Call Service B and get its response"""
    try:
        # Make a simple GET request to Service B
        response = requests.get(f"{SERVICE_B_URL}/hello", timeout=5)
        
        if response.status_code == 200:
            service_b_message = response.json().get('message', 'No message')
            return jsonify({
                'service_a': 'Hi from Service A!',
                'service_b_response': service_b_message,
                'combined': f"Service A says: Hi! | Service B says: {service_b_message}"
            })
        else:
            return jsonify({
                'error': f'Service B returned status {response.status_code}',
                'service_a': 'Hi from Service A!'
            }), 502
            
    except requests.exceptions.ConnectionError:
        return jsonify({
            'error': 'Cannot connect to Service B. Is it running?',
            'service_a': 'Hi from Service A!'
        }), 503
        
    except requests.exceptions.Timeout:
        return jsonify({
            'error': 'Service B is taking too long to respond',
            'service_a': 'Hi from Service A!'
        }), 504

@app.route('/ping-b')
def ping_service_b():
    """Simple ping to check if Service B is alive"""
    try:
        response = requests.get(f"{SERVICE_B_URL}/ping", timeout=3)
        return jsonify({
            'status': 'Service B is alive!',
            'response': response.json()
        })
    except:
        return jsonify({'status': 'Service B is not responding'}), 503

if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')