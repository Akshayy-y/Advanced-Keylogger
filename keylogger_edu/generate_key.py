from cryptography.fernet import Fernet

# Generate a proper Fernet key
key = Fernet.generate_key()
print("Generated Fernet key:")
print(key.decode())
print("\nCopy this key to your config.py file")