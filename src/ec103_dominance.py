"""Mapa de elegibilidade e dominância das regras da EC nº 103/2019 em 2026 (RGPS)."""

from __future__ import annotations

import json
from pathlib import Path


def coef_art26(sexo: str, tc: int) -> int:
    base = 15 if sexo == "M" else 20
    if tc <= base:
        return 60
    return min(100, 60 + 2 * (tc - base))


def eval_profile_2026(sexo: str, idade: int, tc: int) -> dict:
    """Avalia elegibilidade e coeficiente RMI (%) em 2026 nas regras gerais (não-professor)."""
    pontos_req = 93 if sexo == "M" else 103
    prog_idade_req = 59.5 if sexo == "M" else 64.5
    tc_req = 30 if sexo == "M" else 35
    idade_urbana_req = 62 if sexo == "M" else 65

    eligible = {}

    # Art. 15: Pontos
    if tc >= tc_req and (idade + tc) >= pontos_req:
        eligible["pontos_art15"] = coef_art26(sexo, tc)

    # Art. 16: Idade Mínima Progressiva
    if tc >= tc_req and idade >= prog_idade_req:
        eligible["prog_art16"] = coef_art26(sexo, tc)

    # Art. 18/19: Idade Urbana (15 anos tc para filiados pré-EC 103)
    if tc >= 15 and idade >= idade_urbana_req:
        eligible["idade_art18"] = coef_art26(sexo, tc)

    return eligible


def main() -> None:
    summary = {}
    for sexo in ("M", "H"):
        counts = {
            "total_pares": 0,
            "elegivel_alguma": 0,
            "so_idade_art18": 0,
            "prog_sem_pontos": 0,
            "pontos_sem_prog": 0,
            "ambas_15_16": 0,
        }
        grid = []
        for idade in range(52, 71):
            for tc in range(15, 43):
                counts["total_pares"] += 1
                el = eval_profile_2026(sexo, idade, tc)
                if el:
                    counts["elegivel_alguma"] += 1
                p15 = "pontos_art15" in el
                p16 = "prog_art16" in el
                p18 = "idade_art18" in el
                if p18 and not p15 and not p16:
                    counts["so_idade_art18"] += 1
                if p16 and not p15:
                    counts["prog_sem_pontos"] += 1
                if p15 and not p16:
                    counts["pontos_sem_prog"] += 1
                if p15 and p16:
                    counts["ambas_15_16"] += 1
                grid.append({"idade": idade, "tc": tc, "elegivel": el})
        summary[sexo] = {"counts": counts}
        print(f"=== Sexo {sexo} (2026, idade 52..70, tc 15..42) ===")
        print(" ", counts)

    Path("data/ec103_dominance.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
