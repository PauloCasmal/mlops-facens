"""Performance: o @champion continua bom neste mês? Grava reports/monitor.json.

    python src/monitor.py                 # o mês do params.yaml
    python src/monitor.py --mes 2012-02
"""
import argparse
import json
from pathlib import Path

import mlflow
import pandas as pd
from mlflow import MlflowClient

from bike import tracking_uri
from monitoramento import MODELO_MENSAL, carregar, dados_do_mes, medir, parametros

p = parametros()
parser = argparse.ArgumentParser()
parser.add_argument("--mes", default=p["mes"])
mes = parser.parse_args().mes

mlflow.set_tracking_uri(tracking_uri())
champion = MlflowClient().get_model_version_by_alias(MODELO_MENSAL, "champion")
modelo = mlflow.pyfunc.load_model(f"models:/{MODELO_MENSAL}/{champion.version}")
treinado_ate, rmse_ref = champion.tags["treinado_ate"], float(champion.tags["rmse_ref"])
if pd.Period(mes, "M") <= pd.Period(treinado_ate, "M"):
    raise SystemExit(f"O @champion já viu {mes} no treino (treinado até {treinado_ate}): o erro não valeria nada.")

m = medir(modelo, dados_do_mes(carregar(), mes), rmse_ref)
resultado = {
    "mes": mes,
    "versao": int(champion.version),
    "treinado_ate": treinado_ate,
    "meses_desde_treino": (pd.Period(mes, "M") - pd.Period(treinado_ate, "M")).n,
    "rmse_ref": round(rmse_ref, 1),
    **{k: round(v, 2) for k, v in m.items()},
    "alerta": m["razao"] > p["limite_razao"],
}
Path("reports").mkdir(exist_ok=True)
json.dump(resultado, open("reports/monitor.json", "w"), indent=2)

print(f"{mes} | @champion v{champion.version} (treinado até {treinado_ate})")
print(f"RMSE {m['rmse']:.1f} | viés {m['vies']:+.1f} | razão {m['razao']:.2f} (limite {p['limite_razao']})")
print("🔔 ALERTA: o erro passou do limite" if resultado["alerta"] else "✅ dentro do limite")
