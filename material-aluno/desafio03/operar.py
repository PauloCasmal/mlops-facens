"""Desafio 3: opera um mês. Rode da raiz do repositório.

    python desafio03/operar.py --mes 2012-01
"""
import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--mes", required=True)
mes = parser.parse_args().mes


def rodar(script, *args):
    """Roda um script de src/ e para tudo se ele falhar."""
    subprocess.run([sys.executable, f"src/{script}.py", *args], check=True)


# TODO 1: rode os três scripts dos sinais, na ordem: monitor e drift (com --mes) e gatilho (sem argumento)
...

sinais = json.load(open("reports/monitor.json"))
ks_max = json.load(open("reports/drift.json"))["ks_max"]
decisao = json.load(open("reports/gatilho.json"))

# TODO 2: se decisao["retreinar"] for True, rode o retreinar (com --mes) e depois o promover, que só mostra a comparação
...

# TODO 3: a linha deste mês: mes, versao, rmse e razao (de sinais), ks_max, retreinou e motivo (de decisao)
linha = ...

arquivo = Path("reports/linha_do_tempo.csv")
novo = not arquivo.exists()
with open(arquivo, "a", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["mes", "versao", "rmse", "razao", "ks_max", "retreinou", "motivo"])
    if novo:
        w.writeheader()
    w.writerow(linha)
