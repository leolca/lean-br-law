"""Run revised documentary pipeline on eight preserved HTMLs; NO V01–V05."""
from __future__ import annotations
import argparse, json, csv, hashlib, sys
from pathlib import Path
from collections import Counter
from parser import parse_planalto_html
from linter import lint, build_index
from deep_checks import run_all,DIPLOMAS
from ast_to_lean import generate
from graph_analysis import analyze_diploma

def write(path, obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding="utf-8")

def pipeline(out: Path):
    if Path.cwd().resolve() != Path(__file__).resolve().parent.parent:
        raise RuntimeError("Run in repository root")
    out = out.resolve()
    historical = Path("data").resolve()
    if out == historical or historical in out.parents:
        raise ValueError("Never write revised results in historical data/")
    out.mkdir(parents=True, exist_ok=True)
    asts = {}
    for name in DIPLOMAS:
        ast = parse_planalto_html(Path(f"data/{name}_raw.html"),"cf" if name=="cf88" else name,name=="cf88")
        asts[name]=ast
        write(out/f"{name}_ast.json",ast)
    totals=[]; all_findings=[]
    for name, ast in asts.items():
        fs, checks=lint(ast, None if name=="cf88" else asts["cf88"])
        write(out/f"{name}_findings.json",fs)
        write(out/f"{name}_resolutions.json",checks)
        index,dups=build_index(ast)
        flat=[x for vs in index.values() for x in vs]
        counts=Counter(r["resolution"]["status"] for r in checks)
        totals.append({"diploma":name,"native_records":len(flat),"native_logical_ids":len(index),
                       "unique_occurrences":len({x["occurrence_id"] for x in flat}),
                       "native_surplus":len(dups),"native_collision_groups":sum(len(v)>1 for v in index.values()),
                       "marked":sum(x["revoked"] for x in flat),"articles":len(ast["artigos"]),
                       "doc_blocks":len(ast["documentary_blocks"]),
                       "quoted_blocks":sum(x["scope"]=="quoted_fragment" for x in ast["documentary_blocks"]),
                       "outside_quote_blocks":sum(x["scope"]=="quoted_outside_structural_scope" for x in ast["documentary_blocks"]),
                       "struck_blocks_preserved":sum(x["struck"] for x in ast["documentary_blocks"]),
                       "heading_repairs":len(ast["heading_repairs"]),"quote_anomalies":len(ast["quote_anomalies"]),
                       "findings":len(fs),"categories":dict(sorted(Counter(f["category"] for f in fs).items())),
                       "resolution_calls":len(checks),"status_counts":dict(sorted(counts.items()))})
        all_findings.extend({"diploma":name,**f} for f in fs if name in ("cf88","cc2002","cp1940","clt1943"))
    write(out/"revision_summary.json",totals)
    fields=["diploma","category","severity","node_id","source_occurrence_id","source_block","target_id","detail","resolution"]
    with (out/"all_findings_central.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore")
        w.writeheader()
        for row in all_findings:
            w.writerow({**row,"resolution":json.dumps(row.get("resolution"),ensure_ascii=False)})
    run_all(out, out/"deep_checks_summary.json", out/"graph_journals")
    write(out/"graph_summary.json",{name:analyze_diploma(name,out/f"{name}_ast.json") for name in ("cf88","cc2002","cp1940","clt1943")})
    generate(out/"cf88_ast.json",out/"Catalogo.lean")
    for row in totals:
        print(row["diploma"],row["native_records"],row["native_surplus"],row["findings"],row["status_counts"])
    return totals

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--output",default="revision_outputs")
    args=ap.parse_args()
    pipeline(Path(args.output))
