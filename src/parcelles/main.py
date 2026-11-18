from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
parcelles = []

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

@app.post("/parcelles")
def creer(p: Parcelle):
    for existante in parcelles:
        if existante.id == p.id:
            raise HTTPException(status_code=400, detail="Cette parcelle existe déjà")
    parcelles.append(p)
    return p

@app.get("/parcelles")
def lister():
    return parcelles

@app.get("/parcelles/{parcelle_id}")
def lire(parcelle_id: str):
    for p in parcelles:
        if p.id == parcelle_id:
            return p
    raise HTTPException(status_code=404, detail="Parcelle introuvable")