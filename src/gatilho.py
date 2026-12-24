"""Gatilho de retreino: lê os sinais do mês e responde `retreinar=true` ou `retreinar=false`.

    python src/gatilho.py          # depois do monitor.py e do drift.py

No GitHub Actions, a resposta também vai para $GITHUB_OUTPUT: é ela que liga (ou não) o job `retreinar`.
"""
import json
import os


def decidir(razao: float, ks_max: float, meses_desde_treino: int,
            limite_razao: float = 1.3, limite_ks: float = 0.2, min_meses: int = 2) -> tuple[bool, str]:
    """Gatilho combinado: o erro passou do limite, ou houve drift e o modelo já tem alguns meses."""
    if razao > limite_razao:
        return True, f"performance: razão {razao:.2f} > {limite_razao}"
    if ks_max > limite_ks and meses_desde_treino >= min_meses:
        return True, f"drift: KS {ks_max:.2f} > {limite_ks} com {meses_desde_treino} meses desde o treino"
    return False, "nenhum sinal passou do limite"


def main():
    from monitoramento import parametros

    p = parametros()
    monitor = json.load(open("reports/monitor.json"))
    drift = json.load(open("reports/drift.json"))
    if monitor["mes"] != drift["mes"]:
        raise SystemExit(f"Relatórios de meses diferentes: {monitor['mes']} e {drift['mes']}")

    retreinar, motivo = decidir(monitor["razao"], drift["ks_max"], monitor["meses_desde_treino"],
                                p["limite_razao"], p["limite_ks"], p["min_meses"])
    json.dump({"mes": monitor["mes"], "retreinar": retreinar, "motivo": motivo},
              open("reports/gatilho.json", "w"), indent=2, ensure_ascii=False)

    linhas = f"retreinar={str(retreinar).lower()}\nmes={monitor['mes']}\n"
    print(linhas + f"motivo: {motivo}")
    if saida := os.getenv("GITHUB_OUTPUT"):
        with open(saida, "a") as f:
            f.write(linhas)


if __name__ == "__main__":
    main()
