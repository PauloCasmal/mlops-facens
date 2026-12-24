#!/usr/bin/env bash
# Põe os arquivos da Aula 3 no lugar. Pode rodar mais de uma vez.
#
#   bash aula03/preparar.sh
set -e
cd "$(git rev-parse --show-toplevel)"
if [ -d aula03/arquivos ]; then
  cp -r aula03/arquivos/src/. src/
  mkdir -p tests .github/workflows
  cp aula03/arquivos/tests/test_gatilho.py tests/
  cp aula03/arquivos/github/monitoramento.yml .github/workflows/
  grep -q "^monitoramento:" params.yaml || cat aula03/arquivos/params_monitoramento.yaml >> params.yaml
fi
python -c "import sys; sys.path.insert(0, 'src'); import monitoramento as m; print('Pronto. Parâmetros:', m.parametros())"
