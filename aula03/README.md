# Aula 3: monitoramento e retreino

Os notebooks das tarefas são liberados ao longo da aula. Arraste a pasta `aula03/` para a raiz do seu repositório e faça
as tarefas **na ordem**.

| Tarefa | Tema |
|---|---|
| **T1** | Performance: resíduos, RMSE, viés, razão contra a referência e a regra de alerta |
| **T2** | Distribuições: histograma, KDE e ECDF; *data drift* contra o mesmo mês do ano anterior |
| **T3** | Testes: p-valor, KS, Anderson-Darling e *concept drift* nos resíduos |
| **T4** | Gatilhos de retreino: simulação de 2012, `gatilho.py` e o workflow no GitHub Actions |

O fio da aula: **medir o erro → olhar as entradas → testar com números → separar data drift de concept drift → decidir
quando retreinar.**

## Como cada tarefa funciona

1. **Parte 1 · Juntos:** alguém compartilha a tela e rodamos uma vez, conversando sobre cada passo.
2. **Parte 2 · Sozinhos:** você aplica o mesmo fluxo a um caso novo. As células com `# TODO` são suas.

Nas células `%%bash`, os comandos que mudam o Git ou o Registry vêm comentados (com `#`). Quando chegar a hora, tire o `#`
(selecione as linhas e use **Ctrl + /**) e rode a célula.

## O que é novo no projeto

| Arquivo | Papel |
|---|---|
| `src/monitoramento.py` | funções compartilhadas: treinar com janela, medir, KS das entradas |
| `src/monitor.py` | performance do mês → `reports/monitor.json` |
| `src/drift.py` | drift das entradas no mês → `reports/drift.json` |
| `src/gatilho.py` | lê os dois e responde `retreinar=true` ou `false` |
| `src/retreinar.py` | treina com a janela recente e registra o `@challenger` |
| `src/promover.py` | mostra a comparação; só com `--promover` move o `@champion` |
| `params.yaml`, seção `monitoramento` | o mês, os limites e a janela |
| `.github/workflows/monitoramento.yml` | liga tudo no GitHub Actions |

O modelo mensal tem nome próprio no Registry, `bike-demand-mensal`: nada aqui muda o `bike-demand` que a API serve.

## Problemas comuns

| Sintoma | Solução |
|---|---|
| `ModuleNotFoundError: monitoramento` | Faltou o `bash aula03/preparar.sh` (T1, passo 0). |
| `Registered Model with name=bike-demand-mensal not found` | Ainda não há `@champion`: T4, Parte 2, passo 3. |
| Os scripts tentam usar `127.0.0.1:5000` no terminal | O terminal não carregou o `.env`: `set -a; source .env; set +a` |
| `O @champion já viu ... no treino` | O mês pedido é anterior ao último retreino. Monitore um mês mais novo. |
| O workflow **Monitoramento** para em "Secrets cadastrados?" | Cadastre os 3 secrets da Aula 2 (T3, passo 1). |
| O workflow não aparece depois do push | Ele só roda quando o `params.yaml` muda. |
