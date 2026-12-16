"""Análise de grafo e centralidade das remissões internas nos 4 diplomas."""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from linter import (
    RE_ART_REF,
    RE_ARTS_PLURAL,
    build_index,
    expand_number_list,
    guess_target_part,
    is_external_context,
    norm,
)


def analyze_diploma(name: str, ast_path: Path) -> dict:
    ast = json.loads(ast_path.read_text(encoding="utf-8"))
    index, _ = build_index(ast)
    art_ids = {a["id"] for a in ast["artigos"]}
    edges: set[tuple[str, str]] = set()

    def walk(node: dict, cur_art_id: str) -> None:
        if node["revoked"]:
            return
        text = node["text"]

        for m in RE_ART_REF.finditer(text):
            if node["kind"] == "artigo" and m.start() == 0:
                continue
            if is_external_context(text, m.start(), m.end()):
                continue
            after = text[m.end():min(len(text), m.end() + 70)]
            part = guess_target_part(node, after)
            tgt = f"{part}:art.{norm(m.group(1))}"
            if tgt in art_ids and tgt != cur_art_id:
                edges.add((cur_art_id, tgt))

        for m in RE_ARTS_PLURAL.finditer(text):
            if is_external_context(text, m.start(), m.end()):
                continue
            after = text[m.end():min(len(text), m.end() + 70)]
            part = guess_target_part(node, after)
            for num in expand_number_list(m.group(1)):
                tgt = f"{part}:art.{num}"
                if tgt in art_ids and tgt != cur_art_id:
                    edges.add((cur_art_id, tgt))

        for ch in node["children"]:
            walk(ch, cur_art_id)

    for art in ast["artigos"]:
        walk(art, art["id"])

    in_deg: Counter[str] = Counter()
    out_deg: Counter[str] = Counter()
    for s, t in edges:
        out_deg[s] += 1
        in_deg[t] += 1

    connected = set(in_deg.keys()) | set(out_deg.keys())
    revoked_with_indeg = [
        {"id": aid, "in_degree": deg}
        for aid, deg in in_deg.most_common()
        if index[aid]["revoked"]
    ]

    return {
        "diploma": name,
        "artigos": len(art_ids),
        "arestas_unicas": len(edges),
        "artigos_conectados": len(connected),
        "artigos_isolados": len(art_ids) - len(connected),
        "top_5_hubs": [{"id": aid, "in_degree": deg} for aid, deg in in_deg.most_common(5)],
        "revogados_ainda_citados": revoked_with_indeg,
    }


def main() -> None:
    summary = {}
    for name in ("cf88", "cc2002", "cp1940", "clt1943"):
        res = analyze_diploma(name, Path(f"data/{name}_ast.json"))
        summary[name] = res
        print(f"=== {name} ===")
        print(f"  Artigos: {res['artigos']} | Arestas: {res['arestas_unicas']} | Isolados: {res['artigos_isolados']}")
        print(f"  Top 5 hubs: {res['top_5_hubs']}")
        print(f"  Revogados citados: {res['revogados_ainda_citados']}")

    Path("data/graph_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
