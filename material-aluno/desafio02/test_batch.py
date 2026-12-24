"""Desafio 2: testes do endpoint /predict/batch.

Copie este arquivo para a pasta tests/ e complete os TODO.
O modelo falso dos testes responde 123,4 para qualquer hora.
"""
import json

from test_api import client  # noqa: F401  (reaproveita o cliente com o modelo falso)

DIA = json.load(open("desafio02/dia.json"))  # {"horas": [...]} com as 24 horas de 15/08/2012


def test_batch_dia_inteiro(client):
    # TODO: mande o DIA para /predict/batch e confira:
    #       status 200, 24 previsões em "cnt" e "total" igual à soma das previsões
    ...


def test_batch_vazio(client):
    # TODO: uma lista de horas vazia deve ser recusada (422)
    ...


def test_batch_hora_invalida(client):
    # TODO: um lote em que uma das horas tem "hr": 25 deve ser recusado (422)
    ...
