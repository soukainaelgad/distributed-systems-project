import os
from typing import Literal

import httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

PARCELLES_URL = os.getenv("PARCELLES_URL", "http://localhost:8000")
INGESTION_URL = os.getenv("INGESTION_URL", "http://100.114.67.33:8000")

CORRESPONDANCE = {"P1": "A", "P2": "B", "P3": "C"}


def gateway_id(parcelle_id: str) -> str:
    """Traduit un id de parcelle (P1) en id de gateway (A)."""
    return CORRESPONDANCE.get(parcelle_id, parcelle_id)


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


async def appeler(base_url, methode, chemin, json=None, params=None, nom="Service"):
    """Appelle un service interne et gère les erreurs."""
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            r = await client.request(
                methode, f"{base_url}{chemin}", json=json, params=params
            )
    except httpx.RequestError:
        raise HTTPException(status_code=503, detail=f"{nom} indisponible")
    if r.status_code >= 400:
        try:
            detail = r.json().get("detail", f"Erreur de {nom}")
        except ValueError:
            detail = f"Erreur de {nom}"
        raise HTTPException(status_code=r.status_code, detail=detail)
    return r.json()


async def etat(url):
    try:
        async with httpx.AsyncClient(timeout=2) as client:
            r = await client.get(f"{url}/docs")
        return "ok" if r.status_code == 200 else "erreur"
    except httpx.RequestError:
        return "indisponible"


@app.get("/health", tags=["Supervision"])
async def health():
    """État de la gateway et des services qu'elle utilise."""
    return {
        "gateway": "ok",
        "service_parcelles": await etat(PARCELLES_URL),
        "service_ingestion": await etat(INGESTION_URL),
    }


# ---------- Parcelles et capteurs (service Parcelles) ----------

@app.post("/api/parcelles", response_model=Parcelle, tags=["Parcelles"])
async def creer_parcelle(p: Parcelle):
    """Crée une parcelle avec ses seuils."""
    return await appeler(PARCELLES_URL, "POST", "/parcelles",
                         json=p.model_dump(), nom="Service Parcelles")


@app.get("/api/parcelles", response_model=list[Parcelle], tags=["Parcelles"])
async def lister_parcelles():
    """Liste toutes les parcelles."""
    return await appeler(PARCELLES_URL, "GET", "/parcelles", nom="Service Parcelles")


@app.get("/api/parcelles/{parcelle_id}", response_model=Parcelle, tags=["Parcelles"])
async def lire_parcelle(parcelle_id: str):
    """Renvoie une parcelle et ses seuils."""
    return await appeler(PARCELLES_URL, "GET", f"/parcelles/{parcelle_id}",
                         nom="Service Parcelles")


@app.post("/api/parcelles/{parcelle_id}/capteurs",
          response_model=CapteurOut, tags=["Capteurs"])
async def creer_capteur(parcelle_id: str, c: Capteur):
    """Ajoute un capteur à une parcelle."""
    return await appeler(PARCELLES_URL, "POST", f"/parcelles/{parcelle_id}/capteurs",
                         json=c.model_dump(), nom="Service Parcelles")


@app.get("/api/parcelles/{parcelle_id}/capteurs",
         response_model=list[CapteurOut], tags=["Capteurs"])
async def lister_capteurs(parcelle_id: str):
    """Liste les capteurs d'une parcelle."""
    return await appeler(PARCELLES_URL, "GET", f"/parcelles/{parcelle_id}/capteurs",
                         nom="Service Parcelles")


# ---------- Mesures et alertes (service d'ingestion) ----------

@app.get("/api/mesures/{parcelle_id}/derniere", tags=["Mesures"])
async def derniere_mesure(parcelle_id: str):
    """Dernière mesure d'une parcelle (cache Redis)."""
    return await appeler(INGESTION_URL, "GET",
                         f"/api/gateways/{gateway_id(parcelle_id)}/latest",
                         nom="Service d'ingestion")


@app.get("/api/mesures/{parcelle_id}/historique", tags=["Mesures"])
async def historique_mesures(parcelle_id: str):
    """Historique des mesures d'une parcelle."""
    return await appeler(INGESTION_URL, "GET",
                         f"/api/gateways/{gateway_id(parcelle_id)}/history",
                         nom="Service d'ingestion")


@app.get("/api/alertes", tags=["Alertes"])
async def lister_alertes():
    """Liste des alertes."""
    return await appeler(INGESTION_URL, "GET", "/api/alerts",
                         nom="Service d'ingestion")