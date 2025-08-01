from app.app import create_app
from utils import get_local_ip

app = create_app()

if __name__ == "__main__":
    ip = get_local_ip()
    print(f"Running on http://{ip}:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)
