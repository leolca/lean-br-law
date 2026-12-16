"""Amostragem estratificada reprodutível (seed=2026, n=100) para auditoria de recall."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

from linter import RE_ART_REF, RE_ARTS_PLURAL, RE_PAR_DO_ART, RE_INC_DO_ART


def collect_nodes(ast: dict) -> list[dict]:
    nodes: list[dict] = []

    def walk(n: dict) -> None:
        nodes.append(n)
        for ch in n["children"]:
            walk(ch)

    for a in ast["artigos"]:
        walk(a)
    return nodes


def main() -> None:
    rng = random.Random(2026)
    sample_rows = []
    stats = {}

    for name in ("cf88", "cc2002", "cp1940", "clt1943"):
        ast = json.loads(Path(f"data/{name}_ast.json").read_text(encoding="utf-8"))
        nodes = [n for n in collect_nodes(ast) if not n["revoked"]]
        picked = rng.sample(nodes, 25)

        has_ref = 0
        has_relative = 0
        has_external = 0
        for n in picked:
            t = n["text"]
            if RE_ART_REF.search(t) or RE_PAR_DO_ART.search(t) or RE_INC_DO_ART.search(t) or RE_ARTS_PLURAL.search(t):
                has_ref += 1
            if re.search(r"\b(?:anterior|seguinte|subsequente|deste\s+artigo|desta\s+lei)\b", t, re.IGNORECASE):
                has_relative += 1
            if re.search(r"\b(?:Lei|Decreto|Código|Constituição|Emenda)\b", t, re.IGNORECASE):
                has_external += 1
            sample_rows.append({
                "diploma": name,
                "id": n["id"],
                "kind": n["kind"],
                "text_preview": t[:140],
            })

        stats[name] = {
            "sample_n": 25,
            "com_citacao_numerica": has_ref,
            "com_remissao_relativa": has_relative,
            "com_mencao_externa": has_external,
        }
        print(f"{name}: {stats[name]}")

    out = {"seed": 2026, "total_sample": len(sample_rows), "stats": stats, "sample": sample_rows}
    Path("data/recall_sample_100.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("Amostra de 100 dispositivos salva em data/recall_sample_100.json")


if __name__ == "__main__":
    main()
