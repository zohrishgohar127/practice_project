import re
from fastapi import HTTPException
from email_validator import validate_email, EmailNotValidError
from fastapi.security import OAuth2PasswordBearer

def validate_username_signup(username: str):
    if not username or username.strip() == "":
        raise HTTPException(status_code=400, detail="Username cannot be empty")
    if len(username) < 3 or len(username) > 20:
        raise HTTPException(status_code=400, detail="Username must be between 3 and 20 characters")
    return True

def validate_email_signup(email: str):
    try:
        validate_email(email)
    except EmailNotValidError:
        raise HTTPException(status_code=400, detail="Invalid email format")
    return True

def validate_password_signup(password: str):
    if not password:
        raise HTTPException(status_code=400, detail="Password cannot be empty")
    if len(password) < 10:
        raise HTTPException(status_code=400, detail="Password must be at least 10 characters long")
    
    pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{10,}$"
    if not re.match(pattern, password):
        raise HTTPException(
            status_code=400,
            detail="Password must contain at least one uppercase letter, one lowercase letter, one digit, and one special character"
        )
    return True

def validate_email_signin(email: str):
    try:
        validate_email(email)
    except EmailNotValidError:
        raise HTTPException(status_code=400, detail="Invalid email format")
    return True

def validate_password_signin(password: str):
    if not password:
        raise HTTPException(status_code=400, detail="Password cannot be empty")
    if len(password) < 10:
        raise HTTPException(status_code=400, detail="Password must be at least 10 characters long")
    return True

from passlib.context import CryptContext
from datetime import datetime,timedelta
import jwt
from fastapi import Depends,HTTPException,status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from sqlalchemy.orm import Session

# python -c "import secrets; print(secrets.token_hex(32))"  used to generate secret key through terminal
SECRET_KEY="c2cd53f31fa9f9a5b791a9d73045497dca78d3ef9256ff2450819c82f2b7772f"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_Minutes=30
REFRESH_TOKEN_EXPIRE_DAYS=7

outh2_scheme=OAuth2PasswordBearer(tokenUrl="/SignIN")#read access token from incoming request
password_context = CryptContext(schemes=["bcrypt"], deprecated="auto")#secure password(hash and varify)

def get_hashed_password(password:str)->str:
    return password_context.hash(password[:72]) 
def verify_hash_password(password: str, hashed_password: str) -> bool:
    return password_context.verify(password[:72], hashed_password)
# def verify_hash_password(password:str, hashed_password:str)->bool:
#     return password_context.verify(password,hashed_password)

def create_access_token(data:dict, expire_time:int=ACCESS_TOKEN_EXPIRE_Minutes):
    encode_data=data.copy()
    expiry=datetime.utcnow()+timedelta(minutes=expire_time)
    encode_data.update({"exp":expiry})
    encoded_jwt=jwt.encode(encode_data,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_jwt


def create_refresh_token(data:dict,expiry_time:int=REFRESH_TOKEN_EXPIRE_DAYS):
    encode_data=data.copy()
    expiry_time=datetime.utcnow()+timedelta(days=expiry_time)
    encode_data.update({"exp":expiry_time})
    encoded_jwt=jwt.encode(encode_data,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_jwt

def user_check(token:str=Depends(outh2_scheme)):
    try:
        payload=jwt.decode(token, SECRET_KEY,algorithms=ALGORITHM)
        user_id:int=payload.get("signup_id")
        role:str=payload.get("role")
        if not user_id or not role:
            raise HTTPException(status_code=401,detail="Invalid Token")
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="invalid or expired token")
    
def admin_check(user:dict=Depends(user_check)):
    if user["role"]!="admin":
        raise HTTPException(status_code=403,detail="admins only")
    return user

# def admin_check(user:dict=Depends(get_user),db:Session=Depends(get_db)):
#     user_id=user["signup_id"]
#     db_user=db.query(SignUP).filter(SignUP.sigup_id==user_id).first()
#     if not db_user:
#         raise HTTPException(status_code=401,detail="user not found")
#     if db_user.role!="admin":
#         raise HTTPException(status_code=403,detail="admins only")
#     return db_user

def user_check(user:dict=Depends(user_check)):
    if user["role"]!="user":
        raise HTTPException(status_code=403,detail="users only")
    return user
       