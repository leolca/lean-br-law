"""Gera módulo Lean 4 com o catálogo estrutural e proveniência de todos os dispositivos da CF/88."""

from __future__ import annotations

import json
from pathlib import Path


def lean_escape(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")


def main() -> None:
    ast = json.loads(Path("data/cf88_ast.json").read_text(encoding="utf-8"))
    nodes: list[dict] = []

    def walk(n: dict) -> None:
        nodes.append(n)
        for ch in n["children"]:
            walk(ch)

    for art in ast["artigos"]:
        walk(art)

    lines = [
        "/-",
        "  Arquivo gerado automaticamente por src/ast_to_lean.py a partir de data/cf88_ast.json.",
        "  Contém o catálogo completo de dispositivos da CF/88 e ADCT para rastreabilidade (provenance).",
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
        "  parte : Parte",
        "  tipo : TipoDispositivo",
        "  revogado : Bool",
        "  linhaHtml : Nat",
        "  deriving DecidableEq, Repr",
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
            lines.append(
                f'  {{ id := "{nid}", parte := {parte}, tipo := {tipo}, revogado := {rev}, linhaHtml := {n["line_index"]} }},'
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

    out = Path("lean/Cf88/Catalogo.lean")
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"Gerado {out} com {len(nodes)} dispositivos.")


if __name__ == "__main__":
    main()
