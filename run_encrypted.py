from cryptography.fernet import Fernet
import os

# Read the key
with open("secret.key", "rb") as f:
    key = f.read()

# Load encrypted FastAPI code
with open("main.enc", "rb") as f:
    encrypted = f.read()

# Decrypt and execute
exec(Fernet(key).decrypt(encrypted))
