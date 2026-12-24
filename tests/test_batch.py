"""Desafio 2 (GABARITO): testes do endpoint /predict/batch."""
import json

from test_api import client  # noqa: F401  (reaproveita o cliente com o modelo falso)

DIA = json.load(open("desafio02/dia.json"))  # as 24 horas de 15/08/2012


def test_batch_dia_inteiro(client):
    r = client.post("/predict/batch", json=DIA)
    assert r.status_code == 200
    corpo = r.json()
    assert len(corpo["cnt"]) == 24
    assert corpo["total"] == sum(corpo["cnt"])


def test_batch_vazio(client):
    r = client.post("/predict/batch", json={"horas": []})
    assert r.status_code == 422


def test_batch_hora_invalida(client):
    horas = [*DIA["horas"][:3], {**DIA["horas"][3], "hr": 25}]
    r = client.post("/predict/batch", json={"horas": horas})
    assert r.status_code == 422
