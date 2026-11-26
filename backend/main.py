from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "In development"}

@app.get("/health")
def health_check():
    return {"message": "Server online"}