"""Desafio 3 (GABARITO): opera um mês. Rode da raiz do repositório.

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


rodar("monitor", "--mes", mes)
rodar("drift", "--mes", mes)
rodar("gatilho")

sinais = json.load(open("reports/monitor.json"))
ks_max = json.load(open("reports/drift.json"))["ks_max"]
decisao = json.load(open("reports/gatilho.json"))

if decisao["retreinar"]:
    rodar("retreinar", "--mes", mes)
    rodar("promover")   # só mostra a comparação: quem decide é você

linha = {"mes": mes, "versao": sinais["versao"], "rmse": sinais["rmse"], "razao": sinais["razao"],
         "ks_max": ks_max, "retreinou": decisao["retreinar"], "motivo": decisao["motivo"]}

arquivo = Path("reports/linha_do_tempo.csv")
novo = not arquivo.exists()
with open(arquivo, "a", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["mes", "versao", "rmse", "razao", "ks_max", "retreinou", "motivo"])
    if novo:
        w.writeheader()
    w.writerow(linha)
