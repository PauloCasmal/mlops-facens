"""Data drift: as entradas deste mês parecem as do mesmo mês do ano anterior? Grava reports/drift.json.

Não usa o modelo nem o valor real: pode rodar antes de os aluguéis do mês serem conhecidos.

    python src/drift.py --mes 2012-02
"""
import argparse
import json
from pathlib import Path

from monitoramento import carregar, dados_do_mes, ks_entradas, mesmo_mes_ano_anterior, parametros

p = parametros()
parser = argparse.ArgumentParser()
parser.add_argument("--mes", default=p["mes"])
mes = parser.parse_args().mes

df = carregar()
referencia = mesmo_mes_ano_anterior(mes)
ks = ks_entradas(dados_do_mes(df, referencia), dados_do_mes(df, mes))
pior = max(ks, key=ks.get)
resultado = {
    "mes": mes,
    "referencia": referencia,
    "ks": {c: round(v, 3) for c, v in ks.items()},
    "ks_max": round(ks[pior], 3),
    "drift": ks[pior] > p["limite_ks"],
}
Path("reports").mkdir(exist_ok=True)
json.dump(resultado, open("reports/drift.json", "w"), indent=2)

print(f"{mes} × {referencia} | " + " | ".join(f"{c} {v:.2f}" for c, v in ks.items()))
print(f"Maior KS: {pior} = {ks[pior]:.2f} (limite {p['limite_ks']}) -> {'DRIFT' if resultado['drift'] else 'sem drift'}")
