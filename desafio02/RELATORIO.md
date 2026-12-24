# Desafio 2: relatório (EXEMPLO DO GABARITO)

## 1. Execução do pipeline

**Link:** `https://github.com/<usuário>/<repositório>/actions/runs/<id>` (cada aluno tem o seu)

| Job | Resultado | Duração |
|---|---|---|
| `testes` | ✅ | cerca de 1 min |
| `imagem` | ✅ | de 2 a 4 min |

## 2. Imagem publicada

**Imagem:** `ghcr.io/<usuário>/<repositório>:<7 caracteres do commit>`

A tag precisa ser a do commit do endpoint (ou de um commit posterior). Confira em Packages.

## 3. O endpoint na imagem publicada

Com o `@champion` da T0 (dados v3, parâmetros padrão), a resposta é:

```json
{"cnt":[55,27,20,12,11,33,180,509,727,353,207,233,296,277,257,290,456,866,847,602,426,336,253,171],"total":7444,"model_version":"1"}
```

| | Valor |
|---|---|
| Total previsto para 15/08/2012 | 7.444 (o real foi 7.347) |
| Hora com mais aluguéis previstos | 17h (866) |
| `model_version` | 1 |

Os números mudam se o aluno ficou com outros parâmetros no `params.yaml` (por exemplo, `max_leaf_nodes` 15 ou 31)
ou com outro `@champion`. O que importa: 24 previsões, o total igual à soma e a versão informada.

## 4. Trocar o modelo

A API carrega o `@champion` quando sobe. Para usar o modelo novo, basta **reiniciar o container**
(`docker restart bike-api`): nenhuma imagem nova, nenhum pipeline. Com o modelo copiado dentro da imagem,
trocar de modelo exigiria build, teste e publicação de uma imagem nova (um deploy completo), e voltar atrás
seria usar a tag anterior da imagem.

## 5. O que o verde garante

Não. O verde garante que a API funciona: o contrato está de pé (testes) e o container sobe, carrega o
`@champion` e responde (smoke test). Ele não mede a qualidade do modelo. Na T2, a versão treinada com
5 árvores foi promovida sem validação e a API continuou respondendo 200, com a previsão das 18h caindo de 842
para 402. Quem cuida disso é a validação antes da promoção (Desafio 1), um portão de qualidade no pipeline
(fim da T3) e o monitoramento em produção (Aula 3).
