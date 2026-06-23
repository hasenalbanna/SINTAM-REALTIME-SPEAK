from fastapi import FastAPI
import uvicorn
from database import init_db

app = FastAPI(title="Sinhala AI Voice Assistant API")

@app.on_event("startup")
def on_startup():
    init_db()

@app.get("/")
def read_root():
    return {"message": "Sinhala AI Voice Assistant is running!"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
