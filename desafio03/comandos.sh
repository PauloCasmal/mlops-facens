#!/usr/bin/env bash
# Desafio 3 (GABARITO): um ano de operação. Rode da raiz do repositório, com o MLflow no ar e o .env carregado.
# Promove quando o modelo novo vence nos 28 dias de validação.
set -e
cd "$(git rev-parse --show-toplevel)"
rm -f reports/linha_do_tempo.csv
python src/retreinar.py --mes 2011-12
python src/promover.py --promover

for m in 01 02 03 04 05 06 07 08 09 10 11 12; do
  python desafio03/operar.py --mes "2012-$m" | tee /tmp/operar.txt
  if grep -q "retreinar=true" /tmp/operar.txt; then
    # "... RMSE 59.2 vs 77.9 do champion ..." -> promove se o primeiro for menor
    if python - <<'PY'
import re
novo, atual = map(float, re.search(r"RMSE ([\d.]+) vs ([\d.]+) do champion", open("/tmp/operar.txt").read()).groups())
raise SystemExit(0 if novo < atual else 1)
PY
    then python src/promover.py --promover; else echo "❌ Mantido o @champion atual"; fi
  fi
done
cat reports/linha_do_tempo.csv
