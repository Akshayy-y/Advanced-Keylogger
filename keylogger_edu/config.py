# Configuration - Auto-detect IP or use correct one
import socket

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"  # Fallback to localhost

# Use auto-detected IP or set manually
SERVER_IP = get_local_ip()  # Auto-detect
# OR manually set your correct IP:
# SERVER_IP = "192.168.1.100"  # Replace with your actual IP

SERVER_PORT = 8080
# Generate a proper Fernet key (run this once to generate a key)
# from cryptography.fernet import Fernet
# print(Fernet.generate_key().decode())
ENCRYPTION_KEY = b'Bvb094k_1D00O08MrvwljPby7O5s25GCtdzWZN5_A6s='  # REPLACE THIS

# Logging settings
LOG_INTERVAL = 60
CAPTURE_SCREENSHOTS = False
SCREENSHOT_INTERVAL = 300

# Stealth settings
HIDE_CONSOLE = True
LOG_FILE = "system_log.txt"