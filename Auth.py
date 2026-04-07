from sqlalchemy.orm import Session
from database import Add_SignUP,Add_SignIN,Add_Logout
from utils import (validate_username_signup,validate_email_signup,validate_password_signup,validate_email_signin,validate_password_signin)
class Simple_SignUP_class:
    def __init__(self,user_name,email,password,role,Date):
        self.user_name=user_name
        self.email=email
        self.password=password
        self.role=role
        self.Date=Date
        
class Simple_SignIN_class:
    def __init__(self,email,password):
        # self.user_name=user_name
        self.email=email
        self.password=password
        
class Simple_Logout_class:
    def __init__(self,email):
        self.email=email
from utils import get_hashed_password
class SignUp:
    def add_Signup_Info(self,db:Session,req):
        validate_username_signup(req.user_name)
        validate_email_signup(req.email)
        validate_password_signup(req.password)
        hashed_password = get_hashed_password(req.password)

        signup_obj=Simple_SignUP_class(
            user_name=req.user_name,
            email=req.email,
            password=hashed_password,
            role=req.role,
            Date=req.Date
        )
        signup=Add_SignUP(
            db=db,
            user_name=signup_obj.user_name,
            email=signup_obj.email,
            password=signup_obj.password,
            role=signup_obj.role,
            Date=signup_obj.Date)
        
        return signup
    
    
    def add_Signin_Info(self,db:Session,req):
        validate_email_signin(req.email)
        validate_password_signin(req.password)
        signin_obj=Simple_SignIN_class(
            # user_name=req.user_name,
            email=req.email,
            password=req.password
        )
        #validation
        
        signin=Add_SignIN(
            db=db,
            # user_name=signin_obj.user_name,
            email=signin_obj.email,
            password=signin_obj.password)
        
        return signin  

    def add_Logout_Info(self,db:Session,req):
        logout_obj=Simple_Logout_class(
            email=req.email
        )
        logout=Add_Logout(
            db=db,
            email=logout_obj.email)
        
        return logout 

