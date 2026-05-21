from cryptography.fernet import Fernet

from app.core.aws import get_secret

secret = get_secret()

cipher = Fernet(secret["fernet_key"].encode())

def encrypt_value(value: str) -> str:
    return cipher.encrypt(value.encode()).decode()

def decrypt_value(value: str) -> str:
    return cipher.decrypt(value.encode()).decode()