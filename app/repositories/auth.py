from authx import AuthX, AuthXConfig
from fastapi.params import Depends
from passlib.hash import bcrypt_sha256
from sqlalchemy.orm import Session
from app.core.get_db import get_database
from app.models.masters import Master
config = AuthXConfig(
    JWT_SECRET_KEY="secretkey1234567890",
    JWT_ACCESS_COOKIE_NAME="access_token",
    JWT_TOKEN_LOCATION=["cookies"],
    JWT_ACCESS_TOKEN_EXPIRES=3600, #type: ignore
    JWT_COOKIE_CSRF_PROTECT=False,
    JWT_ALGORITHM="HS256"
)
auth = AuthX(config=config)

def hash_pass(password):
    hash = bcrypt_sha256.hash(password)
    return hash

def verify_password(password, hashed_password):
    return bcrypt_sha256.verify(password,hashed_password)

class Auth:
    def __init__(self, session: Session = Depends(get_database)): # type: ignore
        self.session = session

    def login(self,firstname:str,surname:str, password:str):
        user = self.session.query(Master).filter(Master.name== firstname, Master.surname == surname).first()
        if user and verify_password(password, user.hash_password):
            return auth.create_access_token(uid=str(user.id))
        return {"error": "incorrect login or password"}
    
    def register(self,firstname:str,surname:str, password:str):
        user = self.session.query(Master).filter(Master.name== firstname, Master.surname == surname).first()
        if user:
            return {"error": "пользователь с таким именем уже существует"}
        hash_password = hash_pass(password)
        new_user = Master(name=firstname, surname=surname, hash_password=hash_password)
        self.session.add(new_user)
        self.session.commit()
        return {"message": "access"}