# # from sqlalchemy.orm import Session
# # from models import Movie,Actor

# # def movie_context(db: Session) -> dict:
    
# #     movies = db.query(Movie).all()
# #     context_movies = []

# #     for movie in movies:
# #         actors_data = []

# #         for actor in movie.actors:
# #             actors_data.append({
# #                 "actor_id": actor.actor_id,
# #                 "actor_name": actor.name,
# #                 "age": actor.age,
# #                 "gender": actor.gender,
# #                 "nationality": actor.nationality.country_name if actor.nationality else None
# #             })

# #         context_movies.append({
# #             "movie_id": movie.movie_id,
# #             "title": movie.title,
# #             "release_year": str(movie.release_year),
# #             "oscar_nominated": movie.oscar_nominated,
# #             "production_house": movie.production.name if movie.production else None,
# #             "actors": actors_data
# #         })

# #     return {
# #         "total_movies": len(context_movies),
# #         "movies": context_movies
# #     }

# from sqlalchemy.orm import Session
# from models import Movie, Actor, Nationality, ProductionHouse

# def movie_context(db: Session) -> dict:
#     """
#     Build a complete movie context containing:
#     - All production houses
#     - All nationalities
#     - All actors (linked or unlinked)
#     - All movies with their actors & production houses
#     """

#     # ==========================
#     # NATIONALITIES
#     # ==========================
#     nationalities = db.query(Nationality).all()
#     nationality_data = [
#         {
#             "nationality_id": n.nationality_id,
#             "country_name": n.country_name,
#             "continent": n.continent,
#             "hemisphere": n.hemisphere
#         }
#         for n in nationalities
#     ]

#     # ==========================
#     # ACTORS (ALL)
#     # ==========================
#     actors = db.query(Actor).all()
#     actor_data = [
#         {
#             "actor_id": a.actor_id,
#             "name": a.name,
#             "age": a.age,
#             "gender": a.gender,
#             "nationality": a.nationality.country_name if a.nationality else None
#         }
#         for a in actors
#     ]

#     # ==========================
#     # PRODUCTION HOUSES (ALL)
#     # ==========================
#     production_houses = db.query(ProductionHouse).all()
#     production_house_data = [
#         {
#             "production_id": p.production_id,
#             "name": p.name,
#             "detail": p.detail,
#             "country": p.country,
#             "founded_year": p.founded_year
#         }
#         for p in production_houses
#     ]

#     # ==========================
#     # MOVIES
#     # ==========================
#     movies = db.query(Movie).all()
#     movie_data = []

#     for m in movies:
#         movie_data.append({
#             "movie_id": m.movie_id,
#             "title": m.title,
#             "release_year": str(m.release_year),
#             "total_seats": m.total_seats,
#             "movie_revenue": m.movie_revenue,
#             "oscar_nominated": m.oscar_nominated,
#             "production_house": m.production.name if m.production else None,
#             "actors": [
#                 {
#                     "actor_id": a.actor_id,
#                     "name": a.name
#                 }
#                 for a in m.actors
#             ]
#         })

#     # ==========================
#     # FINAL CONTEXT
#     # ==========================
#     return {
#         "summary": {
#             "total_movies": len(movie_data),
#             "total_actors": len(actor_data),
#             "total_nationalities": len(nationality_data),
#             "total_production_houses": len(production_house_data)
#         },
#         "nationalities": nationality_data,
#         "actors": actor_data,
#         "production_houses": production_house_data,
#         "movies": movie_data
#     }

from sqlalchemy.orm import Session
from models import Movie, Actor, Nationality, ProductionHouse

def movie_context(db: Session) -> dict:
    # All movies
    movies = db.query(Movie).all()
    movies_data = []
    for movie in movies:
        actors_data = []
        for actor in movie.actors:
            actors_data.append({
                "actor_id": actor.actor_id,
                "actor_name": actor.name,
                "age": actor.age,
                "gender": actor.gender,
                "nationality": actor.nationality.country_name if actor.nationality else None
            })
        movies_data.append({
            "movie_id": movie.movie_id,
            "title": movie.title,
            "total_seats":movie.total_seats,
            "movie_revenue":movie.movie_revenue,
            "oscar_nominated": movie.oscar_nominated,
            "production_house": movie.production.name if movie.production else None,
            "release_year": str(movie.release_year),
            "actors": actors_data
        })

    all_actors = db.query(Actor).all()
    actors_data = []
    for actor in all_actors:
        actors_data.append({
            "actor_id": actor.actor_id,
            "actor_name": actor.name,
            "age": actor.age,
            "gender": actor.gender,
            "nationality": actor.nationality.country_name if actor.nationality else None,
            "movies": [m.title for m in actor.movies]  
        })

    all_nationalities = db.query(Nationality).all()
    nationalities_data = []
    for nat in all_nationalities:
        nationalities_data.append({
            "nationality_id": nat.nationality_id,
            "country_name": nat.country_name,
            "continent": nat.continent,
            "hemisphere": nat.hemisphere
        })

    all_productions = db.query(ProductionHouse).all()
    productions_data = []
    for prod in all_productions:
        productions_data.append({
            "production_id": prod.production_id,
            "name": prod.name,
            "detail": prod.detail,
            "country": prod.country,
            "founded_year": prod.founded_year
        })

    return {
        "total_movies": len(movies_data),
        "movies": movies_data,
        "total_actors": len(actors_data),
        "actors": actors_data,
        "total_nationalities": len(nationalities_data),
        "nationalities": nationalities_data,
        "total_production_houses": len(productions_data),
        "production_houses": productions_data
    }
