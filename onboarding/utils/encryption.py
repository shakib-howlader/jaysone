from cryptography.fernet import Fernet
from django.conf import settings
import base64
import hashlib

def _get_key():
    """
    Derive a stable Fernet Key from the Django SECRET_KEY.

    """

    digest = hashlib.sha256(settings.SECRET_KEY.encode()).digest()
    key = base64.urlsafe_b64encode(digest)
    return Fernet(key)

def encrypt(value: str) -> str:
    if value in (None, ""):
        return value
    
    fernet = _get_key()
    return fernet.encrypt(value.encode()).decode()

def decrypt(value: str) -> str:
    if value in (None, ""):
        return value
    
    fernet = _get_key()
    return fernet.decrypt(value.encode()).decode()