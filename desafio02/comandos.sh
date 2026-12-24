#!/usr/bin/env bash
# Desafio 2 (GABARITO): comandos. Rode da raiz do repositório, com T0–T3 concluídas.
set -e
cd "$(git rev-parse --show-toplevel)"
GAB="${GAB:-gabarito/desafio02}"   # pasta com o main.py e o test_batch.py resolvidos

# 1) Endpoint /predict/batch (api/main.py completo, com os schemas Lote e PrevisaoLote)
cp "$GAB/main.py" api/main.py            # neste repositório: api/main.py

# 2) Testes
cp "$GAB/test_batch.py" tests/test_batch.py   # neste repositório: tests/test_batch.py
pytest -q                     # 8 passed

# 3) Publicar pelo pipeline
git add api tests desafio02
git commit -m "Desafio 2: endpoint /predict/batch"
git push
# Acompanhar: aba Actions (jobs testes e imagem)

# 4) Usar a imagem publicada (depois que o pipeline terminar)
docker rm -f bike-api 2>/dev/null || true
IMAGE=ghcr.io/$(echo "$GITHUB_REPOSITORY" | tr "A-Z" "a-z")
docker pull "$IMAGE:latest"
docker run -d --name bike-api -p 8000:8000 --env-file .env "$IMAGE:latest"
sleep 15
curl -s -X POST localhost:8000/predict/batch -H "Content-Type: application/json" -d @desafio02/dia.json
