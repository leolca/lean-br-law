# Revisão metodológica local — E2-R1

Base imutável: b1aead7f1c5b11a6771633b7bd566ec4da7ba613 (main). Branch local revision/ril-methodology. Não há alteração de data/, paper/ ou modelos substantivos Lean. A pasta revision_outputs/ é derivada e ignorada pelo Git. Esta revisão não executa V01–V05.

## Reproduzir
Ambiente aferido: Python 3.12.16, dependências exatas de requirements-revision.txt, Lean 4.36.0 Linux x86_64 conforme lean/lean-toolchain. Em clone isolado:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-revision.txt
PYTHONHASHSEED=1 python src/reproduce_revision.py
PYTHONHASHSEED=7 python src/reproduce_revision.py --output /tmp/lean-br-law-r1-second
diff -qr revision_outputs /tmp/lean-br-law-r1-second
python -m unittest discover -s tests -v
cmp revision_outputs/Catalogo.lean lean/Cf88/Catalogo.lean
(cd lean && lake build)
```

O programa bloqueia gravação dos novos resultados em data/. Nunca reexecute download dos diplomas para esta reprodução. Para conferir axiomas, em lean/ execute `lake env lean /caminho/E2-R1/04_Evidencias/scripts/A06_Inspecao.lean`. O arquivo de inspeção é o mesmo da E2; não é experimento novo.

## Contrato dos resultados
- AST schema_version=2: logical_id/id permanecem nomes nominais locais; occurrence_id inclui bloco documental do HTML fixado pelo SHA-256; não é URN persistente em atualizações. parent/root_occurrence_id referenciam a ocorrência estrutural.
- documentary_blocks: textos citados e tachados arquivados com bloco, escopo, contexto quando disponível, marca e texto; não são contados como dispositivos nativos. Transcrições em atos modificadores não são automaticamente atribuídas ao diploma alterado. HTML integral preservado.
- resolved/marked/missing/ambiguous: resultados computacionais sobre candidatos; marked é marca editorial, não vigência. Sem seleção arbitrária quando há mais de um candidato. Journal de remissões contém chamadas do resolvedor (não número de remissões jurídicas únicas).
- graph_journals: arestas deduplicadas por par de ocorrências de artigos, sem autoaresta ou destino ambíguo; análise interna, externa apenas heurística. Caminho máximo contado no DAG de componentes fortemente conexas (SCC), não no grafo original; SCC não é ciclo simples.
- deep_checks_summary separa regex bruto de texto com notas editoriais parentéticas reconhecidas removidas, preservando offsets. Contagens de dispositivos com padrão não equivalem a número de ocorrências regex. Prazos são matches lexicais, sem juízo de eficácia.
- Catálogo Lean é projeção de metadados e SHA da AST constitucional, não tradução de regras jurídicas. Modelos permanecem independentes e com as ressalvas E2.
- Scripts legados sample_recall.py e ec103_dominance.py e dados históricos permanecem para rastreabilidade; não foram executados nesta etapa; não aplicar ao schema 2 sem revisão prospectiva. Não comparar diretamente números com saídas antigas sem comparar escopo e unidade.
