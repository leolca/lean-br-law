"""Internal article-occurrence graph; same constructor as deep_checks."""
from __future__ import annotations
import json
from collections import Counter
from pathlib import Path
from deep_checks import build_citation_graph

def analyze_diploma(name: str, ast_path: Path) -> dict:
    ast = json.loads(ast_path.read_text(encoding="utf-8"))
    vertices, article_ids, edges = build_citation_graph(ast)
    indegree = Counter(t for s,t in edges)
    connected = {v for e in edges for v in e}
    hubs = [{"id": vertices[v]["id"], "occurrence_id": v, "in_degree": n}
            for v,n in sorted(indegree.items(),key=lambda x:(-x[1],x[0]))]
    return {"diploma": name, "unit": "occurrence_pair",
            "artigos": len(article_ids), "arestas_unicas": len(edges),
            "artigos_conectados": len(connected), "artigos_isolados": len(article_ids-connected),
            "top_5_hubs": hubs[:5],
            "revogados_ainda_citados": [h for h in hubs if vertices[h["occurrence_id"]]["revoked"]]}

def main():
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument("--data-dir",default="revision_outputs")
    ap.add_argument("--output")
    args=ap.parse_args()
    d=Path(args.data_dir)
    summary={n:analyze_diploma(n,d/f"{n}_ast.json") for n in ("cf88","cc2002","cp1940","clt1943")}
    p=Path(args.output) if args.output else d/"graph_summary.json"
    p.write_text(json.dumps(summary,ensure_ascii=False,indent=2))
    print(json.dumps(summary,ensure_ascii=False,indent=2))
if __name__=="__main__": main()
