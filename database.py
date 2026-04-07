from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,Session
from models import Movie,Actor,Nationality,ProductionHouse,SignUP
from fastapi import HTTPException,Depends
from typing import List
from datetime import date
from pydantic import EmailStr
from typing import Optional
DATABASE_URL ="postgresql://postgres:zohrish@localhost:5432/moviedatabase"
# DATABASE_URL = "postgresql://neondb_owner:npg_kcIXYHGS87dZ@ep-spring-silence-ai0bb99h-pooler.c-4.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
engine=create_engine(DATABASE_URL)
SessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)

from models import Base
Base.metadata.create_all(bind=engine)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

def Add_SignUP(db:Session,user_name:str, email:EmailStr,password:str,role:str,Date:date):
    existing_username=db.query(SignUP).filter(SignUP.user_name==user_name).first()
    existing_email=db.query(SignUP).filter(SignUP.email==email).first()
    if existing_username and existing_email:
        return {"message":"username and email already exist","user_name": None,
        "email": None,
        "password": None,
        "Date": None}
    elif existing_username:
        return {"message":"user name already exist",
        "user_name": None,
        "email": None,
        "password": None,
        "Date": None}
    elif existing_email:
        return {"message":"email already exist",
        "user_name": None,
        "email": None,
        "password": None,
        "Date": None}
    
    
    signup=SignUP(user_name=user_name, email=email, password=password,role=role, Date=Date)
    db.add(signup)
    db.commit()
    db.refresh(signup)
    return {
        "message":"Added successfully",
        "user_name":signup.user_name,
        "email":signup.email,
        "password":signup.password,
        "role":signup.role,
        "Date":signup.Date 
    }
    
# def Add_SignIN(db: Session, user_name: Optional[str], email: Optional[str], password: str):
#     if user_name:
#         user = db.query(SignUP).filter(SignUP.user_name == user_name).first()
#     else:
#         user = db.query(SignUP).filter(SignUP.email == email).first()
#     if not user:
#         return {"message": "invalid username/email"}
#     if user.password != password:
#         return {"message": "invalid password"}
#     user.user_session = True
#     db.commit()
#     return {"message": "login successfully","signup_id": user.sigup_id }
from utils import create_access_token,create_refresh_token,verify_hash_password
def Add_SignIN(db: Session, email: str, password: str):
    user = db.query(SignUP).filter(SignUP.email == email).first()
    if not user:
        return {"message": "invalid email"}
    # if user.password != password:
    #     return {"message": "invalid password"}
    if not verify_hash_password(password,user.password):
        return{"message":"invalid password"}
    if user.user_session:
        return{"message":"user signed in already"}
    user.user_session = True
    db.commit()
    token_data={"username":user.user_name,"signup_id":user.sigup_id}
    access_token=create_access_token(token_data)
    refresh_token=create_refresh_token(token_data)
    return {"message": "login successfully",
            "signup_id": user.sigup_id,
            "access_token":access_token,
            "refresh_token":refresh_token}


# def Add_Logout(db:Session,signup_id:int):
#     user=db.query(SignUP).filter(SignUP.sigup_id==signup_id).first()
#     if not user:
#         raise HTTPException(status_code=404,detail="id not found")
#     # session=db.query(SignUP).filter(SignUP.user_session==True)
#     if not user.user_session:
#         return{"message":"user not logged in"}
#     user.user_session=False
#     db.commit()
#     return{"message":"logout successfully"}
def Add_Logout(db: Session, email: str):
    user = db.query(SignUP).filter(SignUP.email == email).first()
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    if not user.user_session:
        return {"message": "User is not logged in"}
    
    user.user_session = False
    db.commit()
    
    return {"message": "Logout successfully"}

def check_signed_in(signup_id:int,db:Session=Depends(get_db)):
    user=db.query(SignUP).filter(SignUP.sigup_id==signup_id).first()
    if not user:
        raise HTTPException(status_code=404,detail="not such signup id found") 
    if not user.user_session:
        raise HTTPException(status_code=404,detail="user not signed in yet")
    return user

def check_signin_byemail(email:str,db:Session):
    check=db.query(SignUP).filter(SignUP.email==email,SignUP.user_session==True).first()
    if not check:
        raise HTTPException(status_code=401,detail="User is not signed in. Please sign in first.")
    return check

def add_Movie(db:Session,title:str,total_seats:int,movie_revenue:int,oscar_nominated:bool,production_id:int,release_year: date, actor_id: List[int]): 
   
    actors= db.query(Actor).filter(Actor.actor_id.in_(actor_id)).all() 
    if not actors:
        raise HTTPException(status_code=404,detail="no such actor id exixt")
    
    movie=Movie(title=title, total_seats=total_seats, movie_revenue=movie_revenue,oscar_nominated=oscar_nominated,production_id=production_id,release_year=release_year)
    
    movie.actors = actors
    db.add(movie)
    db.commit()
    db.refresh(movie)
    
    actor_ids=[]
    for actor in movie.actors:
        actor_ids.append(actor.actor_id)
    
    return {
        "message":"movie added successfully",
        "title": movie.title,
        "total_seats": movie.total_seats,
        "movie_revenue": movie.movie_revenue,
        "oscar_nominated": movie.oscar_nominated,
        "production_id": movie.production_id,
        "release_year": movie.release_year,
        "actor_id": actor_ids
    }

# def add_Movie(db:Session,title:str,total_seats:int,movie_revenue:int,oscar_nominated:bool,production_id:int,release_year: date, actor_id: List[int]): 
#     user=db.query(SignUP).filter(SignUP.user_session==True).first()
#     if user:
#         actors= db.query(Actor).filter(Actor.actor_id.in_(actor_id)).all() 
#         if not actors:
#             raise HTTPException(status_code=404,detail="no such actor id exixt")
    
#         movie=Movie(title=title, total_seats=total_seats, movie_revenue=movie_revenue,oscar_nominated=oscar_nominated,production_id=production_id,release_year=release_year)
    
#         movie.actors = actors
#         db.add(movie)
#         db.commit()
#         db.refresh(movie)
    
#         actor_ids=[]
#         for actor in movie.actors:
#             actor_ids.append(actor.actor_id)
    
#         return {
#             "title": movie.title,
#             "total_seats": movie.total_seats,
#             "movie_revenue": movie.movie_revenue,
#             "oscar_nominated": movie.oscar_nominated,
#             "production_id": movie.production_id,
#             "release_year": movie.release_year,
#             "actor_id": actor_ids
#         }
#     else:
#         return{"message":"user not signed in yet"}

def get_movie(db:Session):
    return db.query(Movie).all()

def get_movie_byID(db:Session,movie_id:int):
    return db.query(Movie).filter(Movie.movie_id == movie_id).first()

def get_actors_above_50(db:Session,movie_id:int):
    return db.query(Actor).join(Movie.actors).filter(Movie.movie_id==movie_id,Actor.age>50).all()

def add_Actors(db:Session,name=str,age=int ,gender=str,nationality_id=int):
    actors=Actor(name=name,age=age ,gender=gender,nationality_id=nationality_id)
    db.add(actors)
    db.commit()
    db.refresh(actors)
    return{
        "name":actors.name,
        "age": actors.age,
        "gender":actors.gender,
        "nationality_id":actors.nationality_id
    }

def get_movieActorNatonality(db:Session):
    return db.query(Movie).join(Movie.actors).join(Actor.nationality).filter(Actor.age>65).filter(Nationality.country_name.ilike("USA")).all() 
    

def get_All_Actor(db:Session):
    return db.query(Actor).all()

def get_All_Actor_ofMovieID(db:Session,movie_id:int):
    return db.query(Movie).filter(Movie.movie_id == movie_id).first()

def get_Actor_byID(db:Session,actor_id:int):
    return db.query(Actor).filter(Actor.actor_id==actor_id).first()

def get_Actors_fromUSA(db:Session):
    return db.query(Actor).join(Nationality).filter(Nationality.country_name.ilike("USA")).all()

def update_ActorName(db:Session,actor_id:int):
    return db.query(Actor).filter(Actor.actor_id==actor_id).first()



def Add_Nationality(db:Session,country_name=str,continent=str,hemisphere=str):
        nationality=Nationality(country_name=country_name,continent=continent,hemisphere=hemisphere)
        db.add(nationality)
        db.commit()
        db.refresh(nationality)
        return {
            "country_name": nationality.country_name,
            "continent":nationality.continent,
            "hemisphere": nationality.hemisphere
        }


def get_All_Nationalities(db:Session):
    return db.query(Nationality).all()

def get_Nationality_byID(db,nationality_id:int):
    return db.query(Nationality).filter(Nationality.nationality_id==nationality_id).first()

def Add_ProductionHouse(db:Session, name:str, detail:str, country:str, founded_year:int):
    production_house=ProductionHouse(name=name, detail=detail, country=country, founded_year=founded_year)
    db.add(production_house)
    db.commit()
    db.refresh(production_house)
    return{
        "name":production_house.name,
        "detail":production_house.detail,
        "country":production_house.country,
        "founded_year":production_house.founded_year
    }

def get_All_ProductionHouse(db:Session):
    return db.query(ProductionHouse).all()

def get_ProductionHouses_byID(db:Session,production_id:int):
    return db.query(ProductionHouse).filter(ProductionHouse.production_id==production_id).first()

def search_productionHouse(db:Session,detail:str):
    return db.query(ProductionHouse).filter(ProductionHouse.detail.ilike(f"%{detail}%")).all()

def get_all_movies_asDict(db: Session):
    movie_info = db.query(Movie).all()
    movie_list = []

    for movie in movie_info:
        movie_list.append({
            "title": movie.title,
            "total_seats": movie.total_seats,
            "movie_revenue": movie.movie_revenue,
            "oscar_nominated": movie.oscar_nominated,
            "production_id": movie.production_id,
            "release_year": movie.release_year.strftime("%Y-%m-%d") if movie.release_year else None,
            "actors": [{"id": actor.actor_id, "name": actor.name} for actor in movie.actors]  # <-- fix here
        })

    return movie_list


def get_all_actor_asDict(db: Session):
    actor_info = db.query(Actor).all()
    actor_list = []

    for act in actor_info:
        actor_list.append({
            "name": act.name,
            "age": act.age,
            "gender": act.gender,
            "nationality_id": act.nationality_id
        })

    return actor_list


        
        
    