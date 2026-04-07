from fastapi.testclient import TestClient #send fake http req to fastapi app
from unittest.mock import MagicMock, patch #magicmock creates a fake obj that pretends to be anythong and patch temporarily replaces a real thing with a fake one
#              only while the test is running, then restores it.
from maain import app
from database import get_db
from utils import create_access_token
client = TestClient(app)

def get_mock_db():
    return MagicMock()

app.dependency_overrides[get_db] = get_mock_db
 
 
def user_headers():
    token = create_access_token({"signup_id": 1, "role": "user"})
    return {"Authorization": f"Bearer {token}"}
 
 
def admin_headers():
    token = create_access_token({"signup_id": 1, "role": "admin"})
    return {"Authorization": f"Bearer {token}"}

class TestSignUp:
    def test_signup_success(self):
        with patch("maain.signUp_object.add_Signup_Info") as mock_fn:
            mock_fn.return_value = {"message": "User created successfully","user_name": "ahmed","email": "ahmed@test.com","password": "hashed","role": "user","Date": "2024-01-01"}
            response = client.post("/SignUP", json={"user_name": "ahmed","email": "ahmed@test.com", "message": "User created successfully","password": "pass123","role": "user","Date": "2024-01-01"})
            assert response.status_code == 200
            assert response.json() ["message"] == "User created successfully"
            
    def test_signup_invalid_email(self):
        response = client.post("/SignUP", json={"user_name": "ahmed","email": "invalid-email", "message": "User created successfully","password": "pass123","role": "user","Date": "2024-01-01"})
        assert response.status_code == 422
        
    def test_signup_short_password(self):
        response = client.post("/SignUP", json={"user_name": "ahmed","email": "ahmed@test.com", "message": "User created successfully","password": "short","role": "user","Date": "2025-01-01"})
        assert response.status_code == 400
        
    def test_missing_fields(self):
        response = client.post("/SignUP", json={"user_name": "ahmed","email": "ahmed@test.com"})    
        assert response.status_code == 422
class TestSignIn:
    def test_signin_success(self):
        mock_user = MagicMock()
        mock_user.email = "ahmed@test.com"
        mock_user.password = "hashed_password"
        mock_user.sigup_id = 1
        mock_user.role = "user"
        mock_user.user_session = False
        mock_db = MagicMock()
        mock_db.query.return_value.filter.return_value.first.return_value = mock_user
        app.dependency_overrides[get_db] = lambda: mock_db
        with patch("maain.verify_hash_password", return_value=True):
            response = client.post("/SignIN", data={
                "username": "ahmed@test.com",  # ← must be "username", not "email"
                "password": "pass123"
            })

        assert response.status_code == 200
        json_resp = response.json()
        assert "access_token" in json_resp
        assert json_resp["token_type"] == "bearer"

        app.dependency_overrides[get_db] = get_mock_db
            
            
    def test_signin_invalid_email(self):
        mock_db = MagicMock()
        mock_db.query.return_value.filter.return_value.first.return_value = None
        app.dependency_overrides[get_db] = lambda: mock_db
        response = client.post("/SignIN", data={"username": "invalid-email", "password": "pass123"})
        assert response.status_code == 400
        app.dependency_overrides[get_db] = get_mock_db 
    
    def test_signin_wrong_password(self):
        mock_user = MagicMock()
        mock_user.email = "ahmed@test.com"
        mock_user.password = "hashed_password"
        mock_user.sigup_id = 1
        mock_user.role = "user"
        mock_user.user_session = False
        mock_db = MagicMock()
        mock_db.query.return_value.filter.return_value.first.return_value = mock_user
        app.dependency_overrides[get_db] = lambda: mock_db
        with patch("maain.verify_hash_password", return_value=False):
            response = client.post("/SignIN", data={"username": "ahmed@test.com", "password": "wrongpass"})
            assert response.status_code == 400
            app.dependency_overrides[get_db] = get_mock_db
            
    def test_signin_missing_fields(self):
        response = client.post("/SignIN",data={"username": "ahmed@test.com"})
        assert response.status_code == 422
        
class TestLogout:
    def test_Logout_success(self):
        with patch("maain.signUp_object.add_Signin_Info") as mock_fn:
            mock_fn .return_value = {"message": "Logout successfully", "email": "ahmed@test.com"}
            response = client.post("/Logout", json={"email": "ahmed@test.com"})
            assert response.status_code == 200
            assert response.json() ["message"] == "Logout successfully"
            
    def test_logout_invalid_email(self):
        with patch("maain.signUp_object.add_Logout_Info") as mock_fn:
            mock_fn.return_value = {"message": "Logged out successfully"}
            response = client.post("/Logout", json={"email": "invalid-email"})
            assert response.status_code == 200
        
    def test_logout_missing_fields(self):
        response = client.post("/Logout", json={})
        assert response.status_code == 422
class TestAddMovie:
    def test_add_movie_success(self):
        with patch("maain.movie_obj.add_movie_func") as mock_fn:
            mock_fn.return_value = {"title": "Inception","total_seats": 150,"movie_revenue": 500000,"oscar_nominated": True,"production_id": 1,"release_year": "2010-07-16","actor_id": [1, 2],"message": "Movie added successfully"}
            response = client.post("/add_movies", json={"title": "Inception","total_seats": 150,"movie_revenue": 500000,"oscar_nominated": True,"production_id": 1,"release_year": "2010-07-16","actor_id": [1, 2] }, headers=admin_headers())
            assert response.status_code == 200
            assert response.json()["title"] == "Inception"
            
        def test_add_movie_missing_fields(self):
            response = client.post("/add_movies", json={"title": "Inception"}, headers=admin_headers())
            assert response.status_code == 422
         
        def test_add_movie_invalid_data(self):
            response = client.post("/add_movies", json={"title": "Inception", "total_seats": "not a number"}, headers=admin_headers())
            assert response.status_code == 422
               
class TestGetAllMovies:
    def test_get_all_movies_success(self):
        with patch("maain.movie_obj.get_Allmovie_func") as mock_fn:
            mock_fn.return_value = [{"title": "Inception", "total_seats": 150,"movie_revenue": 500000,"oscar_nominated": True,"production_id": 1,"release_year": "2010-07-16","actor_id": [1, 2], "message": "Movies retrieved successfully"}]
            response = client.get("/get_all_movies", headers=user_headers())
            assert response.status_code == 200
            assert isinstance(response.json(), list)
            assert response.json()[0]["title"] == "Inception"
    
    def test_get_all_movies_unauthorized(self):
        response = client.get("/get_all_movies")
        assert response.status_code == 401
        
class TestGetMovieById:
    def test_get_movie_by_id_success(self):
        with patch("maain.movie_obj.get_movie_BYID_func") as mock_fn:
            mock_fn.return_value = {"title": "Inception", "total_seats": 150,"movie_revenue": 500000,"oscar_nominated": True,"production_id": 1,"release_year": "2010-07-16","actor_id": [1, 2], "message": "Movies retrieved successfully"}
            response = client.get("/get_movie_by-id?movie_id=1", headers=user_headers())
            assert response.status_code == 200
            assert response.json()["title"] == "Inception"
         
        def test_get_movie_by_id_not_found(self):
            with patch("maain.movie_obj.get_movie_BYID_func") as mock_fn:
                mock_fn.return_value = None
                response = client.get("/get_movie_by-id?movie_id=999", headers=user_headers())
                assert response.status_code == 404
                
from maain import app, actor_obj, admin_check            
def fake_admin_check():
        return {"role": "admin"}                  
class TestAddActor:
    
    def test_add_actor_success(self):
        app.dependency_overrides[admin_check] = fake_admin_check
        actor_obj.add_actor_func = MagicMock(return_value={ "name": "Leonardo DiCaprio", "age": 45,"gender": "Male","id": 1})
        response = client.post("/add_actors",json={"name": "Leonardo DiCaprio", "age": 45, "gender": "Male","nationality_id": 1})

        assert response.status_code == 200
        assert response.json()["name"] == "Leonardo DiCaprio"
        app.dependency_overrides = {}
    
    def test_add_actor_missing_fields(self):
        response = client.post("/add_actors", json={"name": "Leonardo DiCaprio"})
        assert response.status_code == 401
     
    def test_add_actor_invalid_data(self):
        response = client.post("/add_actors", json={"name": "Leonardo DiCaprio", "age": "not a number", "gender": "Male", "nationality_id":1})
        assert response.status_code == 401 
class TestGetAllActorsOfMovieID:
    def test_get_all_actors_of_movie_id_success(self):
        with patch("maain.actor_obj.get_ALLactor_OfMovieID_func") as mock_fn:
            mock_fn.return_value = [{"name": "Leorando DiCaprio", "age": 45,"gender": "Male","id":1, "message": "Actors retrieved successfully"}]
            response = client.get("/get_all_actor_ofmovieID?movie_id=1", headers=user_headers())
            assert response.status_code == 200
            assert isinstance(response.json(),list)
            assert response.json()[0]["name"] == "Leorando DiCaprio"

