# lean-br-law

Análise formal e *linting* estrutural da legislação federal brasileira em duas camadas:
- **Camada A (Python):** *parser* estrutural para AST canônica (aderente à LC nº 95/1998) e *linter* determinístico de numeração, remissões (simples, plurais, intervalos, alíneas e relativas) e obsolescência.
- **Camada B (Lean 4.36.0):** formalização seletiva de regras constitucionais, previdenciárias e tributárias.

## Estrutura do Repositório

- `src/`: scripts de ingestão, *linting*, análise de grafo, dominância da EC 103/2019 e amostragem de *recall*.
- `lean/`: projeto Lean 4 (`Cf88.ProcessoLegislativo`, `Cf88.Catalogo`, `Cf88.Competencias`, `Cf88.AdctTransicao`, `Cf88.PrazosPenas`, `Cf88.CivilPenal`, `Cf88.PrevidenciaEC103`, `Cf88.TributarioLC214`).
- `data/`: *snapshots* HTML do Planalto (coleta em 09/12/2026 e 16/12/2026), ASTs em JSON, achados (`all_findings.csv`), resumo do grafo (`graph_summary.json`) e amostra de *recall* (`recall_sample_100.json`).
- `paper/`: relatório técnico ([relatorio.tex](paper/relatorio.tex) / [relatorio.pdf](paper/relatorio.pdf)) e versão para revista jurídica ([artigo_direito.tex](paper/artigo_direito.tex) / [artigo_direito.pdf](paper/artigo_direito.pdf)).

## Reproduzindo

```bash
# Camada A (exemplo CF/88)
python3 src/parser.py --input data/cf88_raw.html --output data/cf88_ast.json --part cf --cf88
python3 src/linter.py --input data/cf88_ast.json --output data/cf88_findings.json

# Camada B (Lean 4)
cd lean && lake build
```

## Autores

Antonio Evangelista de Freitas, João Pedro Hallack Sansão, Leonardo Carneiro Araujo e Michel Carlo Rodrigues Leles.
