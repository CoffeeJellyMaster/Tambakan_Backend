# main/app/app.py
from flask import Flask
from flutter.route import flutter_bp
from esp32.route import esp_bp  # ✅ Import the ESP32 route

def create_app():
    app = Flask(__name__)
    app.register_blueprint(flutter_bp)  # No prefix for Flutter
    app.register_blueprint(esp_bp, url_prefix='/esp')  # ✅ ESP endpoints under /esp
    return app
