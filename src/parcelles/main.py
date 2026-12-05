from typing import Literal
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, String, Float, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker

DB_PASSWORD = os.getenv("PARCELLES_DB_PASSWORD", "motdepasse123")
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    f"postgresql+pg8000://postgres:{DB_PASSWORD}@localhost:5432/parcelles",
)
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


class ParcelleDB(Base):
    __tablename__ = "parcelles"
    id = Column(String, primary_key=True)
    nom = Column(String, nullable=False)
    humidite_sol_min = Column(Float, nullable=False)
    humidite_sol_max = Column(Float, nullable=False)
    temperature_min = Column(Float, nullable=False)
    temperature_max = Column(Float, nullable=False)
    humidite_air_min = Column(Float, nullable=False)
    humidite_air_max = Column(Float, nullable=False)


class CapteurDB(Base):
    __tablename__ = "capteurs"
    id = Column(String, primary_key=True)
    type = Column(String, nullable=False)
    parcelle_id = Column(String, ForeignKey("parcelles.id"), nullable=False)


Base.metadata.create_all(engine)

app = FastAPI()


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


def vers_parcelle(row: ParcelleDB) -> Parcelle:
    return Parcelle(
        id=row.id,
        nom=row.nom,
        seuils=Seuils(
            humidite_sol_min=row.humidite_sol_min,
            humidite_sol_max=row.humidite_sol_max,
            temperature_min=row.temperature_min,
            temperature_max=row.temperature_max,
            humidite_air_min=row.humidite_air_min,
            humidite_air_max=row.humidite_air_max,
        ),
    )


@app.post("/parcelles")
def creer(p: Parcelle):
    with SessionLocal() as db:
        if db.get(ParcelleDB, p.id):
            raise HTTPException(status_code=400, detail="Cette parcelle existe déjà")
        row = ParcelleDB(id=p.id, nom=p.nom, **p.seuils.model_dump())
        db.add(row)
        db.commit()
        return p


@app.get("/parcelles")
def lister():
    with SessionLocal() as db:
        return [vers_parcelle(r) for r in db.query(ParcelleDB).all()]


@app.get("/parcelles/{parcelle_id}")
def lire(parcelle_id: str):
    with SessionLocal() as db:
        row = db.get(ParcelleDB, parcelle_id)
        if not row:
            raise HTTPException(status_code=404, detail="Parcelle introuvable")
        return vers_parcelle(row)


@app.post("/parcelles/{parcelle_id}/capteurs")
def creer_capteur(parcelle_id: str, c: Capteur):
    with SessionLocal() as db:
        if not db.get(ParcelleDB, parcelle_id):
            raise HTTPException(status_code=404, detail="Parcelle introuvable")
        if db.get(CapteurDB, c.id):
            raise HTTPException(status_code=400, detail="Ce capteur existe déjà")
        db.add(CapteurDB(id=c.id, type=c.type, parcelle_id=parcelle_id))
        db.commit()
        return CapteurOut(id=c.id, type=c.type, parcelle_id=parcelle_id)


@app.get("/parcelles/{parcelle_id}/capteurs")
def lister_capteurs(parcelle_id: str):
    with SessionLocal() as db:
        if not db.get(ParcelleDB, parcelle_id):
            raise HTTPException(status_code=404, detail="Parcelle introuvable")
        rows = db.query(CapteurDB).filter(CapteurDB.parcelle_id == parcelle_id).all()
        return [CapteurOut(id=r.id, type=r.type, parcelle_id=r.parcelle_id) for r in rows]