# main/esp32/route.py
from flask import Blueprint, request, jsonify

esp_bp = Blueprint('esp', __name__)

# Shared dictionary to store the latest sensor data
latest_sensor_data = {
    'temperature': None,
    'humidity': None,
    'flame': None,
    'vibration': None,
    'distance': None,
}

@esp_bp.route('/stream', methods=['POST'])
def stream():
    data = request.get_json()
    print("Received from ESP32:", data)

    # Update latest sensor values if present
    for key in latest_sensor_data.keys():
        if key in data:
            latest_sensor_data[key] = data[key]

    return jsonify({'message': 'ESP32 data received', 'data': data})

# Expose the data for flutter access
def get_latest_sensor_data():
    return latest_sensor_data
