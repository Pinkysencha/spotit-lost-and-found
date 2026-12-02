import os, secrets
from datetime import datetime, timedelta, timezone
import bcrypt, jwt
from dotenv import load_dotenv

load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"
EXPIRE_MINUTES = 60 * 24  # login lasts 1 day
ALLOWED_DOMAINS = [
    d.strip().lower()
    for d in os.getenv("ALLOWED_EMAIL_DOMAINS", "").split(",") if d.strip()
]

def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def verify_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode(), hashed.encode())

def create_token(user_id: int) -> str:
    expires = datetime.now(timezone.utc) + timedelta(minutes=EXPIRE_MINUTES)
    return jwt.encode({"sub": str(user_id), "exp": expires}, SECRET_KEY, algorithm=ALGORITHM)

def is_college_email(email: str) -> bool:
    return email.lower().rsplit("@", 1)[-1] in ALLOWED_DOMAINS

def make_code() -> str:
    return f"{secrets.randbelow(1_000_000):06d}"

def codes_match(a: str, b: str) -> bool:
    return secrets.compare_digest(a, b)

def utcnow_naive() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)