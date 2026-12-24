# Desafio 3: relatório (exemplo de resposta)

> Números de uma execução real do `desafio03/comandos.sh`. As versões no Registry variam conforme o que foi feito na T4.

**Aluno(a):** gabarito

## 1. A configuração

| Parâmetro | Valor | Por quê |
|---|---|---|
| `limite_razao` | 1,3 | combina com o histórico de 2011: média + 2 desvios = 1,27 (T1) |
| `limite_ks` | 0,2 | meses parecidos com o do ano anterior ficam perto de 0,1; os diferentes, acima de 0,2 (T2) |
| `min_meses` | 2 | evita retreinar por drift um modelo que acabou de ser treinado |
| `janela_dias` | 365 | cobre as quatro estações |

Na simulação da T4, esse gatilho combinado teve RMSE médio 94,5 com 6 retreinos, contra 122,4 sem retreino e 89,6 com 12.
A janela de 120 dias daria um erro menor (80,2 com 5 retreinos), mas deixa o modelo sem ver o ano completo e piora a
referência, da qual o gatilho por performance depende. É uma escolha defensável também: vale a justificativa.

## 2. A linha do tempo

| Mês | Versão no ar | RMSE | Razão | KS máx. | Retreinou? | Promoveu? |
|---|---|---|---|---|---|---|
| 2012-01 | 3 | 66,6 | 1,18 | 0,38 | não | — |
| 2012-02 | 3 | 77,7 | 1,37 | 0,24 | sim | sim |
| 2012-03 | 4 | 103,9 | 1,76 | 0,46 | sim | sim |
| 2012-04 | 5 | 98,7 | 0,99 | 0,30 | não | — |
| 2012-05 | 5 | 99,6 | 1,00 | 0,23 | sim | sim |
| 2012-06 | 6 | 95,5 | 1,10 | 0,15 | não | — |
| 2012-07 | 6 | 122,2 | 1,41 | 0,07 | sim | sim |
| 2012-08 | 7 | 80,3 | 0,85 | 0,12 | não | — |
| 2012-09 | 7 | 99,5 | 1,05 | 0,32 | sim | sim |
| 2012-10 | 8 | 109,9 | 1,37 | 0,12 | sim | sim |
| 2012-11 | 9 | 94,0 | 0,97 | 0,34 | não | — |
| 2012-12 | 9 | 86,7 | 0,90 | 0,13 | não | — |

**RMSE médio do ano:** 94,5 · **Retreinos:** 6 · **Promoções:** 6

## 3. As decisões

RMSE do modelo novo contra o do `@champion`, nos mesmos 28 dias que nenhum dos dois viu no treino:

| Mês | Sinal | Novo vs atual | Decisão |
|---|---|---|---|
| 2012-02 | performance | 59,2 vs 77,9 | promovido |
| 2012-03 | performance | 100,0 vs 107,7 | promovido |
| 2012-05 | drift | 86,9 vs 99,9 | promovido |
| 2012-07 | performance | 94,5 vs 124,4 | promovido |
| 2012-09 | drift | 80,1 vs 101,4 | promovido |
| 2012-10 | performance | 96,8 vs 106,9 | promovido |

O modelo novo venceu nas seis vezes. Se perdesse, o `@champion` continuaria no ar e o motivo entraria aqui.

## 4. Data drift ou concept drift?

**Resposta:** *concept drift*. Quatro dos seis retreinos vieram da performance e dois do drift das entradas (maio e
setembro). Julho é o caso mais claro: o clima foi quase igual ao de 2011 (KS 0,07) e a razão passou de 1,3. O que mudou
foi a demanda para o mesmo clima.

## 5. O que faltaria em produção

**Resposta:** a razão de um mês só existiria dois meses depois, então o gatilho por performance reagiria tarde. O drift
das entradas, que não precisa do valor real, passaria a ser o primeiro aviso, e valeria combinar com um retreino por
tempo, já que o drift das entradas não enxerga o *concept drift*. O retreino também usaria só os dados já rotulados.
