from database import SessionLocal, SignUP
from utils import get_hashed_password

db = SessionLocal()

users = db.query(SignUP).all()
for user in users:
    # Check if password is already hashed
    if not user.password.startswith("$2b$"):
        user.password = get_hashed_password(user.password)

db.commit()
print("All passwords updated to hashed format.")
