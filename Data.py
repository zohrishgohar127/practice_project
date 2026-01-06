from database import get_all_movies_asDict,get_all_actor_asDict

def all_moviesactors_fromdb(db):
    return {
        "movies":get_all_movies_asDict(db),
        "actors":get_all_actor_asDict(db)
        
    }

from database import SessionLocal
import json

if __name__ == "__main__":
    # Create a DB session
    db = SessionLocal()
    
    # Fetch movies and actors
    data = all_moviesactors_fromdb(db)
    
    # Print raw dictionary
    print(data)
    
    # Print nicely formatted JSON
    print("\nPretty JSON format:")
    print(json.dumps(data, indent=4))
