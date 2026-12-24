"""Retreino: treina com a janela mais recente e registra a versão nova como @challenger.

O @champion NÃO muda aqui: promover é decisão de uma pessoa (src/promover.py).

    python src/retreinar.py --mes 2012-02     # treina com os dados até o fim de fevereiro de 2012
"""
import argparse

import mlflow
import pandas as pd
from mlflow import MlflowClient
from mlflow.exceptions import MlflowException
from mlflow.models import infer_signature

from bike import tracking_uri
from monitoramento import HIPERPARAMETROS, MODELO_MENSAL, X, carregar, medir, parametros, treinar

p = parametros()
parser = argparse.ArgumentParser()
parser.add_argument("--mes", default=p["mes"], help="último mês que entra no treino")
mes = parser.parse_args().mes

mlflow.set_tracking_uri(tracking_uri())
mlflow.set_experiment("bike-demand-mensal")
client = MlflowClient()

t = treinar(carregar(), mes, p["janela_dias"])
tags = {"treinado_ate": mes, "janela_dias": str(p["janela_dias"]), "rmse_ref": f"{t.rmse_ref:.4f}"}

# O @champion atual nos mesmos 28 dias da validação: a comparação que ajuda a decidir a promoção.
try:
    atual = client.get_model_version_by_alias(MODELO_MENSAL, "champion")
    if pd.Period(atual.tags["treinado_ate"], "M") < pd.Period(mes, "M"):
        modelo_atual = mlflow.pyfunc.load_model(f"models:/{MODELO_MENSAL}/{atual.version}")
        rmse_champion = medir(modelo_atual, t.validacao, t.rmse_ref)["rmse"]
        tags |= {"comparado_com": atual.version, "rmse_champion": f"{rmse_champion:.4f}"}
    else:
        print(f"O @champion v{atual.version} já viu {mes} no treino: sem comparação justa.")
except MlflowException as err:
    if err.error_code not in ("RESOURCE_DOES_NOT_EXIST", "INVALID_PARAMETER_VALUE"):
        raise
    print("Ainda não há @champion: esta é a primeira versão.")

with mlflow.start_run(run_name=f"retreino-{mes}"):
    mlflow.log_params({**HIPERPARAMETROS, "janela_dias": p["janela_dias"]})
    mlflow.log_metric("rmse_ref", t.rmse_ref)
    mlflow.set_tags(tags)
    info = mlflow.sklearn.log_model(
        t.modelo, name="model", signature=infer_signature(X(t.validacao), t.modelo.predict(X(t.validacao))),
        registered_model_name=MODELO_MENSAL, serialization_format="cloudpickle")

versao = info.registered_model_version
for chave, valor in tags.items():
    client.set_model_version_tag(MODELO_MENSAL, versao, chave, valor)
client.set_registered_model_alias(MODELO_MENSAL, "challenger", versao)
print(f"{MODELO_MENSAL} v{versao} registrada como @challenger | treinada até {mes} | RMSE de referência {t.rmse_ref:.1f}")
