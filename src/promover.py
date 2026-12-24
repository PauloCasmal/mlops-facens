"""Promoção: compara o @challenger com o @champion e, se uma pessoa mandar, move o @champion.

    python src/promover.py               # só mostra a comparação
    python src/promover.py --promover    # aplica a decisão no Registry
"""
import argparse

import mlflow
from mlflow import MlflowClient
from mlflow.exceptions import MlflowException

from bike import tracking_uri
from monitoramento import MODELO_MENSAL

parser = argparse.ArgumentParser()
parser.add_argument("--promover", action="store_true", help="move o @champion para o @challenger")
args = parser.parse_args()

mlflow.set_tracking_uri(tracking_uri())
client = MlflowClient()
try:
    novo = client.get_model_version_by_alias(MODELO_MENSAL, "challenger")
except MlflowException:
    raise SystemExit("Não há @challenger: rode antes o src/retreinar.py")

if "rmse_champion" in novo.tags:
    motivo = (f"RMSE {float(novo.tags['rmse_ref']):.1f} vs {float(novo.tags['rmse_champion']):.1f} "
              f"do champion v{novo.tags['comparado_com']} nos 28 dias de validação")
else:
    motivo = "sem comparação (primeira versão, ou o @champion já viu este período)"
print(f"@challenger v{novo.version} (treinado até {novo.tags['treinado_ate']}): {motivo}")

if args.promover:
    if "comparado_com" in novo.tags:
        client.set_model_version_tag(MODELO_MENSAL, novo.version, "previous_champion", novo.tags["comparado_com"])
    client.set_model_version_tag(MODELO_MENSAL, novo.version, "motivo", motivo)
    client.set_registered_model_alias(MODELO_MENSAL, "champion", novo.version)
    client.delete_registered_model_alias(MODELO_MENSAL, "challenger")
    print(f"✅ @champion -> v{novo.version}")
