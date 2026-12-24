"""Funções compartilhadas do monitoramento (Aula 3).

Usado pelos notebooks da aula e pelos scripts monitor.py, drift.py, gatilho.py, retreinar.py e promover.py.
"""
from dataclasses import dataclass

import numpy as np
import pandas as pd
import yaml
from scipy import stats
from sklearn.ensemble import HistGradientBoostingRegressor

from bike import FEATURES, TARGET, load_raw, regression_metrics, time_split

# Saem o ano, o mês e a estação. Sem eles o modelo não sabe "em que mês está", e um retreino com meses
# recentes consegue acompanhar o novo nível de demanda.
ENTRADAS = [f for f in FEATURES if f not in ("season", "yr", "mnth")]
CLIMA = ["temp", "atemp", "hum", "windspeed"]  # as entradas contínuas, onde o teste de drift faz sentido
MODELO_MENSAL = "bike-demand-mensal"           # nome no Model Registry (não mexe no bike-demand da API)
HIPERPARAMETROS = {"learning_rate": 0.1, "max_iter": 200, "max_leaf_nodes": 15, "random_state": 42}


def parametros() -> dict:
    """A seção `monitoramento` do params.yaml: mês monitorado, limites e janela de treino."""
    return yaml.safe_load(open("params.yaml"))["monitoramento"]


def carregar() -> pd.DataFrame:
    return load_raw()


def dados_do_mes(df: pd.DataFrame, mes) -> pd.DataFrame:
    """As horas de um mês. Exemplo: dados_do_mes(df, "2012-01")."""
    recorte = df[df["dteday"].dt.to_period("M") == pd.Period(mes, "M")]
    if recorte.empty:
        raise ValueError(f"Não há dados de {mes}")
    return recorte


def mesmo_mes_ano_anterior(mes) -> str:
    """A referência do drift: comparar com o mês anterior acusaria a troca de estação todo mês."""
    return str(pd.Period(mes, "M") - 12)


def X(df: pd.DataFrame) -> pd.DataFrame:
    return df[ENTRADAS].astype("float64")


@dataclass
class Treino:
    modelo: HistGradientBoostingRegressor  # treinado com a janela inteira: é o que vai para produção
    rmse_ref: float                        # RMSE na validação (últimos 28 dias da janela, fora do treino)
    residuos_ref: pd.Series                # resíduos na validação
    validacao: pd.DataFrame                # os 28 dias usados na referência
    ate: str                               # último mês que o modelo viu


def treinar(df: pd.DataFrame, ate_mes, janela_dias: int = 365) -> Treino:
    """Treina com os últimos `janela_dias` dias até o fim de `ate_mes`.

    1. separa os últimos 28 dias e mede o erro neles: é a referência;
    2. treina de novo com a janela inteira: é o modelo que vai para produção.
    """
    fim = pd.Period(ate_mes, "M").end_time.normalize()
    janela = df[(df["dteday"] <= fim) & (df["dteday"] > fim - pd.Timedelta(days=janela_dias))]
    treino, validacao = time_split(janela, test_days=28)

    aprovado = HistGradientBoostingRegressor(**HIPERPARAMETROS).fit(X(treino), treino[TARGET])
    residuos = validacao[TARGET] - aprovado.predict(X(validacao))
    final = HistGradientBoostingRegressor(**HIPERPARAMETROS).fit(X(janela), janela[TARGET])
    return Treino(final, float(np.sqrt((residuos**2).mean())), residuos, validacao, str(ate_mes))


def medir(modelo, dados: pd.DataFrame, rmse_ref: float) -> dict:
    """RMSE, MAE, viés e a razão entre o erro do período e o erro de referência."""
    previsto = modelo.predict(X(dados))
    metricas = regression_metrics(dados[TARGET], previsto)
    return {
        "rmse": metricas["rmse"],
        "mae": metricas["mae"],
        "vies": float((dados[TARGET] - previsto).mean()),  # positivo: o modelo prevê menos do que acontece
        "razao": metricas["rmse"] / rmse_ref,
    }


def ks_entradas(referencia: pd.DataFrame, atual: pd.DataFrame) -> dict:
    """A estatística do KS (maior distância entre as ECDFs) de cada variável de clima."""
    return {c: float(stats.ks_2samp(referencia[c], atual[c]).statistic) for c in CLIMA}
