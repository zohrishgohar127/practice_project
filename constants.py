# constants.py
from typing import List

# Movie & Actor Constants
GENRES: List[str] = [
    "Action", "Comedy", "Drama", "Fantasy", "Horror", "Mystery",
    "Romance", "Thriller", "Sci-Fi", "Documentary"
]

GENDERS: List[str] = ["Male", "Female", "Other"]

OSCAR_NOMINATED_OPTIONS: List[bool] = [True, False]

# Nationality Constants
CONTINENTS: List[str] = [
    "Asia", "Europe", "North America", "South America",
    "Africa", "Oceania", "Antarctica"
]

HEMISPHERES: List[str] = ["Northern", "Southern", "Eastern", "Western"]

COUNTRIES: List[str] = [
    "USA", "UK", "India", "Canada", "France", "Germany",
    "Australia", "Japan", "China", "Brazil"
]

# Production House Constants
DEFAULT_PRODUCTION_HOUSES: List[str] = [
    "Warner Bros", "Universal Pictures", "20th Century Fox",
    "Paramount Pictures", "Columbia Pictures", "Disney",
    "Lionsgate", "Metro-Goldwyn-Mayer"
]

# User Auth & Messages
AUTH_MESSAGES = {
    "signup_success": "Added successfully",
    "signup_fail_username": "User name already exist",
    "signup_fail_email": "Email already exist",
    "signup_fail_both": "Username and email already exist",
    "signin_success": "Login successfully",
    "signin_fail_user": "Invalid username/email",
    "signin_fail_pass": "Invalid password",
    "logout_success": "Logout successfully",
    "logout_fail": "User not logged in"
}

# GPT Chat Constants
GPT_MODEL: str = "gpt-4"
GPT_TEMPERATURE: float = 0.6
GPT_MAX_TOKENS: int = 3000

# System prompt template for movie assistant
SYSTEM_PROMPT_TEMPLATE: str = """
You are a knowledgeable movie assistant. 

Your task is to answer user queries **only using the information provided in the movie context** below. 
Do not invent or assume any information that is not included in the context.
Always list **all items** in the context; do not summarize or skip any.


--- Movie Context Start ---
{context_data}
--- Movie Context End ---

When responding:
- Be concise and accurate.
- Focus only on the relevant details.
- Use complete sentences and proper grammar.
- If the answer cannot be found in the context, reply: "I cannot answer that based on the given context."
"""


# User instruction templates
USER_INSTRUCTIONS = {
    "get_movie_info": "Give me all details about the movie: {movie_title}.",

    "get_actor_info": "Provide complete details of actor: {actor_name}.",

    "list_actors_in_movie": 
        "List ALL actors in the movie: {movie_title}. "
        "Do NOT skip any actor.",

    "actors_above_age": 
        "List ALL actors in movie {movie_title} above age {age}. "
        "Return the complete list.",

    "actors_from_country": 
        "List ALL actors in movie {movie_title} from {country}. "
        "Return every matching actor.",

    "production_house_info": 
        "Give complete information about the production house: {production_house}.",

    "list_all_production_houses":
        "List ALL production house names available in the context. "
        "Return the FULL list. Do NOT return only a few examples.",

    "list_all_movies":
        "List ALL movie names available in the context. "
        "Return the complete list without omissions.",

    "list_all_actors":
        "List ALL actor names available in the context. "
        "Do NOT summarize or shorten the list.",

    "list_all_nationalities":
        "List ALL nationalities available in the context. "
        "Return every nationality."
}


# Error handling messages in chat
GPT_ERROR_MESSAGES = {
    "no_context": "No movie context available to answer the query.",
    "invalid_query": "Cannot answer the question based on the provided context.",
    "memory_expired": "Your chat session memory has expired. Please start a new session."
}

# General CRUD Messages
MESSAGES = {
    "movie_not_found": "No such movie ID found",
    "actor_not_found": "Actor not found",
    "actors_not_in_movie": "No actors in this movie",
    "nationality_not_found": "Nationality not found",
    "production_house_not_found": "Production house not found",
    "no_actors_usa": "No actor found that belongs to USA",
    "no_actor_above_50": "No actor found above 50"
}

# Default Pagination / Limits
DEFAULT_PAGE_SIZE: int = 10
MAX_PAGE_SIZE: int = 50
