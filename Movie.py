from database import add_Movie,get_movie,get_movie_byID,get_movieActorNatonality
from sqlalchemy.orm import Session
from fastapi import HTTPException

class Simple_Movie_Class:
    def __init__(self, title, total_seats, movie_revenue, oscar_nominated,production_id, release_year, actor_id):
        self.title = title
        self.total_seats = total_seats
        self.movie_revenue = movie_revenue
        self.oscar_nominated = oscar_nominated
        self.production_id = production_id
        self.release_year = release_year
        self.actor_id = actor_id

class Movieclass:
    def add_movie_func(self ,db:Session,req):
        
        movie_object=Simple_Movie_Class(
            title=req.title,
            total_seats=req.total_seats,
            movie_revenue=req.movie_revenue,
            oscar_nominated=req.oscar_nominated,
            production_id=req.production_id,
            release_year=req.release_year,
            actor_id=req.actor_id
        )
        
        moviee=add_Movie(
            db=db, 
            title=movie_object.title,
            total_seats=movie_object.total_seats,
            movie_revenue=movie_object.movie_revenue,
            oscar_nominated=movie_object.oscar_nominated,
            production_id=movie_object.production_id,
            release_year=movie_object.release_year,
            actor_id=movie_object.actor_id)
    
        return moviee
    
    # def get_Allmovie_func(self, db:Session):
    #     movies = get_movie(db)
    #     result = []
    #     for movie in movies:
    #         actor_ids=[]
    #         for actor in movie.actors: 
    #             actor_ids.append(actor.actor_id)
    #             result.append({
    #                 "title": movie.title,
    #                 "total_seats": movie.total_seats,
    #                 "movie_revenue": movie.movie_revenue,
    #                 "oscar_nominated": movie.oscar_nominated,
    #                 "production_id": movie.production_id,
    #                 "release_year": movie.release_year,
    #                 "actor_id": actor_ids
    #                 })
    #     return result
    
    def get_Allmovie_func(self, db: Session):
        movies = get_movie(db)
        result = []
        for movie in movies:
            actor_ids = []
            for actor in movie.actors:
                actor_ids.append(actor.actor_id)

            result.append({
                "title": movie.title,
                "total_seats": movie.total_seats,
                "movie_revenue": movie.movie_revenue,
                "oscar_nominated": movie.oscar_nominated,
                "production_id": movie.production_id,
                "release_year": movie.release_year,
                "actor_id": actor_ids,
                "message":None})

        return result

    
    def get_movie_BYID_func(self,db:Session,movie_id:int):
        movie = get_movie_byID(db, movie_id)
        if not movie:
            raise HTTPException(status_code=404, detail="no such movie ID found")
        actor_ids=[]
        for actor in movie.actors:
            actor_ids.append(actor.actor_id)
        return{
            "title":movie.title,
            "total_seats":movie.total_seats,
            "movie_revenue":movie.movie_revenue,
            "oscar_nominated":movie.oscar_nominated,
            "production_id":movie.production_id,
            "release_year":movie.release_year,
            "actor_id":actor_ids,
            "message":None}

    def movies_havingActore40_nationalityUSA(self,db:Session):
        movact=get_movieActorNatonality(db)
        if not movact:
            raise HTTPException(status_code=404, detail="no movie found having actor age less than 40 and having nationality USA")
        return movact
    
    