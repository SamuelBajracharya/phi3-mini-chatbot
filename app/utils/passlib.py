from passlib.context import CryptContext

passlib_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str):
    return passlib_context.hash(password)

def verify_password(str_password: str, hashed_password: str):
    return passlib_context.verify(str_password, hashed_password)