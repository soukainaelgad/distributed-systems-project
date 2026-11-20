import os
from typing import Literal

import httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

PARCELLES_URL = os.getenv("PARCELLES_URL", "http://localhost:8000")

app = FastAPI(
    title="API Gateway - Supervision IoT agricole",
    description="Point d'entrée REST unique du système. "
    "Elle transmet les appels aux services internes.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class Seuils(BaseModel):
    humidite_sol_min: float
    humidite_sol_max: float
    temperature_min: float
    temperature_max: float
    humidite_air_min: float
    humidite_air_max: float


class Parcelle(BaseModel):
    id: str
    nom: str
    seuils: Seuils


class Capteur(BaseModel):
    id: str
    type: Literal["humidite_sol", "temperature", "humidite_air"]


class CapteurOut(Capteur):
    parcelle_id: str


async def appeler(methode: str, chemin: str, json=None):
    """Appelle le service Parcelles et gère les erreurs."""
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            r = await client.request(methode, f"{PARCELLES_URL}{chemin}", json=json)
    except httpx.RequestError:
        raise HTTPException(status_code=503, detail="Service Parcelles indisponible")
    if r.status_code >= 400:
        try:
            detail = r.json().get("detail", "Erreur du service Parcelles")
        except ValueError:
            detail = "Erreur du service Parcelles"
        raise HTTPException(status_code=r.status_code, detail=detail)
    return r.json()


@app.get("/health", tags=["Supervision"])
async def health():
    """État de la gateway et des services qu'elle utilise."""
    try:
        async with httpx.AsyncClient(timeout=2) as client:
            r = await client.get(f"{PARCELLES_URL}/docs")
        parcelles = "ok" if r.status_code == 200 else "erreur"
    except httpx.RequestError:
        parcelles = "indisponible"
    return {"gateway": "ok", "service_parcelles": parcelles}


@app.post("/api/parcelles", response_model=Parcelle, tags=["Parcelles"])
async def creer_parcelle(p: Parcelle):
    """Crée une parcelle avec ses seuils."""
    return await appeler("POST", "/parcelles", json=p.model_dump())


@app.get("/api/parcelles", response_model=list[Parcelle], tags=["Parcelles"])
async def lister_parcelles():
    """Liste toutes les parcelles."""
    return await appeler("GET", "/parcelles")


@app.get("/api/parcelles/{parcelle_id}", response_model=Parcelle, tags=["Parcelles"])
async def lire_parcelle(parcelle_id: str):
    """Renvoie une parcelle et ses seuils."""
    return await appeler("GET", f"/parcelles/{parcelle_id}")


@app.post(
    "/api/parcelles/{parcelle_id}/capteurs",
    response_model=CapteurOut,
    tags=["Capteurs"],
)
async def creer_capteur(parcelle_id: str, c: Capteur):
    """Ajoute un capteur à une parcelle."""
    return await appeler("POST", f"/parcelles/{parcelle_id}/capteurs", json=c.model_dump())


@app.get(
    "/api/parcelles/{parcelle_id}/capteurs",
    response_model=list[CapteurOut],
    tags=["Capteurs"],
)
async def lister_capteurs(parcelle_id: str):
    """Liste les capteurs d'une parcelle."""
    return await appeler("GET", f"/parcelles/{parcelle_id}/capteurs")

