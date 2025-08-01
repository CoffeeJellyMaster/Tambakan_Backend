# from flask import Blueprint, jsonify, request

# flutter_bp = Blueprint('flutter', __name__)

# @flutter_bp.route('/status', methods=['GET'])
# def status():
#     return jsonify({'message': 'test'})

# @flutter_bp.route('/submit', methods=['POST'])
# def submit():
#     data = request.get_json()
#     message = data.get('message', '')
#     print(f"Received from Flutter: {message}")
#     return jsonify({'response': f"Server received: {message}"})


# from flask import Blueprint, jsonify, request

# flutter_bp = Blueprint('flutter', __name__)

# @flutter_bp.route('/status', methods=['GET'])
# def status():
#     return jsonify({'message': 'Server is alive'})

# @flutter_bp.route('/submit', methods=['POST'])
# def submit():
#     data = request.get_json()
#     print("Received from Flutter:", data)
#     return jsonify({'message': 'Data received', 'data': data})

# main/flutter/route.py
from flask import Blueprint, jsonify, request

flutter_bp = Blueprint('flutter', __name__)

@flutter_bp.route('/status', methods=['GET'])
def status():
    from main.esp32.route import get_latest_sensor_data
    latest_data = get_latest_sensor_data()
    return jsonify({
        'message': 'Server is alive',
        **latest_data
    })

@flutter_bp.route('/submit', methods=['POST'])
def submit():
    data = request.get_json()
    print("Received from Flutter:", data)
    return jsonify({'message': 'Data received', 'data': data})
