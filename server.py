from flask import Flask, jsonify, request, send_file

app = Flask(__name__)

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        message = data.get('message', '') if data else ''
        return jsonify({'reply': f'Echo: {message}'})
    except:
        return jsonify({'reply': 'Error'}), 500

@app.route('/')
def home():
    return send_file('ai.html')

app.run(host='0.0.0.0', port=3000)
