import socket

def get_local_ip():
    """Get the local IP address of the machine (cross-platform, no external libs)"""
    try:
        # Method 1: Try to connect to an external host (Google DNS)
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))   # doesn’t actually send data
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        try:
            # Method 2: Use hostname lookup
            ip = socket.gethostbyname(socket.gethostname())
            if ip.startswith("127."):
                # Sometimes hostname resolves to localhost, try all interfaces
                for addr in socket.getaddrinfo(socket.gethostname(), None):
                    if addr[1] == socket.SOCK_STREAM:
                        candidate_ip = addr[4][0]
                        if not candidate_ip.startswith("127.") and not candidate_ip.startswith("169.254"):
                            return candidate_ip
            return ip
        except Exception:
            return "127.0.0.1"  # Final fallback

print("Your local IP address is:", get_local_ip())
