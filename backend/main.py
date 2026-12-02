from datetime import timedelta
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

import models, schemas, security, emailer
from database import engine, get_db, Base

Base.metadata.create_all(bind=engine)
app = FastAPI(title="SpotIt API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "SpotIt API is running"}

@app.post("/auth/register", status_code=201)
def register(data: schemas.UserCreate, db: Session = Depends(get_db)):
    email = data.email.lower()
    if not security.is_college_email(email):
        raise HTTPException(400, "Please use your college email address")
    user = db.query(models.User).filter(models.User.email == email).first()
    if user and user.is_verified:
        raise HTTPException(400, "Email already registered")
    if not user:
        user = models.User(email=email)
        db.add(user)
    user.name = data.name
    user.password_hash = security.hash_password(data.password)
    code = security.make_code()
    user.verify_code = code
    user.verify_expires = security.utcnow_naive() + timedelta(minutes=10)
    db.commit()
    emailer.send_verification_code(email, code)
    return {"message": "Verification code sent to your college email"}