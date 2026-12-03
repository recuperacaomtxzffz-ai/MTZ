
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine
import models
from routes import auth, store

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="MTZX CLOUD API",
    description="Plataforma MTZX CLOUD",
    version="1.0.0"
)

origins = os.getenv("FRONTEND_ORIGINS", "*").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in origins],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(auth.router)
app.include_router(store.router)


@app.get("/")
def home():
    return {
        "name": "MTZX CLOUD",
        "message": "API funcionando",
        "version": "1.0.0"
    }


@app.get("/health")
def health():
    return {
        "status": "online",
        "service": "MTZX CLOUD"
    }
