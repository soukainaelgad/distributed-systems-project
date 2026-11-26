import sys
import uuid
from pathlib import Path

from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "parcelles"))

from main import app  # noqa: E402

client = TestClient(app)

SEUILS = {
    "humidite_sol_min": 30,
    "humidite_sol_max": 80,
    "temperature_min": 5,
    "temperature_max": 35,
    "humidite_air_min": 20,
    "humidite_air_max": 90,
}


def nouvel_id():
    return "T" + uuid.uuid4().hex[:8]


def creer_parcelle(pid):
    return client.post("/parcelles", json={"id": pid, "nom": "Test", "seuils": SEUILS})


def test_creer_et_lire_parcelle():
    pid = nouvel_id()
    assert creer_parcelle(pid).status_code == 200
    r = client.get(f"/parcelles/{pid}")
    assert r.status_code == 200
    assert r.json()["seuils"]["temperature_max"] == 35


def test_doublon_refuse():
    pid = nouvel_id()
    creer_parcelle(pid)
    assert creer_parcelle(pid).status_code == 400


def test_parcelle_introuvable():
    assert client.get("/parcelles/INEXISTANTE").status_code == 404


def test_lister_parcelles():
    pid = nouvel_id()
    creer_parcelle(pid)
    ids = [p["id"] for p in client.get("/parcelles").json()]
    assert pid in ids


def test_creer_et_lister_capteur():
    pid = nouvel_id()
    creer_parcelle(pid)
    cid = nouvel_id()
    r = client.post(f"/parcelles/{pid}/capteurs", json={"id": cid, "type": "humidite_sol"})
    assert r.status_code == 200
    capteurs = client.get(f"/parcelles/{pid}/capteurs").json()
    assert [c["id"] for c in capteurs] == [cid]


def test_capteur_doublon_refuse():
    pid = nouvel_id()
    creer_parcelle(pid)
    cid = nouvel_id()
    corps = {"id": cid, "type": "temperature"}
    client.post(f"/parcelles/{pid}/capteurs", json=corps)
    assert client.post(f"/parcelles/{pid}/capteurs", json=corps).status_code == 400


def test_capteur_sur_parcelle_inexistante():
    r = client.post("/parcelles/INEXISTANTE/capteurs", json={"id": nouvel_id(), "type": "temperature"})
    assert r.status_code == 404


def test_type_capteur_invalide():
    pid = nouvel_id()
    creer_parcelle(pid)
    r = client.post(f"/parcelles/{pid}/capteurs", json={"id": nouvel_id(), "type": "vent"})
    assert r.status_code == 422