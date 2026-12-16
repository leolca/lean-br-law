"""Linter estrutural e referencial para a AST da Constituição Federal."""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path


ROMAN_MAP = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
ROMAN_VALS = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
]


def int_to_roman(n: int) -> str:
    res = []
    for val, sym in ROMAN_VALS:
        while n >= val:
            res.append(sym)
            n -= val
    return "".join(res)


def roman_to_int(s: str) -> int | None:
    s = s.upper().strip()
    if not s or any(c not in ROMAN_MAP for c in s):
        return None
    total = 0
    prev = 0
    for ch in reversed(s):
        val = ROMAN_MAP[ch]
        if val < prev:
            total -= val
        else:
            total += val
            prev = val
    return total


def base_int(label: str) -> int | None:
    m = re.match(r"^(\d+)", label)
    return int(m.group(1)) if m else None


def base_roman_int(label: str) -> int | None:
    m = re.match(r"^([IVXLCDM]+)", label.upper())
    return roman_to_int(m.group(1)) if m else None


def base_letter_ord(label: str) -> int | None:
    m = re.match(r"^([a-z])", label.lower())
    return ord(m.group(1)) - ord("a") + 1 if m else None


def build_index(ast: dict) -> tuple[dict[str, dict], list[str]]:
    index: dict[str, dict] = {}
    duplicates: list[str] = []

    def walk(node: dict) -> None:
        nid = node["id"]
        if nid in index:
            duplicates.append(nid)
        index[nid] = node
        for ch in node["children"]:
            walk(ch)

    for art in ast["artigos"]:
        walk(art)

    return index, duplicates


def check_numbering(ast: dict) -> list[dict]:
    findings: list[dict] = []

    for part in ("cf", "adct"):
        arts = [a for a in ast["artigos"] if a["part"] == part]
        prev_num = 0
        for a in arts:
            num = base_int(a["label"])
            if num is None:
                continue
            if num < prev_num:
                findings.append({
                    "category": "numbering_order",
                    "severity": "error",
                    "node_id": a["id"],
                    "detail": f"Artigo {a['label']} aparece fora de ordem após {prev_num}",
                })
            elif num > prev_num + 1:
                findings.append({
                    "category": "numbering_gap",
                    "severity": "warning",
                    "node_id": a["id"],
                    "detail": f"Salto na numeração de artigos: de {prev_num} para {a['label']}",
                })
            prev_num = max(prev_num, num)

    def check_children(parent: dict) -> None:
        pars = [c for c in parent["children"] if c["kind"] == "paragrafo"]
        incs = [c for c in parent["children"] if c["kind"] == "inciso"]
        alis = [c for c in parent["children"] if c["kind"] == "alinea"]

        if pars:
            has_unico = any(p["label"] == "unico" for p in pars)
            if has_unico and len(pars) > 1:
                findings.append({
                    "category": "paragrafo_unico_com_outros",
                    "severity": "error",
                    "node_id": parent["id"],
                    "detail": f"Artigo possui 'Parágrafo único' junto com outros {len(pars)-1} parágrafos",
                })
            prev_p = 0
            for p in pars:
                if p["label"] == "unico":
                    continue
                n = base_int(p["label"])
                if n is None:
                    continue
                if n > prev_p + 1:
                    findings.append({
                        "category": "numbering_gap",
                        "severity": "warning",
                        "node_id": p["id"],
                        "detail": f"Salto na numeração de parágrafos: de § {prev_p} para § {p['label']}",
                    })
                prev_p = max(prev_p, n)

        if incs:
            prev_i = 0
            for inc in incs:
                n = base_roman_int(inc["label"])
                if n is None:
                    continue
                if n > prev_i + 1:
                    findings.append({
                        "category": "numbering_gap",
                        "severity": "warning",
                        "node_id": inc["id"],
                        "detail": f"Salto na numeração de incisos: de {prev_i} para {inc['label']} ({n})",
                    })
                prev_i = max(prev_i, n)

        if alis:
            prev_a = 0
            for ali in alis:
                n = base_letter_ord(ali["label"])
                if n is None:
                    continue
                if prev_a == 10 and n == 12:
                    prev_a = n
                    continue
                if n > prev_a + 1:
                    findings.append({
                        "category": "numbering_gap",
                        "severity": "warning",
                        "node_id": ali["id"],
                        "detail": f"Salto na numeração de alíneas: de {prev_a} para {ali['label']}",
                    })
                prev_a = max(prev_a, n)

        for ch in parent["children"]:
            check_children(ch)

    for art in ast["artigos"]:
        check_children(art)

    return findings


RE_ART_REF = re.compile(r"\bart\.\s*(\d+(?:\.\d{3})*(?:\s*[º°o])?(?:-[A-Z]+)?)\b", re.IGNORECASE)
RE_DESTE_ARTIGO = re.compile(
    r"\b(?:inciso\s+([IVXLCDM]+(?:-[A-Z]+)?)|§\s*(\d+(?:\s*[º°o])?(?:-[A-Z]+)?))\s+deste\s+artigo\b",
    re.IGNORECASE,
)
RE_PAR_DO_ART = re.compile(
    r"§\s*(\d+(?:\s*[º°o])?(?:-[A-Z]+)?)\s+do\s+art\.\s*(\d+(?:\.\d{3})*(?:\s*[º°o])?(?:-[A-Z]+)?)\b",
    re.IGNORECASE,
)
RE_INC_DO_ART = re.compile(
    r"\binciso\s+([IVXLCDM]+(?:-[A-Z]+)?)\s+do\s+art\.\s*(\d+(?:\.\d{3})*(?:\s*[º°o])?(?:-[A-Z]+)?)\b",
    re.IGNORECASE,
)
RE_ALINEA_INC_ART = re.compile(
    r"\bal[íi]nea\s+[\"']?([a-z](?:-[a-z0-9]+)?)[\"']?\s+do\s+inciso\s+([IVXLCDM]+(?:-[A-Z]+)?)\s+(?:do\s+art\.\s*(\d+(?:\.\d{3})*(?:\s*[º°o])?(?:-[A-Z]+)?)|(deste\s+artigo))",
    re.IGNORECASE,
)
RE_PAR_UNICO_DESTE = re.compile(
    r"\bpar[áa]grafo\s+[úu]nico\s+deste\s+artigo\b",
    re.IGNORECASE,
)
RE_ART_ANTERIOR = re.compile(
    r"\bartigo\s+(?:anterior|antecedente)\b",
    re.IGNORECASE,
)
RE_EXTERNAL_LAW = re.compile(
    r"\b(?:Lei\s+(?:Complementar\s+)?n[º°o]|(?:referida|mesma)\s+Lei(?:\s+Complementar)?|Decreto(?:-Lei)?\s+n[º°o]|Emenda\s+Constitucional\s+n[º°o]|C[óo]digo\s+(?:Civil\s+anterior|(?:de\s+)?(?!Civil\b))|Consolida[çc][ãa]o|Estatuto)\b",
    re.IGNORECASE,
)

RE_EDITORIAL_NOTE = re.compile(
    r"\(\s*(?:Vide|Reda[çc][ãa]o|Inclu[íi]d[oa]|Revogad[oa]|Vig[êe]ncia)[^)]*\)",
    re.IGNORECASE,
)

# Padrões plurais e intervalos
RE_ARTS_PLURAL = re.compile(
    r"\barts\.\s*(\d+(?:\.\d{3})*(?:\s*[º°o])?(?:-[A-Z]+)?(?:\s*,\s*\d+(?:\.\d{3})*(?:\s*[º°o])?(?:-[A-Z]+)?)*(?:\s*(?:e|ou|a)\s*\d+(?:\.\d{3})*(?:\s*[º°o])?(?:-[A-Z]+)?)+)",
    re.IGNORECASE,
)
RE_PARS_PLURAL_ART = re.compile(
    r"§§\s*(\d+(?:\s*[º°o])?(?:-[A-Z]+)?(?:\s*,\s*\d+(?:\s*[º°o])?(?:-[A-Z]+)?)*(?:\s*(?:e|ou|a)\s*\d+(?:\s*[º°o])?(?:-[A-Z]+)?)+)\s+do\s+art\.\s*(\d+(?:\.\d{3})*(?:\s*[º°o])?(?:-[A-Z]+)?)\b",
    re.IGNORECASE,
)
RE_PARS_PLURAL_DESTE = re.compile(
    r"§§\s*(\d+(?:\s*[º°o])?(?:-[A-Z]+)?(?:\s*,\s*\d+(?:\s*[º°o])?(?:-[A-Z]+)?)*(?:\s*(?:e|ou|a)\s*\d+(?:\s*[º°o])?(?:-[A-Z]+)?)+)\s+deste\s+artigo\b",
    re.IGNORECASE,
)
RE_INCS_PLURAL_ART = re.compile(
    r"\bincisos\s+([IVXLCDM]+(?:-[A-Z]+)?(?:\s*,\s*[IVXLCDM]+(?:-[A-Z]+)?)*(?:\s*(?:e|ou|a)\s*[IVXLCDM]+(?:-[A-Z]+)?)+)\s+do\s+art\.\s*(\d+(?:\.\d{3})*(?:\s*[º°o])?(?:-[A-Z]+)?)\b",
    re.IGNORECASE,
)
RE_INCS_PLURAL_DESTE = re.compile(
    r"\bincisos\s+([IVXLCDM]+(?:-[A-Z]+)?(?:\s*,\s*[IVXLCDM]+(?:-[A-Z]+)?)*(?:\s*(?:e|ou|a)\s*[IVXLCDM]+(?:-[A-Z]+)?)+)\s+deste\s+artigo\b",
    re.IGNORECASE,
)


def norm(raw: str) -> str:
    s = raw.strip().replace(".", "")
    return re.sub(r"\s*[º°o]+(?=-|$)", "", s).upper()


def expand_number_list(expr: str) -> list[str]:
    """Expande listas ('115, 116 e 116-A') e intervalos ('1º a 4º')."""
    m_range = re.fullmatch(r"\s*(\d+[º°o]?)\s+a\s+(\d+[º°o]?)\s*", expr, re.IGNORECASE)
    if m_range:
        a, b = int(norm(m_range.group(1))), int(norm(m_range.group(2)))
        if 0 < a < b and (b - a) <= 50:
            return [str(x) for x in range(a, b + 1)]
    parts = re.split(r"\s*(?:,|e|ou|a)\s*", expr.strip())
    return [norm(p) for p in parts if p.strip()]


def expand_roman_list(expr: str) -> list[str]:
    """Expande listas ('I, II e III') e intervalos ('I a IV') em algarismos romanos."""
    m_range = re.fullmatch(r"\s*([IVXLCDM]+)\s+a\s+([IVXLCDM]+)\s*", expr, re.IGNORECASE)
    if m_range:
        a = roman_to_int(m_range.group(1))
        b = roman_to_int(m_range.group(2))
        if a and b and a < b and (b - a) <= 50:
            return [int_to_roman(x) for x in range(a, b + 1)]
    parts = re.split(r"\s*(?:,|e|ou|a)\s*", expr.strip())
    return [p.strip().upper() for p in parts if p.strip()]


def guess_target_part(node: dict, after_text: str) -> str:
    cleaned = RE_EDITORIAL_NOTE.sub("", after_text)
    local = re.split(r"\b(?:ou|e|bem como)\b|;|,(?=\s*(?:no|na|nos|nas|art\.|§))", cleaned, maxsplit=1)[0].lower()
    if "constituição" in local:
        return "cf"
    if "ato das disposições constitucionais transitórias" in local or "adct" in local or "deste ato" in local:
        return "adct"
    if node["part"] == "adct":
        return "cf"
    return node["part"]


def record_target(
    findings: list[dict],
    index: dict[str, dict],
    node: dict,
    target_id: str,
    ctx: str,
    broken_cat: str,
    broken_msg: str,
    revoked_msg: str,
) -> None:
    if target_id not in index:
        findings.append({
            "category": broken_cat,
            "severity": "error",
            "node_id": node["id"],
            "target_id": target_id,
            "snippet": ctx.strip(),
            "detail": f"{broken_msg}: {target_id}",
        })
    elif index[target_id]["revoked"]:
        findings.append({
            "category": "reference_to_revoked",
            "severity": "warning",
            "node_id": node["id"],
            "target_id": target_id,
            "snippet": ctx.strip(),
            "detail": f"{revoked_msg}: {target_id}",
        })


def is_external_context(text: str, start: int, end: int) -> bool:
    ctx_before = RE_EDITORIAL_NOTE.sub("", text[max(0, start - 30):end])
    if RE_EXTERNAL_LAW.search(ctx_before):
        return True
    # Verifica na cláusula seguinte (até ponto-e-vírgula, fim de frase ou marcador interno)
    after_raw = RE_EDITORIAL_NOTE.sub("", text[end:min(len(text), end + 350)])
    clause = re.split(
        r";|(?<!\bart)(?<!\barts)(?<!\bn)\.\s|\bdeste\s+C[óo]digo\b|\bdesta\s+Lei\b|\bdesta\s+Consolida[çc][ãa]o\b|\bdeste\s+Ato\b",
        after_raw,
        maxsplit=1,
        flags=re.IGNORECASE,
    )[0]
    return bool(RE_EXTERNAL_LAW.search(clause))


def check_references(ast: dict, index: dict[str, dict]) -> list[dict]:
    findings: list[dict] = []
    art_order = [a["id"] for a in ast["artigos"]]
    art_pos = {aid: i for i, aid in enumerate(art_order)}

    def walk(node: dict, cur_art_id: str) -> None:
        if node["revoked"]:
            return
        text = node["text"]

        # 1. "§ X do art. Y"
        for m in RE_PAR_DO_ART.finditer(text):
            ctx = text[max(0, m.start() - 20):min(len(text), m.end() + 180)]
            after = text[m.end():min(len(text), m.end() + 70)]
            if is_external_context(text, m.start(), m.end()):
                continue
            part = guess_target_part(node, after)
            target_id = f"{part}:art.{norm(m.group(2))}:par.{norm(m.group(1))}"
            record_target(findings, index, node, target_id, ctx, "broken_reference", "Referência a parágrafo inexistente", "Referência a dispositivo revogado")

        # 2. "inciso X do art. Y"
        for m in RE_INC_DO_ART.finditer(text):
            ctx = text[max(0, m.start() - 20):min(len(text), m.end() + 80)]
            after = text[m.end():min(len(text), m.end() + 70)]
            if is_external_context(text, m.start(), m.end()):
                continue
            part = guess_target_part(node, after)
            target_id = f"{part}:art.{norm(m.group(2))}:inc.{m.group(1).upper()}"
            record_target(findings, index, node, target_id, ctx, "broken_reference", "Referência a inciso inexistente", "Referência a dispositivo revogado")

        # 3. "inciso X deste artigo" ou "§ X deste artigo"
        for m in RE_DESTE_ARTIGO.finditer(text):
            ctx = text[max(0, m.start() - 20):min(len(text), m.end() + 40)]
            if m.group(1):
                target_id = f"{cur_art_id}:inc.{m.group(1).upper()}"
            else:
                target_id = f"{cur_art_id}:par.{norm(m.group(2))}"
            record_target(findings, index, node, target_id, ctx, "broken_self_reference", "Autorreferência inexistente", "Autorreferência a dispositivo revogado")

        # 4. "art. X" simples
        for m in RE_ART_REF.finditer(text):
            if node["kind"] == "artigo" and m.start() == 0:
                continue
            ctx = text[max(0, m.start() - 30):min(len(text), m.end() + 180)]
            after = text[m.end():min(len(text), m.end() + 70)]
            if is_external_context(text, m.start(), m.end()):
                continue
            part = guess_target_part(node, after)
            target_id = f"{part}:art.{norm(m.group(1))}"
            record_target(findings, index, node, target_id, ctx, "broken_art_reference", "Referência a artigo inexistente", "Referência a artigo revogado")

        # 5. Remissões plurais e intervalos: "arts. X, Y e Z" / "arts. X a Y"
        for m in RE_ARTS_PLURAL.finditer(text):
            ctx = text[max(0, m.start() - 30):min(len(text), m.end() + 90)]
            after = text[m.end():min(len(text), m.end() + 70)]
            if is_external_context(text, m.start(), m.end()):
                continue
            local = re.split(r"\b(?:ou|e|bem como)\b|;", after, maxsplit=1)[0].lower()
            explicit_part = None
            if "constituição" in local:
                explicit_part = "cf"
            elif "ato das disposições constitucionais transitórias" in local or "adct" in local or "deste ato" in local:
                explicit_part = "adct"
            for art_num in expand_number_list(m.group(1)):
                if explicit_part:
                    target_id = f"{explicit_part}:art.{art_num}"
                elif node["part"] == "adct":
                    cf_id = f"cf:art.{art_num}"
                    adct_id = f"adct:art.{art_num}"
                    target_id = cf_id if (cf_id in index or adct_id not in index) else adct_id
                else:
                    target_id = f"{node['part']}:art.{art_num}"
                record_target(findings, index, node, target_id, ctx, "broken_plural_reference", "Referência plural/intervalo a artigo inexistente", "Referência plural/intervalo a artigo revogado")

        # 6. "§§ X, Y e Z do art. W" e "§§ X e Y deste artigo"
        for m in RE_PARS_PLURAL_ART.finditer(text):
            ctx = text[max(0, m.start() - 20):min(len(text), m.end() + 180)]
            after = text[m.end():min(len(text), m.end() + 70)]
            if is_external_context(text, m.start(), m.end()):
                continue
            part = guess_target_part(node, after)
            art_num = norm(m.group(2))
            for par_num in expand_number_list(m.group(1)):
                target_id = f"{part}:art.{art_num}:par.{par_num}"
                record_target(findings, index, node, target_id, ctx, "broken_plural_reference", "Referência plural a parágrafo inexistente", "Referência plural a parágrafo revogado")

        for m in RE_PARS_PLURAL_DESTE.finditer(text):
            ctx = text[max(0, m.start() - 20):min(len(text), m.end() + 40)]
            for par_num in expand_number_list(m.group(1)):
                target_id = f"{cur_art_id}:par.{par_num}"
                record_target(findings, index, node, target_id, ctx, "broken_plural_reference", "Autorreferência plural a parágrafo inexistente", "Autorreferência plural a parágrafo revogado")

        # 7. "incisos I, II e III do art. W" e "incisos I e II deste artigo"
        for m in RE_INCS_PLURAL_ART.finditer(text):
            ctx = text[max(0, m.start() - 20):min(len(text), m.end() + 80)]
            after = text[m.end():min(len(text), m.end() + 70)]
            if is_external_context(text, m.start(), m.end()):
                continue
            part = guess_target_part(node, after)
            art_num = norm(m.group(2))
            for inc_num in expand_roman_list(m.group(1)):
                target_id = f"{part}:art.{art_num}:inc.{inc_num}"
                record_target(findings, index, node, target_id, ctx, "broken_plural_reference", "Referência plural a inciso inexistente", "Referência plural a inciso revogado")

        for m in RE_INCS_PLURAL_DESTE.finditer(text):
            ctx = text[max(0, m.start() - 20):min(len(text), m.end() + 40)]
            for inc_num in expand_roman_list(m.group(1)):
                target_id = f"{cur_art_id}:inc.{inc_num}"
                record_target(findings, index, node, target_id, ctx, "broken_plural_reference", "Autorreferência plural a inciso inexistente", "Autorreferência plural a inciso revogado")

        # 8. "alínea 'a' do inciso II do art. X" ou "deste artigo"
        for m in RE_ALINEA_INC_ART.finditer(text):
            ctx = text[max(0, m.start() - 20):min(len(text), m.end() + 140)]
            if is_external_context(text, m.start(), m.end()):
                continue
            ali = m.group(1).lower()
            inc = m.group(2).upper()
            if m.group(4):  # deste artigo
                base_art = cur_art_id
            else:
                after = text[m.end():min(len(text), m.end() + 70)]
                part = guess_target_part(node, after)
                base_art = f"{part}:art.{norm(m.group(3))}"
            cand_caput = f"{base_art}:inc.{inc}:ali.{ali}"
            if cand_caput in index:
                if index[cand_caput]["revoked"]:
                    record_target(findings, index, node, cand_caput, ctx, "broken_alinea_reference", "Referência a alínea inexistente", "Referência a alínea revogada")
            else:
                prefix = f"{base_art}:par."
                suffix = f":inc.{inc}:ali.{ali}"
                matches = [k for k in index if k.startswith(prefix) and k.endswith(suffix)]
                if not matches:
                    record_target(findings, index, node, cand_caput, ctx, "broken_alinea_reference", "Referência a alínea inexistente", "Referência a alínea revogada")
                elif all(index[m_id]["revoked"] for m_id in matches):
                    record_target(findings, index, node, matches[0], ctx, "broken_alinea_reference", "Referência a alínea inexistente", "Referência a alínea revogada")

        # 9. "parágrafo único deste artigo"
        for m in RE_PAR_UNICO_DESTE.finditer(text):
            ctx = text[max(0, m.start() - 20):min(len(text), m.end() + 40)]
            target_id = f"{cur_art_id}:par.unico"
            record_target(findings, index, node, target_id, ctx, "broken_self_reference", "Autorreferência a parágrafo único inexistente", "Autorreferência a parágrafo único revogado")

        # 10. "artigo anterior" / "artigo antecedente"
        for m in RE_ART_ANTERIOR.finditer(text):
            ctx = text[max(0, m.start() - 20):min(len(text), m.end() + 40)]
            pos = art_pos.get(cur_art_id, 0)
            if pos == 0:
                findings.append({
                    "category": "broken_relative_reference",
                    "severity": "error",
                    "node_id": node["id"],
                    "target_id": "(inexistente)",
                    "snippet": ctx.strip(),
                    "detail": "Referência a 'artigo anterior' no primeiro artigo do diploma",
                })
            else:
                prev_id = art_order[pos - 1]
                if index[prev_id]["revoked"]:
                    findings.append({
                        "category": "reference_to_revoked",
                        "severity": "warning",
                        "node_id": node["id"],
                        "target_id": prev_id,
                        "snippet": ctx.strip(),
                        "detail": f"Referência relativa ('artigo anterior') aponta para artigo revogado: {prev_id}",
                    })

        for ch in node["children"]:
            walk(ch, cur_art_id)

    for art in ast["artigos"]:
        walk(art, art["id"])

    return findings


RE_OBSOLETE_CURRENCY = re.compile(
    r"\b(cruzados?(?:\s+novos?)?|cruzeiros?(?:\s+reais)?|BTN|OTN|MVR|URV|sal[áa]rio\s+de\s+refer[êe]ncia)\b",
    re.IGNORECASE,
)
RE_OBSOLETE_INSTITUTION = re.compile(
    r"\b(INPS|IAPAS|BNH|SUNAB|DASP|LBA|FUNABEM|Juntas?\s+de\s+Concilia[çc][ãa]o\s+e\s+Julgamento|Ju[íi]z(?:es)?\s+Classistas?|Delegacia\s+Regional\s+do\s+Trabalho)\b",
    re.IGNORECASE,
)


def check_obsolescence(ast: dict) -> list[dict]:
    findings: list[dict] = []

    def walk(node: dict) -> None:
        if node["revoked"]:
            return
        m = RE_OBSOLETE_CURRENCY.search(node["text"])
        if m:
            findings.append({
                "category": "obsolete_currency_or_index",
                "severity": "info",
                "node_id": node["id"],
                "detail": f"Menção a moeda/indexador extinto ({m.group(0)}) em dispositivo vigente",
                "snippet": node["text"][:160],
            })
        m2 = RE_OBSOLETE_INSTITUTION.search(node["text"])
        if m2:
            findings.append({
                "category": "obsolete_institution",
                "severity": "info",
                "node_id": node["id"],
                "detail": f"Menção a órgão/estrutura extinta ou transformada ({m2.group(0)}) em dispositivo vigente",
                "snippet": node["text"][:160],
            })
        for ch in node["children"]:
            walk(ch)

    for art in ast["artigos"]:
        walk(art)

    return findings


REVOKED_EXTERNAL_LAWS = [
    (re.compile(r"\bLei\s+n[º°o]\s*3\.071\b|\bC[óo]digo\s+Civil\s+(?:de\s+1916|anterior)\b", re.IGNORECASE), "Lei nº 3.071/1916 (CC/1916, revogada pela Lei nº 10.406/2002)"),
    (re.compile(r"\bLei\s+n[º°o]\s*5\.869\b|\bC[óo]digo\s+de\s+Processo\s+Civil\s+de\s+1973\b", re.IGNORECASE), "Lei nº 5.869/1973 (CPC/1973, revogada pela Lei nº 13.105/2015)"),
    (re.compile(r"\bLei\s+n[º°o]\s*8\.666\b", re.IGNORECASE), "Lei nº 8.666/1993 (revogada pela Lei nº 14.133/2021)"),
    (re.compile(r"\bLei\s+n[º°o]\s*10\.520\b", re.IGNORECASE), "Lei nº 10.520/2002 (revogada pela Lei nº 14.133/2021)"),
    (re.compile(r"\bDecreto-Lei\s+n[º°o]\s*7\.661\b", re.IGNORECASE), "Decreto-Lei nº 7.661/1945 (revogado pela Lei nº 11.101/2005)"),
    (re.compile(r"\bLei\s+n[º°o]\s*6\.649\b", re.IGNORECASE), "Lei nº 6.649/1979 (revogada pela Lei nº 8.245/1991)"),
    (re.compile(r"\bLei\s+n[º°o]\s*8\.884\b", re.IGNORECASE), "Lei nº 8.884/1994 (revogada pela Lei nº 12.529/2011)"),
]


def check_external_revoked_laws(ast: dict) -> list[dict]:
    findings: list[dict] = []

    def walk(node: dict) -> None:
        if node["revoked"]:
            return
        text = node["text"]
        # Ignora cláusulas que apenas revogam expressamente a lei ou regras de transição explícitas
        if not re.search(r"\bRevogam-se\b", text, re.IGNORECASE):
            for pat, desc in REVOKED_EXTERNAL_LAWS:
                if pat.search(text):
                    findings.append({
                        "category": "external_revoked_law",
                        "severity": "warning",
                        "node_id": node["id"],
                        "target_id": desc,
                        "detail": f"Menção a diploma federal já revogado: {desc}",
                        "snippet": text[:160],
                    })
        for ch in node["children"]:
            walk(ch)

    for art in ast["artigos"]:
        walk(art)

    return findings


def main() -> None:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default="data/cf88_ast.json")
    ap.add_argument("--output", default="data/cf88_findings.json")
    args = ap.parse_args()

    ast = json.loads(Path(args.input).read_text(encoding="utf-8"))
    index, duplicates = build_index(ast)

    # Carrega CF/88 como índice auxiliar para validar remissões "da Constituição Federal"
    cf_path = Path("data/cf88_ast.json")
    if Path(args.input).resolve() != cf_path.resolve() and cf_path.exists():
        cf_ast = json.loads(cf_path.read_text(encoding="utf-8"))
        cf_index, _ = build_index(cf_ast)
        for k, v in cf_index.items():
            index.setdefault(k, v)

    dup_findings = [
        {
            "category": "duplicate_id",
            "severity": "error",
            "node_id": d,
            "detail": f"ID duplicado na AST: {d}",
        }
        for d in duplicates
    ]
    num_findings = check_numbering(ast)
    ref_findings = check_references(ast, index)
    obs_findings = check_obsolescence(ast)
    ext_findings = check_external_revoked_laws(ast)

    all_findings = dup_findings + num_findings + ref_findings + obs_findings + ext_findings
    out_path = Path(args.output)
    out_path.write_text(json.dumps(all_findings, ensure_ascii=False, indent=2), encoding="utf-8")

    counts = Counter(f["category"] for f in all_findings)
    print(f"Total de achados: {len(all_findings)}")
    for cat, cnt in counts.most_common():
        print(f"  {cat}: {cnt}")


if __name__ == "__main__":
    main()
