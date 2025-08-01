import socket

def get_local_ip():
    try:
        # Try hostname first
        ip = socket.gethostbyname(socket.gethostname())

        # If it's a loopback (127.x.x.x), use alternative
        if ip.startswith("127."):
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            try:
                # Doesn't need to be reachable
                s.connect(("8.8.8.8", 80))
                ip = s.getsockname()[0]
            finally:
                s.close()
        return ip
    except Exception:
        return "127.0.0.1"
