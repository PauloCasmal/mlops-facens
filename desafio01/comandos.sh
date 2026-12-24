#!/usr/bin/env bash
# Desafio 1 (GABARITO): comandos. Rode da raiz do repositório,
# com o servidor MLflow no ar e T0–T4 concluídas.
set -e
cd "$(git rev-parse --show-toplevel)"
GAB="${GAB:-gabarito/desafio01}"   # cópia desta pasta fora do repositório do aluno

# 1) Dados v3: 2º semestre de 2012
python src/get_data.py --until 2012-12-31
dvc add data/raw/bike.csv
git add data/raw/bike.csv.dvc
git commit -m "Dados v3: 2012 completo"
git tag dados-v3
dvc push

# 2) compare_models.py completo (os 3 TODO resolvidos)
cp "$GAB/compare_models.py" desafio01/compare_models.py

# 3) Estágio compare no fim do dvc.yaml
cat "$GAB/estagio_compare.yaml" | grep -v '^#' >> dvc.yaml
dvc dag

# 4) Retreino + comparação (cria uma nova versão no Registry)
dvc repro
cat reports/comparacao.json
# Atenção: `dvc metrics diff` compara métricas em testes DIFERENTES
# (jun/2012 x dez/2012). Não serve para decidir promoção. Por isso o compare.
dvc metrics diff
dvc push

# 5) Decisão de governança
python desafio01/compare_models.py --promover

# 6) Tabela das versões de dados para o relatório
for tag in dados-v1 dados-v2 dados-v3; do
  echo "$tag $(git show $tag:data/raw/bike.csv.dvc | awk '/md5/{print $3}')"
done

# 7) Entrega
git add dvc.yaml dvc.lock metrics.json reports/ desafio01/
git commit -m "Desafio 1: dados v3, estágio compare e decisão"
git push
git push --tags
