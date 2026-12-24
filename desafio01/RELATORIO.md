# Desafio 1: relatório (exemplo de resposta)

> Números obtidos rodando os gabaritos em um repositório limpo (T0–T4 completas, com a Parte 2 resolvida).
> Os **md5 dos dados batem** com os de qualquer aluno que usou o mesmo `requirements.txt`.
> Os números de versão no Registry e as métricas do champion variam conforme o que cada aluno fez na T2 e na T3.

**Aluno(a):** gabarito

## 1. Versões dos dados

| Tag | md5 (8 primeiros caracteres) | Período |
|---|---|---|
| `dados-v1` | `fc7d423a` | 01/01/2011 a 31/12/2011 |
| `dados-v2` | `11e40c60` | 01/01/2011 a 30/06/2012 |
| `dados-v3` | `7747b2ef` | 01/01/2011 a 31/12/2012 |

## 2. Comparação no mesmo teste

**Período do teste:** 04/12/2012 a 31/12/2012 (670 linhas)

| Alias | Versão | RMSE | MAE | R² |
|---|---|---|---|---|
| `@champion` | 6 | 90,8 | 62,9 | 0,68 |
| `@challenger` | 8 | **64,6** | **43,8** | **0,84** |

## 3. Decisão

**Promovido.**

O challenger reduziu o RMSE em cerca de 29% (64,6 × 90,8) e o MAE em 30% no mesmo período de teste, e o R² subiu
de 0,68 para 0,84. O champion (da T3) foi treinado só com dados de 2011 e nunca viu 2012, quando a demanda cresceu;
o challenger aprendeu com dados até o começo de dezembro de 2012.
Tags na versão 8: `decisao=promovido`, `motivo=RMSE 64.6 vs 90.8 ...` e `previous_champion=6`.

## 4. O que cada ferramenta fez nesse projeto?

**Pergunta 01:**
Com suas palavras, quais os dois usos do DVC nesse projeto?

**Resposta:** versionar os dados (o Git guarda só o `.dvc` com o md5, e cada tag `dados-v*` recupera uma versão) e montar o
pipeline: o `dvc repro` refaz só o que mudou, e o `dvc.lock` registra o que foi usado.

**Pergunta 02:**
Com suas palavras, para que serve o MLflow nesse projeto?

**Resposta:** registrar cada treino (parâmetros, métricas e modelo) e governar as versões no Registry: os aliases
`@champion` e `@challenger` e as tags com a decisão, o motivo e o champion anterior.

## 5. Print

*(print de Models → bike-demand mostrando `@champion` na versão 8)*
