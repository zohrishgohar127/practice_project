import re
from fastapi import HTTPException
from email_validator import validate_email, EmailNotValidError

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
