from fastapi import FastAPI

import models
from database import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="SpotIt API")

@app.get("/")
def home():
    return {"message": "SpotIt API is running"}