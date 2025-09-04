from passlib.context import CryptContext

context = CryptContext(schemes=["bcrypt"])

def hash_password(password:str):
    return context.hash(password)