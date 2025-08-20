Disclaimer: This project is for educational purposes only. Use only on machines you own and have explicit permission to monitor. Unauthorized use is illegal.

📖 Overview
A comprehensive educational toolkit demonstrating cybersecurity concepts including keylogging, remote desktop access, and encrypted network communication. Built for learning about system monitoring, network security, and ethical hacking principles.

⚠️ Legal & Ethical Notice
BEFORE USING THIS SOFTWARE, YOU MUST:

✅ Use only on machines you own

✅ Obtain explicit permission from the system owner

✅ Use only in controlled lab environments

✅ Comply with all local laws and regulations

✅ Use for educational purposes only

UNAUTHORIZED USE IS ILLEGAL AND UNETHICAL.

🚀 Features
Keylogger Module
Keystroke Capture: Logs all keyboard inputs with timestamps

Mouse Activity Monitoring: Tracks mouse clicks and positions

Encrypted Communication: AES encryption for all data transmission

Stealth Operation: Optional console hiding capabilities

Cross-Platform: Works on Windows, Linux, and macOS

Screenshot Capture: Optional periodic screen capturing

Remote Desktop Module
Live Screen Sharing: Real-time remote desktop viewing

Remote Control: Full mouse and keyboard control

Encrypted Sessions: Secure encrypted communication

Web Interface: Browser-based access option

Multi-Platform Support: Cross-compatibility

Security Features
End-to-End Encryption: Fernet encryption for all data

Secure Authentication: Encrypted credential handling

Firewall Aware: Handles network restrictions gracefully

Local Fallback: Stores data locally if server unreachable

🛠️ Installation
Prerequisites
Python 3.8+

pip package manager

Quick Setup
bash
# Clone the repository
git clone https://github.com/yourusername/educational-cybersecurity-toolkit.git
cd educational-cybersecurity-toolkit

# Install dependencies
pip install -r requirements.txt
Detailed Installation
Core Dependencies
bash
# Essential packages
pip install pynput requests cryptography pillow

# Remote desktop additional packages
pip install pyautogui opencv-python numpy flask flask-socketio

# Platform-specific dependencies
# Windows:
pip install pywin32

# Linux:
sudo apt-get install python3-tk python3-dev scrot
pip install python-xlib

# macOS:
brew install scrot
pip install pyobjc-framework-Quartz
📁 Project Structure
text
educational-cybersecurity-toolkit/
│
├── keylogger_edu/                 # Keylogger module
│   ├── keylogger.py              # Main keylogger application
│   ├── receiver.py               # Data receiver server
│   ├── config.py                 # Configuration settings
│   └── generate_key.py           # Encryption key generator
│
├── remote_desktop/               # Remote desktop module
│   ├── server.py                 # RDP server implementation
│   ├── client.py                 # RDP client application
│   ├── web_client.py             # Web-based client
│   └── config.py                 # RDP configuration
│
├── docs/                         # Documentation
│   ├── SETUP.md                  # Detailed setup guide
│   ├── ETHICS.md                 # Ethical guidelines
│   └── TROUBLESHOOTING.md        # Common issues and solutions
│
├── examples/                     # Usage examples
│   ├── basic_keylogger.py        # Simple keylogger example
│   ├── encrypted_comms.py        # Encryption demonstration
│   └── network_test.py           # Network connectivity test
│
├── requirements.txt              # Python dependencies
├── LICENSE                       # MIT License
└── README.md                     # This file
🎯 Quick Start Guide
1. Keylogger Setup
On Monitoring Machine (Receiver):

bash
cd keylogger_edu
python receiver.py
On Target Machine (Keylogger):

bash
cd keylogger_edu
# Edit config.py with monitoring machine's IP
python keylogger.py
2. Remote Desktop Setup
On Host Machine (Server):

bash
cd remote_desktop
python server.py
On Client Machine:

bash
cd remote_desktop
python client.py <server_ip>
3. Web Interface
bash
cd remote_desktop
python web_client.py
# Access at http://localhost:5000
⚙️ Configuration
Keylogger Config (config.py)
python
SERVER_IP = "127.0.0.1"          # Receiver IP address
SERVER_PORT = 8080               # Communication port
ENCRYPTION_KEY = b'your-32-byte-key-here'  # Encryption key
LOG_INTERVAL = 60                # Seconds between data sends
CAPTURE_SCREENSHOTS = False      # Enable/disable screenshots
HIDE_CONSOLE = False             # Stealth mode
Generating Encryption Keys
bash
python generate_key.py
# Copy the generated key to config.py
🔧 Usage Examples
Basic Keylogger Testing
python
# Test on same machine
python receiver.py
# In another terminal
python keylogger.py
Network Testing
python
# Test connectivity
python examples/network_test.py
Encryption Demo
python
python examples/encrypted_comms.py
🌐 API Endpoints
Keylogger Receiver API
POST /logs - Receive encrypted logs

GET /data - Get collection statistics

POST /clear - Clear collected data

Remote Desktop API
GET /screen - Get current screen capture

POST /control - Send control commands

WS /stream - WebSocket for real-time streaming

🛡️ Security Features
Encryption
Fernet Encryption: AES-128 CBC with PKCS7 padding

Key Derivation: PBKDF2 with SHA256 hashing

Secure Transmission: Encrypted network communication

Safety Measures
Local Storage: Data stored locally if server unavailable

Permission Checks: Validates system ownership

Configurable Stealth: Optional operation modes

🐛 Troubleshooting
Common Issues
Import Errors:

bash
# Ensure all dependencies are installed
pip install -r requirements.txt
Connection Issues:

bash
# Check firewall settings
# Verify IP addresses in config.py
Permission Errors:

bash
# Run as administrator if required
# Check system permissions
Debug Mode
bash
# Enable debug logging
python keylogger.py --debug
python receiver.py --debug
📚 Educational Value
This project demonstrates:

System Monitoring: How keyloggers and screen capture work

Network Security: Encrypted communication protocols

Ethical Hacking: Responsible security testing

Cross-Platform Development: Multi-OS compatibility

Real-time Programming: Asynchronous data handling


📜 License
This project is licensed under the MIT License - see the LICENSE file for details.



