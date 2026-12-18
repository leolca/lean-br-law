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
    is_external_context,
    norm, occurrence_id, reference_targets, resolve_target, strip_editorial_notes, editorial_spans,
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
        yield from walk(art, occurrence_id(art))


def build_citation_graph(ast: dict, journal=None):
    """Graph on native *article occurrences*. Ambiguous target sets produce
    journal rows, never a guessed edge. Explicitly marked targets kept as
    documentary signals; marked sources/ancestors excluded.
    """
    if ast.get("schema_version") != 2:
        raise ValueError("Graph requires revised AST schema 2")
    index, _ = build_index(ast)
    vertices = {occurrence_id(a): a for a in ast["artigos"]}
    edges = set()
    for node, source in iter_active_nodes(ast):
        text = strip_editorial_notes(node["text"])
        for kind, pattern in (("single", RE_ART_REF), ("plural", RE_ARTS_PLURAL)):
            for m in pattern.finditer(text):
                if kind == "single" and node["kind"] == "artigo" and m.start() == 0:
                    continue
                if is_external_context(text, m.start(), m.end()):
                    if journal is not None:
                        journal.append({"source": source, "source_node": occurrence_id(node),
                                        "pattern": kind, "span": [m.start(), m.end()], "status": "external_heuristic"})
                    continue
                after = text[m.end():min(len(text), m.end()+70)]
                labels = [norm(m.group(1))] if kind == "single" else expand_number_list(m.group(1))
                for num in labels:
                    res = resolve_target(index, reference_targets(node, after, f"art.{num}"))
                    target = None
                    if res["status"] in ("resolved", "marked"):
                        candidate = res["candidates"][0]["occurrence_id"]
                        if candidate in vertices and candidate != source:
                            target = candidate
                            edges.add((source, target))
                    if journal is not None:
                        journal.append({"source": source, "source_node": occurrence_id(node),
                                        "pattern": kind, "span": [m.start(), m.end()],
                                        **res, "edge_target": target})
    return vertices, set(vertices), edges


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

        for w in sorted(adj.get(v, [])):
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
                sccs.append(sorted(comp))

    for v in sorted(nodes):
        if v not in indices:
            strongconnect(v)
    return sccs


def condensation_longest_path(nodes, edges, sccs):
    """Exact maximum number of edges between SCCs in condensation DAG.
    Lexicographic tie-breaking. Singletons retained, isolated nodes included.
    """
    cyclic = {v for c in sccs for v in c}
    components = sorted([tuple(sorted(c)) for c in sccs] +
                        [(v,) for v in nodes if v not in cyclic])
    owner = {v: c for c in components for v in c}
    dag = {c: set() for c in components}
    for a, b in edges:
        if owner[a] != owner[b]:
            dag[owner[a]].add(owner[b])
    indegree = {c: 0 for c in components}
    for targets in dag.values():
        for c in targets:
            indegree[c] += 1
    ready = sorted(c for c in components if indegree[c] == 0)
    order = []
    while ready:
        c = ready.pop(0); order.append(c)
        for t in sorted(dag[c]):
            indegree[t] -= 1
            if indegree[t] == 0:
                ready.append(t); ready.sort()
    if len(order) != len(components):
        raise AssertionError("Condensation must be acyclic")
    best = {}
    for c in reversed(order):
        choices = [(c,) + best[t] for t in sorted(dag[c])] or [(c,)]
        best[c] = min(choices, key=lambda p: (-len(p), p))
    path = min(best.values(), key=lambda p: (-len(p), p)) if best else ()
    return {"components_count": len(components), "condensation_edges_count": sum(map(len, dag.values())),
            "max_dag_chain_hops": max(0, len(path)-1),
            "max_dag_chain_path": [list(c) for c in path]}


def longest_dag_chain(adj, sccs):
    # Compatibility entry point: returns COMPONENTS (not article vertices).
    edges = {(a,b) for a,targets in adj.items() for b in targets}
    nodes = set(adj) | {b for a,b in edges} | {v for c in sccs for v in c}
    r = condensation_longest_path(nodes,edges,sccs)
    return r["max_dag_chain_hops"], r["max_dag_chain_path"]


def deadline_counts(text):
    counts = Counter()
    if RE_DEADLINE_CTX.search(text):
        for m in RE_DEADLINE.finditer(text):
            unit = m.group(2).lower()
            kind = ("dias_uteis" if "úteis" in unit else "dias_corridos" if "corridos" in unit
                    else "dias_silente" if unit.startswith("dia") else "meses" if unit in ("mês","meses") else "anos")
            counts[kind] += 1
    return counts


def analyze(ast: dict, name: str, journal=None):
    dl, raw_dl = Counter(), Counter()
    defs, lc_occ = defaultdict(list), []
    raw_lc, lc_tokens, note_count, raw_lc_tokens = 0, 0, 0, 0
    presc_samples = []
    for node, _ in iter_active_nodes(ast):
        raw = node["text"]
        text = strip_editorial_notes(raw)
        note_count += len(editorial_spans(raw))
        dl.update(deadline_counts(text)); raw_dl.update(deadline_counts(raw))
        raw_n = len(list(RE_LC_CF.finditer(raw)))
        raw_lc += bool(raw_n); raw_lc_tokens += raw_n
        n = len(list(RE_LC_CF.finditer(text)))
        if n:
            lc_occ.append({"id": node["id"], "occurrence_id": occurrence_id(node), "matches": n, "text": text[:200]})
            lc_tokens += n
        if RE_PRESC_DECAD.search(text) and len(presc_samples) < 6:
            presc_samples.append({"id": node["id"], "occurrence_id": occurrence_id(node), "text": text[:220]})
        if RE_DEF.search(text):
            for cname, cregex in SHARED_CONCEPTS.items():
                if cregex.search(text):
                    defs[cname].append({"diploma": name, "id": node["id"], "occurrence_id": occurrence_id(node), "text": text[:240]})
    vertices, art_ids, edges = build_citation_graph(ast, journal)
    adj = defaultdict(list); indeg = Counter()
    for a,b in sorted(edges):
        adj[a].append(b); indeg[b] += 1
    sccs = tarjan_sccs(art_ids,adj)
    cond = condensation_longest_path(art_ids, edges, sccs)
    mutual = [(a,b) for a,b in sorted(edges) if a < b and (b,a) in edges]
    marked = [{"id": vertices[v]["id"], "occurrence_id": v, "in_degree": k}
              for v,k in sorted(indeg.items(), key=lambda x:(-x[1],x[0])) if vertices[v]["revoked"]]
    graph = {"unit": "occurrence_pair", "artigos": len(art_ids), "arestas": len(edges),
             "sccs_count": len(sccs), "sccs_sizes": sorted(map(len,sccs),reverse=True),
             "mutual_pairs_count": len(mutual), "mutual_pairs_sample": mutual[:5],
             **cond, "revoked_cited_count": len(marked), "revoked_cited_top5": marked[:5]}
    return {"deadlines": {"counts": dict(sorted(dl.items())), "raw_counts": dict(sorted(raw_dl.items())),
                          "unit": "regex_match_with_context", "presc_decad_samples": presc_samples},
            "graph": graph, "definitions": dict(defs),
            "lc": {"mentions_count": len(lc_occ), "match_count": lc_tokens,
                   "raw_mentions_count": raw_lc, "raw_match_count": raw_lc_tokens,
                   "unit": "native_unmarked_occurrence_with_pattern",
                   "editorial_spans_removed": note_count, "samples": lc_occ[:6]},
            "vertices": vertices, "edges": sorted(edges)}


def run_all(data_dir=None, output=None, journal_dir=None):
    data_dir = Path(data_dir) if data_dir else Path(__file__).resolve().parent.parent / "revision_outputs"
    results = {"schema_version": 2, "note_policy": "balanced recognized parentheticals only; lexical cues, not legal findings",
               "deadlines": {}, "graph_deep": {}, "definitions": defaultdict(list), "lc_reservation": {}}
    for name in DIPLOMAS:
        ast = json.loads((data_dir/f"{name}_ast.json").read_text())
        journal = [] if journal_dir else None
        a = analyze(ast,name,journal)
        results["deadlines"][name] = a["deadlines"]
        results["graph_deep"][name] = a["graph"]
        results["lc_reservation"][name] = a["lc"]
        for k,rows in a["definitions"].items():
            results["definitions"][k].extend(rows)
        if journal_dir:
            p = Path(journal_dir); p.mkdir(parents=True,exist_ok=True)
            (p/f"{name}_graph.json").write_text(json.dumps({"edges":a["edges"],"checks":journal},ensure_ascii=False,indent=2))
    results["definitions"] = dict(results["definitions"])
    out = Path(output) if output else data_dir/"deep_checks_summary.json"
    out.write_text(json.dumps(results,ensure_ascii=False,indent=2))
    print(f"Saved {out}")
    return results


if __name__ == "__main__":
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument("--data-dir",default="revision_outputs")
    ap.add_argument("--output")
    ap.add_argument("--journal-dir")
    args=ap.parse_args()
    run_all(args.data_dir,args.output,args.journal_dir)
