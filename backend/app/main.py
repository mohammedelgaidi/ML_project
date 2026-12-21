from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
 
# Initialisation de l'application FastAPI
app = FastAPI(
    title="Mining Process Quality Prediction API",
    description="API industrielle de prédiction des concentrations en Fer et en Silice (procédé de flottation).",
    version="1.0.0",
)

# Configuration CORS pour autoriser les requêtes du futur frontend React (Vite/CRA)
origins = [
    "http://localhost:3000",
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["Root"])
def read_root():
    """Point d'entrée racine de l'API."""
    return {
        "message": "Bienvenue sur l'API Mining Process Quality Prediction",
        "docs_url": "/docs",
    }


@app.get("/health", tags=["Health"])
def health_check():
    """Vérification de l'état de santé du service backend."""
    return {
        "status": "healthy",
        "service": "mining-quality-prediction-api",
        "version": "1.0.0",
    }