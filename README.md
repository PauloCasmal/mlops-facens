# MLOps e Deploy de Modelos em Produção — Facens

Repositório **completo** da disciplina: tudo resolvido, uma branch por aula. Contém os gabaritos.
O ponto de partida dos alunos fica em outro repositório, o `mlops-facens-inicio`.

**Problema do curso:** prever a demanda horária de bicicletas compartilhadas
(*Bike Sharing Dataset*, UCI — Fanaee-T & Gama, 2013, licença CC BY 4.0).

## As branches

Cada branch contém a anterior. Para ver o projeto como ele deve estar no fim de uma aula, abra a branch dela.

| Branch | Aula | O que acrescenta |
|---|---|---|
| `aula_01` | Versionamento e governança | pipeline DVC (6 estágios), dados v1 a v3 (tags `dados-v*`), MLflow, Registry, Desafio 1 |
| `aula_02` | API e deploy | FastAPI, testes, Docker, GitHub Actions, Desafio 2 |
| `aula_03` | Monitoramento e retreino | performance, drift, testes KS e AD, gatilho, workflow de monitoramento, Desafio 3 |

Em cada branch:

- `aulaNN/` e `desafioNN/`: as tarefas **resolvidas**, com as perguntas para discutir e as respostas;
- `material-aluno/`: as mesmas tarefas **com `# TODO`**, prontas para distribuir (há um README com a ordem).

## Rodar

1. **Code → Codespaces → Create codespace** na branch da aula (ou `pip install -r requirements.txt` em Python 3.12).
2. Num terminal, suba o MLflow e deixe aberto: `bash scripts/start_mlflow.sh` (porta 5000).
3. Os dados não vão para o Git, e o remote do DVC é uma pasta local. Num clone novo, baixe e refaça o pipeline:
   ```bash
   python src/get_data.py --until 2012-12-31
   dvc repro prepare split train evaluate plot
   ```

O estágio `compare` precisa de um `@champion` no Registry: ele é criado na T3 da Aula 1.
Da Aula 2 em diante, o MLflow e o remote do DVC ficam no **DagsHub**, com as credenciais no `.env` (Aula 2, T0).

## GitHub Actions

Este repositório roda **sem o DagsHub**. Sem os secrets `MLFLOW_TRACKING_URI`, `MLFLOW_TRACKING_USERNAME` e
`MLFLOW_TRACKING_PASSWORD`, os passos que dependem dele são pulados, com um aviso na execução:

- `imagem` (Aula 2): constrói a imagem, mas pula o teste do container e a publicação;
- `monitorar` (Aula 3): calcula o drift, mas pula a performance e o gatilho, e o job `retreinar` não roda.

No material do aluno não há esse atalho: lá os secrets são obrigatórios. Para ligar tudo aqui, cadastre os três em
**Settings → Secrets and variables → Actions** e tenha um `@champion` no DagsHub.

## Estrutura

```
├── .devcontainer/        # ambiente do Codespaces (Python 3.12, Docker e dependências)
├── .github/workflows/    # ci.yml (Aula 2) e monitoramento.yml (Aula 3)
├── api/ e tests/         # a API e os testes (Aula 2)
├── src/                  # código do projeto: pipeline (Aula 1) e monitoramento (Aula 3)
├── dvc.yaml, params.yaml # o pipeline e os parâmetros
├── aula01/ ...           # notebooks resolvidos
├── desafio01/ ...        # desafios resolvidos
├── material-aluno/       # versões para distribuir
└── materiais-complementares/
```
