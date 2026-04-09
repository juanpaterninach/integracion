from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import solicitudes
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(solicitudes.router)

@app.get("/")
def home():
    return {"message": "Sistema de Asesorías CECAR funcionando"}
