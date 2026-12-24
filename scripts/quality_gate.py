"""Portão de qualidade: o @champion precisa ter RMSE abaixo do limite no teste atual.

    python scripts/quality_gate.py --max-rmse 80
"""
import argparse
import sys

import mlflow
import pandas as pd

sys.path.insert(0, "src")
from bike import MODEL_NAME, regression_metrics, xy  # noqa: E402

parser = argparse.ArgumentParser()
parser.add_argument("--max-rmse", type=float, required=True)
args = parser.parse_args()

X, y = xy(pd.read_csv("data/split/test.csv"))
model = mlflow.pyfunc.load_model(f"models:/{MODEL_NAME}@champion")
rmse = regression_metrics(y, model.predict(X))["rmse"]

print(f"RMSE do @champion: {rmse:.1f} (limite: {args.max_rmse})")
sys.exit(0 if rmse <= args.max_rmse else 1)
