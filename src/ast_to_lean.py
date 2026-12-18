"""Gera módulo Lean 4 com o catálogo estrutural e proveniência de todos os dispositivos da CF/88."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def lean_escape(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")


def generate(ast_path: Path, out: Path) -> None:
    raw = ast_path.read_bytes()
    ast = json.loads(raw)
    nodes: list[dict] = []

    def walk(n: dict) -> None:
        nodes.append(n)
        for ch in n["children"]:
            walk(ch)

    for art in ast["artigos"]:
        walk(art)

    assert ast.get("schema_version") == 2, "Generate from revised AST only"
    assert len({n["occurrence_id"] for n in nodes}) == len(nodes), "Occurrence IDs must be unique"
    lines = [
        "/-",
        "  Arquivo gerado automaticamente por src/ast_to_lean.py a partir da AST constitucional revisada.",
        "  Projeção das ocorrências nativas extraídas da CF/88 e ADCT (não prova completude normativa).",
        "-/",
        "",
        "namespace Cf88.Catalogo",
        "",
        "inductive Parte where",
        "  | cf",
        "  | adct",
        "  deriving DecidableEq, Repr",
        "",
        "inductive TipoDispositivo where",
        "  | artigo",
        "  | paragrafo",
        "  | inciso",
        "  | alinea",
        "  | item",
        "  deriving DecidableEq, Repr",
        "",
        "structure Dispositivo where",
        "  id : String",
        "  occurrenceId : String",
        "  parentOccurrenceId : String",
        "  parte : Parte",
        "  tipo : TipoDispositivo",
        "  revogado : Bool",
        "  ancestorMarked : Bool",
        "  linhaHtml : Nat",
        "  deriving DecidableEq, Repr",
        "",
        f'def astSHA256 : String := "{hashlib.sha256(raw).hexdigest()}"',
        f'def sourceSHA256 : String := "{ast["source_sha256"]}"',
        "",
    ]

    chunk_size = 50
    chunk_names = []
    for start in range(0, len(nodes), chunk_size):
        chunk = nodes[start:start + chunk_size]
        cname = f"bloco_{start // chunk_size}"
        chunk_names.append(cname)
        lines.append(f"private def {cname} : Array Dispositivo := #[")
        for n in chunk:
            parte = "Parte.cf" if n["part"] == "cf" else "Parte.adct"
            tipo = f"TipoDispositivo.{n['kind']}"
            rev = "true" if n["revoked"] else "false"
            nid = lean_escape(n["id"])
            occ = lean_escape(n["occurrence_id"])
            par = lean_escape(n["parent_occurrence_id"] or "")
            anc = "true" if n["ancestor_marked"] else "false"
            lines.append(
                f'  {{ id := "{nid}", occurrenceId := "{occ}", parentOccurrenceId := "{par}", parte := {parte}, tipo := {tipo}, revogado := {rev}, ancestorMarked := {anc}, linhaHtml := {n["line_index"]} }},'
            )
        lines.append("]")
        lines.append("")

    lines.append("def dispositivos : Array Dispositivo :=")
    lines.append("  " + " ++ ".join(chunk_names))
    lines.extend([
        "",
        f"theorem total_dispositivos_catalogo : dispositivos.size = {len(nodes)} := by",
        "  simp only [dispositivos, Array.size_append]",
        "  rfl",
        "",
        "end Cf88.Catalogo",
        "",
    ])

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"Gerado {out} com {len(nodes)} dispositivos.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ast",default="revision_outputs/cf88_ast.json")
    ap.add_argument("--output",default="revision_outputs/Catalogo.lean")
    args=ap.parse_args()
    generate(Path(args.ast), Path(args.output))

if __name__ == "__main__":
    main()
