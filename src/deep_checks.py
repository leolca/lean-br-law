"""Análises estruturais aprofundadas (itens 2, 3, 4 e 6) sobre as 8 ASTs."""

from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from linter import (
    RE_ART_REF,
    RE_ARTS_PLURAL,
    build_index,
    expand_number_list,
    guess_target_part,
    is_external_context,
    norm,
)

DIPLOMAS = (
    "cf88",
    "cc2002",
    "cp1940",
    "clt1943",
    "ctn1966",
    "lei8213",
    "ec103",
    "lc214",
)

RE_DEADLINE = re.compile(
    r"\b(\d+|um|uma|dois|duas|três|quatro|cinco|seis|sete|oito|nove|dez|"
    r"quinze|vinte|trinta|sessenta|noventa|cento\s+e\s+oitenta)\s+"
    r"(dias?(?:\s+(?:úteis|corridos))?|meses|mês|anos?)\b",
    re.IGNORECASE,
)
RE_DEADLINE_CTX = re.compile(
    r"prazo|prescrev|prescriç|decad|decai|recurso|impugn|pagamento|"
    r"recolhimento|carência|requer|decisão|intimaç|notificaç|vencimento",
    re.IGNORECASE,
)
RE_PRESC_DECAD = re.compile(r"prescrev|prescriç|decadênc|decair", re.IGNORECASE)

RE_DEF = re.compile(
    r"(?:considera[m]?-se|entende-se\s+por|para\s+os\s+(?:efeitos|fins)|"
    r"denomina[m]?-se|reputa[m]?-se)",
    re.IGNORECASE,
)

SHARED_CONCEPTS = {
    "empresa_empregador": re.compile(r"\b(empresa|empregador|estabelecimento)\b", re.I),
    "contribuinte_responsavel": re.compile(r"\b(contribuinte|responsável\s+tributário|sujeito\s+passivo)\b", re.I),
    "dependente": re.compile(r"\b(dependente|dependentes)\b", re.I),
    "receita_faturamento": re.compile(r"\b(receita\s+bruta|faturamento)\b", re.I),
    "domicilio": re.compile(r"\b(domicílio)\b", re.I),
}

RE_LC_CF = re.compile(r"\blei\s+complementar\b", re.IGNORECASE)


def iter_active_nodes(ast: dict):
    def walk(node: dict, art_id: str):
        if node.get("revoked"):
            return
        yield node, art_id
        for ch in node.get("children", []):
            yield from walk(ch, art_id)

    for art in ast["artigos"]:
        yield from walk(art, art["id"])


def build_citation_graph(ast: dict) -> tuple[dict, set[str], set[tuple[str, str]]]:
    index, _ = build_index(ast)
    art_ids = {a["id"] for a in ast["artigos"]}
    edges: set[tuple[str, str]] = set()

    for node, cur_art_id in iter_active_nodes(ast):
        text = node["text"]
        for m in RE_ART_REF.finditer(text):
            if node["kind"] == "artigo" and m.start() == 0:
                continue
            if is_external_context(text, m.start(), m.end()):
                continue
            after = text[m.end() : min(len(text), m.end() + 70)]
            part = guess_target_part(node, after)
            tgt = f"{part}:art.{norm(m.group(1))}"
            if tgt in art_ids and tgt != cur_art_id:
                edges.add((cur_art_id, tgt))

        for m in RE_ARTS_PLURAL.finditer(text):
            if is_external_context(text, m.start(), m.end()):
                continue
            after = text[m.end() : min(len(text), m.end() + 70)]
            part = guess_target_part(node, after)
            for num in expand_number_list(m.group(1)):
                tgt = f"{part}:art.{num}"
                if tgt in art_ids and tgt != cur_art_id:
                    edges.add((cur_art_id, tgt))

    return index, art_ids, edges


def tarjan_sccs(nodes: set[str], adj: dict[str, list[str]]) -> list[list[str]]:
    idx_counter = 0
    indices: dict[str, int] = {}
    lowlink: dict[str, int] = {}
    stack: list[str] = []
    on_stack: set[str] = set()
    sccs: list[list[str]] = []

    sys.setrecursionlimit(max(sys.getrecursionlimit(), len(nodes) + 500))

    def strongconnect(v: str) -> None:
        nonlocal idx_counter
        indices[v] = idx_counter
        lowlink[v] = idx_counter
        idx_counter += 1
        stack.append(v)
        on_stack.add(v)

        for w in adj.get(v, []):
            if w not in indices:
                strongconnect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])
            elif w in on_stack:
                lowlink[v] = min(lowlink[v], indices[w])

        if lowlink[v] == indices[v]:
            comp = []
            while True:
                w = stack.pop()
                on_stack.remove(w)
                comp.append(w)
                if w == v:
                    break
            if len(comp) > 1:
                sccs.append(comp)

    for v in sorted(nodes):
        if v not in indices:
            strongconnect(v)
    return sccs


def longest_dag_chain(adj: dict[str, list[str]], sccs: list[list[str]]) -> tuple[int, list[str]]:
    """Calcula a maior cadeia simples no grafo condensado (aprox. para nós fora de ciclos)."""
    in_cycle = {n for comp in sccs for n in comp}
    memo: dict[str, tuple[int, list[str]]] = {}

    def dfs(u: str, seen: set[str]) -> tuple[int, list[str]]:
        if u in memo and u not in in_cycle:
            return memo[u]
        best_len = 0
        best_path: list[str] = [u]
        for v in adj.get(u, []):
            if v in seen:
                continue
            l, p = dfs(v, seen | {v})
            if l + 1 > best_len:
                best_len = l + 1
                best_path = [u] + p
        res = (best_len, best_path)
        if u not in in_cycle:
            memo[u] = res
        return res

    overall_len = 0
    overall_path: list[str] = []
    for u in sorted(adj.keys()):
        if u in in_cycle:
            continue
        l, p = dfs(u, {u})
        if l > overall_len:
            overall_len = l
            overall_path = p
    return overall_len, overall_path


def run_all() -> dict:
    data_dir = Path(__file__).resolve().parent.parent / "data"
    results: dict = {
        "deadlines": {},
        "graph_deep": {},
        "definitions": defaultdict(list),
        "lc_reservation": {},
    }

    for name in DIPLOMAS:
        ast = json.loads((data_dir / f"{name}_ast.json").read_text(encoding="utf-8"))

        # --- Item 2: Prazos e prescrição/decadência ---
        dl_counts = Counter()
        presc_samples = []
        for node, art_id in iter_active_nodes(ast):
            text = node["text"]
            if RE_DEADLINE_CTX.search(text):
                for m in RE_DEADLINE.finditer(text):
                    unit = m.group(2).lower()
                    if "úteis" in unit:
                        dl_counts["dias_uteis"] += 1
                    elif "corridos" in unit:
                        dl_counts["dias_corridos"] += 1
                    elif unit.startswith("dia"):
                        dl_counts["dias_silente"] += 1
                    elif "mês" in unit or "meses" in unit:
                        dl_counts["meses"] += 1
                    else:
                        dl_counts["anos"] += 1
            if RE_PRESC_DECAD.search(text) and len(presc_samples) < 6:
                presc_samples.append({"id": node["id"], "text": text[:220]})

        results["deadlines"][name] = {
            "counts": dict(dl_counts),
            "presc_decad_samples": presc_samples,
        }

        # --- Item 3: Grafo aprofundado (ciclos, cadeias, dominó) ---
        index, art_ids, edges = build_citation_graph(ast)
        adj: dict[str, list[str]] = defaultdict(list)
        in_deg: Counter[str] = Counter()
        for s, t in edges:
            adj[s].append(t)
            in_deg[t] += 1

        sccs = tarjan_sccs(art_ids, adj)
        mutual_pairs = [
            (s, t) for s, t in sorted(edges) if s < t and (t, s) in edges
        ]
        max_chain_len, max_chain_path = longest_dag_chain(adj, sccs)
        revoked_cited = [
            {"id": aid, "in_degree": deg}
            for aid, deg in in_deg.most_common()
            if index[aid]["revoked"]
        ]

        results["graph_deep"][name] = {
            "artigos": len(art_ids),
            "arestas": len(edges),
            "sccs_count": len(sccs),
            "sccs_sizes": sorted([len(c) for c in sccs], reverse=True)[:10],
            "mutual_pairs_count": len(mutual_pairs),
            "mutual_pairs_sample": mutual_pairs[:5],
            "max_dag_chain_hops": max_chain_len,
            "max_dag_chain_sample": max_chain_path[:8],
            "revoked_cited_count": len(revoked_cited),
            "revoked_cited_top5": revoked_cited[:5],
        }

        # --- Item 4: Definições concorrentes ---
        for node, art_id in iter_active_nodes(ast):
            text = node["text"]
            if not RE_DEF.search(text):
                continue
            for cname, cregex in SHARED_CONCEPTS.items():
                if cregex.search(text):
                    results["definitions"][cname].append(
                        {"diploma": name, "id": node["id"], "text": text[:240]}
                    )

        # --- Item 6: Reserva de lei complementar ---
        lc_mentions = []
        for node, art_id in iter_active_nodes(ast):
            text = node["text"]
            if RE_LC_CF.search(text):
                lc_mentions.append({"id": node["id"], "text": text[:200]})
        results["lc_reservation"][name] = {
            "mentions_count": len(lc_mentions),
            "samples": lc_mentions[:6],
        }

    results["definitions"] = dict(results["definitions"])
    out_path = data_dir / "deep_checks_summary.json"
    out_path.write_text(
        json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Saved {out_path}")

    print("\n=== ITEM 2: PRAZOS ===")
    for name in DIPLOMAS:
        print(f"  {name}: {results['deadlines'][name]['counts']}")

    print("\n=== ITEM 3: GRAFO APROFUNDADO ===")
    for name in DIPLOMAS:
        g = results["graph_deep"][name]
        print(
            f"  {name}: edges={g['arestas']}, SCCs={g['sccs_count']} (sizes={g['sccs_sizes']}), "
            f"mutual_pairs={g['mutual_pairs_count']}, max_chain={g['max_dag_chain_hops']} hops, "
            f"revoked_cited={g['revoked_cited_count']}"
        )

    print("\n=== ITEM 4: DEFINIÇÕES CONCORRENTES ===")
    for cname, items in results["definitions"].items():
        by_dip = Counter(i["diploma"] for i in items)
        print(f"  {cname}: total={len(items)} -> {dict(by_dip)}")

    print("\n=== ITEM 6: MENÇÕES A LEI COMPLEMENTAR ===")
    for name in DIPLOMAS:
        print(f"  {name}: {results['lc_reservation'][name]['mentions_count']}")


if __name__ == "__main__":
    run_all()
