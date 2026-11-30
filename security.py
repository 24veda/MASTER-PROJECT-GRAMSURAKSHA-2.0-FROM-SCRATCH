import hashlib, secrets
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, InvalidHashError
ph=PasswordHasher()
def hash_password(password:str)->str: return ph.hash(password)
def verify_password(password:str, encoded:str)->bool:
    try: return ph.verify(encoded,password)
    except (VerifyMismatchError,InvalidHashError): return False
def new_token()->str: return secrets.token_urlsafe(36)
def token_hash(token:str)->str: return hashlib.sha256(token.encode()).hexdigest()
