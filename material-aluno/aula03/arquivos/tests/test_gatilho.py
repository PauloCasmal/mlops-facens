"""Testes da regra de retreino e das funções do monitoramento. Não dependem do MLflow nem da rede."""
import numpy as np
import pandas as pd
import pytest

from gatilho import decidir
from monitoramento import CLIMA, ENTRADAS, ks_entradas, medir, mesmo_mes_ano_anterior


@pytest.mark.parametrize("razao, ks, meses, esperado", [
    (1.18, 0.38, 1, False),  # janeiro/2012: há drift, mas o modelo acabou de ser treinado
    (1.37, 0.24, 2, True),   # fevereiro/2012: o erro passou do limite
    (1.10, 0.25, 2, True),   # erro bom, drift e modelo com 2 meses
    (1.30, 0.20, 6, False),  # exatamente no limite não dispara
])
def test_decidir(razao, ks, meses, esperado):
    assert decidir(razao, ks, meses)[0] is esperado


def test_referencia_e_o_mesmo_mes_do_ano_anterior():
    assert mesmo_mes_ano_anterior("2012-01") == "2011-01"


def test_ks_vai_de_zero_a_um():
    a = pd.DataFrame({c: np.linspace(0, 0.4, 50) for c in CLIMA})
    assert max(ks_entradas(a, a).values()) == 0
    assert min(ks_entradas(a, a + 0.5).values()) == 1


def test_vies_positivo_quando_o_modelo_preve_de_menos():
    class Falso:
        def predict(self, X):
            return np.full(len(X), 100.0)

    dados = pd.DataFrame({c: [0.0, 0.0] for c in ENTRADAS}).assign(cnt=[120, 140])
    m = medir(Falso(), dados, rmse_ref=20)
    assert m["vies"] == 30
    assert m["razao"] == pytest.approx(np.sqrt((20**2 + 40**2) / 2) / 20)
