from fastapi import FastAPI

app = FastAPI(title="SpotIt API")

@app.get("/")
def home():
    return {"message": "SpotIt API is running"}