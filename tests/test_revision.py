"""Regression and unit checks, NOT experimental benchmark V01–V05."""
import hashlib, json, os, re, sys, unittest
from collections import Counter
from pathlib import Path
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from parser import extract_blocks, parse_planalto_html
from linter import (build_index, resolve_target, reference_targets, strip_editorial_notes,
                    editorial_spans, lint, occurrence_id)
from deep_checks import (build_citation_graph, tarjan_sccs, condensation_longest_path,
                         DIPLOMAS, deadline_counts)
from graph_analysis import analyze_diploma

OUT=Path(os.environ.get("REVISION_OUTPUT",ROOT/"revision_outputs"))
def get(n):return json.loads((OUT/n).read_text())
def flatten(a):
    def walk(n):
        yield n
        for c in n["children"]:yield from walk(c)
    return [x for a0 in a["artigos"] for x in walk(a0)]

def raw_blocks(n):
    p=ROOT/"data"/f"{n}_raw.html"
    html=re.sub(r"</?(?:html|body)\b[^>]*>","",p.read_bytes().decode("cp1252",errors="replace"),flags=re.I)
    return extract_blocks(BeautifulSoup(html,"lxml"))

class TestRevision(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.asts={n:get(f"{n}_ast.json") for n in DIPLOMAS}
        cls.rows={n:{x["line_index"]:x for x in flatten(a)} for n,a in cls.asts.items()}
        cls.summary={x["diploma"]:x for x in get("revision_summary.json")}
        cls.deep=get("deep_checks_summary.json")
    def test_01_all_native_occurrences_unique(self):
        for n,a in self.asts.items():
            with self.subTest(n=n):
                ns=flatten(a);ids=[x["occurrence_id"] for x in ns]
                self.assertEqual(len(ids),len(set(ids)))
                self.assertEqual(len(ids),self.summary[n]["native_records"])
                self.assertEqual(a["source_sha256"],hashlib.sha256((ROOT/"data"/f"{n}_raw.html").read_bytes()).hexdigest())
    def test_02_parent_occurrence_integrity(self):
        def walk(n, parent, root, marked):
            self.assertEqual(n["parent_occurrence_id"],parent)
            self.assertEqual(n["root_occurrence_id"],root)
            self.assertEqual(n["ancestor_marked"],marked)
            self.assertEqual(n["logical_id"],n["id"])
            for c in n["children"]:
                walk(c,n["occurrence_id"],root,marked or n["revoked"])
        for a in self.asts.values():
            for art in a["artigos"]:walk(art,None,art["occurrence_id"],False)
    def test_03_all_baseline_occurrences_retained_native_or_archive(self):
        for n,a in self.asts.items():
            old=json.loads((ROOT/"data"/f"{n}_ast.json").read_text())
            archive={x["line_index"]:x for x in a["documentary_blocks"]}
            native=self.rows[n]
            self.assertFalse(set(archive)&set(native))
            for x in flatten(old):
                b=x["line_index"]
                self.assertIn(b,native.keys()|archive.keys(),(n,b,x["id"]))
                self.assertEqual(x["text"],(native.get(b) or archive[b])["text"],(n,b))
    def test_04_struck_blocks_preserved_and_not_active(self):
        for n,a in self.asts.items():
            b=raw_blocks(n); struck={i:t for i,(t,s) in enumerate(b) if s}
            archived={x["line_index"]:x["text"] for x in a["documentary_blocks"] if x["struck"]}
            self.assertEqual(struck,archived,n)
            self.assertFalse(set(struck)&set(self.rows[n]),n)
    def test_05_quote_scope_integrity(self):
        for n,expected in {"ec103":17,"lc214":87}.items():
            a=self.asts[n]
            qs=[x for x in a["documentary_blocks"] if x["scope"]=="quoted_fragment"]
            self.assertEqual(len(set(x["quote_scope"] for x in qs)),expected)
            self.assertFalse(a["quote_anomalies"])
            self.assertTrue(all(x["container_logical_id"] and x["quote_scope"] for x in qs))
            for x in qs:
                self.assertNotIn(x["line_index"],self.rows[n])
        outside=[x for x in self.asts["lc214"]["documentary_blocks"] if x["scope"]=="quoted_outside_structural_scope"]
        self.assertEqual({x["quote_scope"] for x in outside},{"lc214:quote:b10780"})
        self.assertEqual([x["line_index"] for x in outside],list(range(10780,10786)))
        self.assertTrue(all(x["container_logical_id"] is None for x in outside))
    def test_06_clt_recovered_headings_and_children(self):
        a=self.asts["clt1943"];self.assertEqual(len(a["heading_repairs"]),18)
        for block,expected in {598:"art.188",605:"art.189",606:"art.190",607:"art.190:par.unico",
                623:"art.195",628:"art.197",629:"art.197:par.unico",632:"art.198",
                633:"art.198:par.unico",1923:"art.571",1924:"art.572",1925:"art.572:par.unico"}.items():
            self.assertEqual(self.rows["clt1943"][block]["id"],"clt1943:"+expected)
        archived={x["line_index"]:x for x in a["documentary_blocks"]}
        self.assertEqual(archived[258]["historical_candidate_logical_id"],"clt1943:art.73:par.4")
        self.assertEqual(self.rows["clt1943"][259]["id"],"clt1943:art.73:par.4")
    def test_07_clt_relative_article_corrected(self):
        journal=get("clt1943_resolutions.json")
        check=[x for x in journal if x["source_block"]==1925 and "art.571" in x["target_id"]]
        self.assertTrue(check);self.assertTrue(all(x["resolution"]["status"]=="resolved" for x in check))
    def test_08_four_lc214_prior_ambiguities_not_selected(self):
        fs=get("lc214_findings.json")
        for line,blocks in [(2441,[802,803]),(4494,[4492,4493]),(4519,[4494,4499]),(5191,[901,902])]:
            rows=[x for x in fs if x["category"]=="ambiguous_reference" and x["source_block"]==line]
            self.assertTrue(any(sorted(y["line_index"] for y in x["resolution"]["candidates"])==blocks for x in rows))
            self.assertFalse(any(x["category"]=="reference_to_revoked" and x["source_block"]==line and x["resolution"]["status"]=="ambiguous" for x in fs))
    def test_09_lei8213_versions_not_deleted(self):
        index,_=build_index(self.asts["lei8213"])
        result=resolve_target(index,"lei8213:art.122")
        self.assertEqual(result["status"],"ambiguous")
        self.assertEqual(len(result["candidates"]),2)
        self.assertEqual({x["marked"] for x in result["candidates"]},{True,False})
    def test_10_adct_ambiguity_unqualified_explicit(self):
        idx,_=build_index(self.asts["cf88"])
        n={"part":"adct"}
        result=resolve_target(idx,reference_targets(n,"", "art.16"))
        self.assertEqual(result["status"],"ambiguous")
        self.assertEqual(resolve_target(idx,reference_targets(n," da Constituição Federal", "art.16"))["status"],"resolved")
        self.assertEqual(resolve_target(idx,reference_targets(n," do ADCT", "art.16"))["status"],"resolved")
    def test_11_missing_and_ancestor_mark(self):
        self.assertEqual(resolve_target({},"absent")["status"],"missing")
        item={"id":"x", "occurrence_id":"x@b1","line_index":1,"revoked":False,"ancestor_marked":True}
        self.assertEqual(resolve_target({"x":[item]},"x")["status"],"marked")
    def test_12_no_last_wins_order(self):
        index,_=build_index(self.asts["lc214"])
        targets=["lc214:art.57:par.4"]
        a=resolve_target(index,targets)
        b=resolve_target({**index,targets[0]:list(reversed(index[targets[0]]))},targets)
        self.assertEqual(a,b);self.assertEqual(a["status"],"ambiguous")
    def test_13_linter_requires_revised_schema(self):
        with self.assertRaises(ValueError):lint({"artigos":[]})
    def test_14_catalogue_complete_projection(self):
        f=OUT/"Catalogo.lean"; text=f.read_text()
        pat=re.compile(r'\{ id := "([^"]+)", occurrenceId := "([^"]+)", parentOccurrenceId := "([^"]*)", parte := Parte\.(\w+), tipo := TipoDispositivo\.(\w+), revogado := (true|false), ancestorMarked := (true|false), linhaHtml := (\d+) \}')
        actual=pat.findall(text)
        expected=[(x["id"],x["occurrence_id"],x["parent_occurrence_id"] or "",x["part"],x["kind"],str(x["revoked"]).lower(),str(x["ancestor_marked"]).lower(),str(x["line_index"])) for x in flatten(self.asts["cf88"])]
        self.assertEqual(actual,expected)
        self.assertEqual(len(expected),3436)
        self.assertIn('"' + hashlib.sha256((OUT/"cf88_ast.json").read_bytes()).hexdigest() + '"',text)
        for l in ("adct:art.77:inc.I:ali.a","adct:art.77:inc.I:ali.b"):self.assertTrue(any(x[0]==l for x in actual))
    def test_15_condensation_unit_case(self):
        nodes=set("abcdefg");edges={("a","b"),("b","c"),("c","b"),("c","d"),("d","e"),("f","g")}
        adj={n:sorted(b for a,b in edges if a==n) for n in nodes}
        result=condensation_longest_path(nodes,edges,tarjan_sccs(nodes,adj))
        self.assertEqual(result["max_dag_chain_hops"],3)
        self.assertEqual(result["max_dag_chain_path"],[["a"],["b","c"],["d"],["e"]])
    def test_16_graph_journals_valid_edges_and_maxpath(self):
        for n,a in self.asts.items():
            g=self.deep["graph_deep"][n];j=get(f"graph_journals/{n}_graph.json")
            vertices,ids,edges=build_citation_graph(a)
            self.assertEqual(set(map(tuple,j["edges"])),edges)
            self.assertEqual(g["arestas"],len(edges))
            self.assertTrue(all(s in ids and t in ids and s!=t for s,t in edges))
            self.assertTrue(all(x.get("edge_target") is None for x in j["checks"] if x["status"]=="ambiguous"))
            path=g["max_dag_chain_path"]
            self.assertEqual(g["max_dag_chain_hops"],max(0,len(path)-1))
            sets=list(map(set,path))
            self.assertEqual(sum(map(len,sets)),len(set().union(*sets)))
            self.assertTrue(all(any(s in A and t in B for s,t in edges) for A,B in zip(sets,sets[1:])))
    def test_17_graph_shared_constructor(self):
        for n in ("cf88","cc2002","cp1940","clt1943"):
            a=analyze_diploma(n,OUT/f"{n}_ast.json")
            self.assertEqual(a["arestas_unicas"],self.deep["graph_deep"][n]["arestas"])
    def test_18_editorial_filter_balanced_and_offsets(self):
        txt="A (Vide Lei Complementar nº 1 (NR)) B (prazo 3 dias) C"
        cleaned=strip_editorial_notes(txt)
        self.assertEqual(len(txt),len(cleaned))
        self.assertNotIn("Lei Complementar",cleaned)
        self.assertIn("(prazo 3 dias)",cleaned)
        self.assertEqual(len(editorial_spans(txt)),1)
        self.assertEqual(strip_editorial_notes("X (Vide Lei sem fechamento"),"X (Vide Lei sem fechamento")
    def test_19_apendix_units_coherent(self):
        for n,x in self.deep["lc_reservation"].items():
            self.assertLessEqual(x["mentions_count"],x["match_count"])
            self.assertLessEqual(x["mentions_count"],x["raw_mentions_count"])
            self.assertLessEqual(x["match_count"],x["raw_match_count"])
        self.assertEqual(sum(self.deep["lc_reservation"][n]["mentions_count"] for n in ["cf88","cc2002","cp1940","clt1943"]),138)
    def test_20_preserved_lexical_counts_clt(self):
        fs=get("clt1943_findings.json");c=Counter(x["category"] for x in fs)
        self.assertEqual(c["obsolete_currency_or_index"],20)
        self.assertEqual(c["obsolete_institution"],39)
    def test_21_output_source_trace(self):
        for n,a in self.asts.items():
            ids={x["occurrence_id"] for x in flatten(a)}
            fs=get(f"{n}_findings.json");jr=get(f"{n}_resolutions.json")
            self.assertTrue(all(x["source_occurrence_id"] in ids for x in fs+jr),n)
    def test_22_no_legal_models_altered_as_part_of_branch(self):
        # exact hashes relative to authorized baseline checked by governance script;
        # here ensure existing scripts/outputs not generated as V04/V05.
        self.assertFalse((OUT/"ec103_dominance.json").exists())
        self.assertFalse((OUT/"recall_sample_300.json").exists())

if __name__=="__main__":unittest.main()
