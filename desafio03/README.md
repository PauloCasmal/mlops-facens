# Desafio 3: um ano de operação

**Contexto.** Você é responsável pelo modelo de demanda durante 2012. Os dados chegam mês a mês. Sua missão: operar o
monitoramento o ano inteiro, **retreinar só quando o gatilho disparar** e justificar cada promoção.

**Pré-requisitos:** T1–T4 concluídas e a `aula_03` já na `main`.

**Antes de começar:** arraste a pasta `desafio03/` para a raiz do repositório. No terminal: `set -a; source .env; set +a`.

| O que você recebe | O que você constrói |
|---|---|
| Os scripts da aula (`monitor`, `drift`, `gatilho`, `retreinar`, `promover`) | A operação de um mês, em `desafio03/operar.py` (3 `TODO`) |
| Os limites da aula no `params.yaml` | A **sua** configuração (limites e janela), com o motivo |
| `desafio03/RELATORIO.md`, com as seções | A linha do tempo e a justificativa de cada decisão |

## Passo 1: a sua configuração

Escolha `limite_razao`, `limite_ks`, `min_meses` e `janela_dias` no `params.yaml`. Use a simulação da T4 para defender a
escolha. Pode manter os valores da aula, desde que explique por quê.

## Passo 2: complete o `operar.py`

Ele roda um mês: performance, drift, gatilho e, se for o caso, o retreino. Também anota uma linha em
`reports/linha_do_tempo.csv`.

## Passo 3: opere 2012

Volte ao ponto de partida (o modelo treinado com 2011) e siga mês a mês, de `2012-01` a `2012-12`:

```bash
rm -f reports/linha_do_tempo.csv
python src/retreinar.py --mes 2011-12 && python src/promover.py --promover

python desafio03/operar.py --mes 2012-01     # e assim por diante
```

Quando houver retreino, leia a comparação e decida: `python src/promover.py --promover`, ou siga com o modelo atual.
A decisão é sua, e vai para o relatório.

## Passo 4: relatório e entrega

```bash
git add params.yaml desafio03 reports/linha_do_tempo.csv
git commit -m "Desafio 3: um ano de operação"
git push
```

Envie o link do repositório no Canvas.

## Critérios de avaliação (10 pontos)

| Critério | O que vou conferir no repositório | Pontos |
|---|---|---|
| Operação | `operar.py` completo; retreino só quando o gatilho dispara | 3 |
| Linha do tempo | `reports/linha_do_tempo.csv` com os 12 meses | 2 |
| Configuração | limites e janela justificados com a simulação | 2 |
| Relatório | cada promoção (ou recusa) justificada e as duas respostas | 3 |
