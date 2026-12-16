"""Parser estrutural genérico para legislação federal do Planalto (HTML) -> AST canônica (LC 95/1998)."""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Optional
from bs4 import BeautifulSoup, Tag


RE_ARTIGO = re.compile(
    r"^Art\.\s*(\d+(?:\.\d{3})*(?:\s*[º°o])?(?:-[A-Z]+)*[A-Z]?)\s*[.\-–—]?\s*(.*)$"
)
RE_PARAGRAFO = re.compile(
    r"^(?:§\s*(\d+(?:\s*[º°o])?(?:-[A-Z]+)?)|Par[áa]grafo\s+[úu]nico)\s*[.\-–—]?\s*(.*)$"
)
RE_INCISO = re.compile(
    r"^([IVXLCDM]+(?:-[A-Z]+)?)(?:\s*[\-–—]\s*|\s+(?=[a-zà-ú]))(.*)$"
)
RE_ALINEA = re.compile(
    r"^([a-z](?:-[a-z0-9]+)?)\)\s*(.*)$"
)
RE_ITEM = re.compile(
    r"^(\d+(?:-[a-z0-9]+)?)\s*[\.\-–—]\s*(.*)$"
)
RE_DIVISAO = re.compile(
    r"^(LIVRO|T[ÍI]TULO|SUBT[ÍI]TULO|CAP[ÍI]TULO|SE[ÇC][ÃA]O|SUBSE[ÇC][ÃA]O)\s+([IVXLCDM\d]+(?:-[A-Z]+)?|[ÚU]NICO)\b(.*)$",
    re.IGNORECASE,
)
RE_REVOGADO = re.compile(
    r"^\s*\(?\s*(?:Revogad[oa]s?|VETAD[OA]|Vide\s+.*Revogad[oa])\b",
    re.IGNORECASE,
)

BLOCK_TAGS = {"p", "div", "blockquote", "h1", "h2", "h3", "h4", "h5", "h6", "li", "tr", "td"}


def normalize_num(raw: str) -> str:
    """Remove pontos de milhar e marcadores ordinais (º, °, o), preservando sufixos como 156-A."""
    s = raw.strip().replace(".", "")
    s = re.sub(r"\s*[º°o]+(?=-|$)", "", s)
    return s.upper()


def extract_blocks(soup: BeautifulSoup) -> list[tuple[str, bool]]:
    """Extrai blocos lógicos de texto e flag de tachado, tratando nós soltos fora de <p>."""
    root = soup.body or soup
    blocks: list[tuple[str, bool]] = []
    cur_parts: list[str] = []
    cur_strike_chars = 0
    cur_total_chars = 0

    def flush() -> None:
        nonlocal cur_parts, cur_strike_chars, cur_total_chars
        text = " ".join("".join(cur_parts).split())
        if text:
            is_strike = cur_total_chars > 0 and (cur_strike_chars >= 0.9 * cur_total_chars)
            blocks.append((text, is_strike))
        cur_parts = []
        cur_strike_chars = 0
        cur_total_chars = 0

    def walk_dom(node, in_strike: bool = False) -> None:
        nonlocal cur_strike_chars, cur_total_chars
        if isinstance(node, str):
            t = " ".join(node.split())
            if t:
                cur_parts.append(node)
                cur_total_chars += len(t)
                if in_strike:
                    cur_strike_chars += len(t)
            return
        if not isinstance(node, Tag):
            return
        name = node.name.lower()
        if name in {"script", "style", "head"}:
            return
        if name == "br":
            flush()
            return
        style = node.get("style", "")
        node_strike = in_strike or name in {"strike", "s", "del"} or (
            isinstance(style, str) and "line-through" in style.lower()
        )
        is_block = name in BLOCK_TAGS
        if is_block:
            flush()
        for ch in node.children:
            walk_dom(ch, node_strike)
        if is_block:
            flush()

    walk_dom(root)
    flush()
    return blocks


@dataclass
class Node:
    id: str
    kind: str  # 'artigo', 'paragrafo', 'inciso', 'alinea', 'item'
    label: str
    part: str
    text: str
    revoked: bool = False
    line_index: int = 0
    context: dict = field(default_factory=dict)
    children: list["Node"] = field(default_factory=list)


def parse_planalto_html(
    html_path: Path,
    default_part: str = "cf",
    is_cf88: bool = False,
) -> dict:
    raw_bytes = html_path.read_bytes()
    html = raw_bytes.decode("cp1252", errors="replace")
    # Remove tags <html>/<body> espúrias no meio do documento (comum em arquivos do Planalto)
    cleaned_html = re.sub(r"</?(?:html|body)\b[^>]*>", "", html, flags=re.IGNORECASE)
    soup = BeautifulSoup(cleaned_html, "lxml")

    blocks = extract_blocks(soup)

    part = default_part
    started = not (is_cf88 or default_part == "clt1943")
    context: dict[str, Optional[str]] = {
        "livro": None,
        "titulo": None,
        "capitulo": None,
        "secao": None,
        "subsecao": None,
    }

    roots: list[Node] = []
    cur_art: Optional[Node] = None
    cur_par: Optional[Node] = None
    cur_inc: Optional[Node] = None
    cur_ali: Optional[Node] = None

    for idx, (text, strike) in enumerate(blocks):
        if not text:
            continue
        # Ignora redações históricas tachadas (mantidas no HTML não-compilado do Planalto junto à redação vigente)
        # e blocos entre aspas que transcrevem artigos de outras leis alteradas
        if strike or text.startswith(('"', '“')):
            continue

        if not is_cf88 and default_part == "clt1943" and not started:
            if text.startswith("TÍTULO I"):
                started = True
            else:
                continue

        if is_cf88:
            if not started:
                if text.startswith("TÍTULO I"):
                    started = True
                else:
                    continue
            if text.upper().strip() == "ATO DAS DISPOSIÇÕES CONSTITUCIONAIS TRANSITÓRIAS":
                part = "adct"
                context = {"livro": None, "titulo": "ADCT", "capitulo": None, "secao": None, "subsecao": None}
                cur_art = cur_par = cur_inc = cur_ali = None
                continue
            if text.startswith("Brasília, 5 de outubro de 1988"):
                if part == "adct":
                    break
                cur_art = cur_par = cur_inc = cur_ali = None
                continue
        else:
            if text.startswith("Brasília,") and len(roots) > 0:
                break

        m_div = RE_DIVISAO.match(text)
        if m_div and len(text) < 120:
            div_type = (
                m_div.group(1)
                .lower()
                .replace("í", "i")
                .replace("ç", "c")
                .replace("ã", "a")
            )
            div_val = f"{m_div.group(1)} {m_div.group(2)}"
            if div_type == "livro":
                context = {"livro": div_val, "titulo": None, "capitulo": None, "secao": None, "subsecao": None}
            elif div_type == "titulo":
                context["titulo"] = div_val
                context["capitulo"] = None
                context["secao"] = None
                context["subsecao"] = None
            elif div_type == "capitulo":
                context["capitulo"] = div_val
                context["secao"] = None
                context["subsecao"] = None
            elif div_type == "secao":
                context["secao"] = div_val
                context["subsecao"] = None
            elif div_type == "subsecao":
                context["subsecao"] = div_val
            continue

        # 1. Artigo
        m_art = RE_ARTIGO.match(text)
        if m_art:
            num = normalize_num(m_art.group(1))
            body = m_art.group(2).strip()
            revoked = strike or bool(RE_REVOGADO.match(body))
            node = Node(
                id=f"{part}:art.{num}",
                kind="artigo",
                label=num,
                part=part,
                text=text,
                revoked=revoked,
                line_index=idx,
                context=dict(context),
            )
            roots.append(node)
            cur_art = node
            cur_par = None
            cur_inc = None
            cur_ali = None
            continue

        if cur_art is None:
            continue

        # 2. Parágrafo
        m_par = RE_PARAGRAFO.match(text)
        if m_par:
            raw_num = m_par.group(1)
            label = normalize_num(raw_num) if raw_num else "unico"
            body = m_par.group(2).strip()
            revoked = strike or bool(RE_REVOGADO.match(body))
            node = Node(
                id=f"{cur_art.id}:par.{label}",
                kind="paragrafo",
                label=label,
                part=part,
                text=text,
                revoked=revoked,
                line_index=idx,
                context=dict(context),
            )
            cur_art.children.append(node)
            cur_par = node
            cur_inc = None
            cur_ali = None
            continue

        # 3. Inciso
        m_inc = RE_INCISO.match(text)
        if m_inc:
            label = m_inc.group(1).upper()
            body = m_inc.group(2).strip()
            revoked = strike or bool(RE_REVOGADO.match(body))
            parent = cur_par if cur_par is not None else cur_art
            node = Node(
                id=f"{parent.id}:inc.{label}",
                kind="inciso",
                label=label,
                part=part,
                text=text,
                revoked=revoked,
                line_index=idx,
                context=dict(context),
            )
            parent.children.append(node)
            cur_inc = node
            cur_ali = None
            continue

        # 4. Alínea
        m_ali = RE_ALINEA.match(text)
        if m_ali:
            label = m_ali.group(1).lower()
            body = m_ali.group(2).strip()
            revoked = strike or bool(RE_REVOGADO.match(body))
            parent = cur_inc if cur_inc is not None else (cur_par if cur_par is not None else cur_art)
            node = Node(
                id=f"{parent.id}:ali.{label}",
                kind="alinea",
                label=label,
                part=part,
                text=text,
                revoked=revoked,
                line_index=idx,
                context=dict(context),
            )
            parent.children.append(node)
            cur_ali = node
            continue

        # 5. Item
        m_item = RE_ITEM.match(text)
        if m_item:
            label = m_item.group(1)
            body = m_item.group(2).strip()
            revoked = strike or bool(RE_REVOGADO.match(body))
            parent = cur_ali if cur_ali is not None else (cur_inc if cur_inc is not None else cur_art)
            node = Node(
                id=f"{parent.id}:item.{label}",
                kind="item",
                label=label,
                part=part,
                text=text,
                revoked=revoked,
                line_index=idx,
                context=dict(context),
            )
            parent.children.append(node)
            continue

    return {
        "source": str(html_path),
        "default_part": default_part,
        "artigos_count": len(roots),
        "artigos": [asdict(r) for r in roots],
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default="data/cf88_raw.html")
    ap.add_argument("--output", default="data/cf88_ast.json")
    ap.add_argument("--part", default="cf")
    ap.add_argument("--cf88", action="store_true", default=False)
    args = ap.parse_args()

    is_cf = args.cf88 or (args.part == "cf")
    ast = parse_planalto_html(Path(args.input), default_part=args.part, is_cf88=is_cf)
    out_path = Path(args.output)
    out_path.write_text(json.dumps(ast, ensure_ascii=False, indent=2), encoding="utf-8")

    counts: dict[str, int] = {}
    revoked_counts: dict[str, int] = {}

    def walk(node: dict) -> None:
        k = node["kind"]
        counts[k] = counts.get(k, 0) + 1
        if node["revoked"]:
            revoked_counts[k] = revoked_counts.get(k, 0) + 1
        for ch in node["children"]:
            walk(ch)

    for art in ast["artigos"]:
        walk(art)

    print(f"AST salva em {out_path}")
    print(f"Artigos: {len(ast['artigos'])} | Totais: {counts} | Revogados/Vetados: {revoked_counts}")


if __name__ == "__main__":
    main()
