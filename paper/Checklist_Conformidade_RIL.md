# E4 — Checklist de conformidade editorial preliminar

**Consulta:** 18/12/2026. **Linha de base:** pacote E3-C (SHA-256 d806bc3707e54dfc4a5a96913c253c72bedbb58a5983c82ed4517099eca9ce71), manuscrito Markdown e Word correspondente. Minicurrículos recuperados das quatro notas do Word oficial no commit 78de3bb849f3afae9f808c00a1ad428a3e10c05c.

**Fontes:** [Orientações editoriais da RIL](https://www12.senado.leg.br/ril/como-publicar), §§ 2.1–2.8, 3–5; [modelo oficial de artigo (PDF)](https://www12.senado.leg.br/ril/como-publicar/modelo_de_artigo.pdf), pp. 1–8. O modelo público é uma orientação em PDF, não um template DOCX. A RIL recebe o artigo em DOCX e retira informações autorais antes da avaliação duplo-cega.

| Critério | Situação | Verificação |
|---|---|---|
| Tipo de arquivo (§ 2.7) | OK | DOCX editável; PDF correspondente para circulação interna. |
| A4, 2 cm de margens | OK | Configuração verificada nos dois Word. |
| Times New Roman 12, entrelinhas 1,5 | OK no Word; reconferir em ambiente final | Fonte declarada, inclusive nas tabelas e legendas; corpo sem espaçamento extra entre parágrafos, recuo de 1,25 cm. Referências em espaço simples, notas de currículo em 10 pt. PDF renderizado com Liberation Serif por indisponibilidade local de Times New Roman; conferir com essa fonte instalada no Word. |
| Numeração de páginas | OK | Todas numeradas, incluindo resumos e referências. |
| Extensão (§ 2.7) | OK, no limite | Identificado e anonimizado: 33 páginas cada, 30 computáveis (pp. 1–30) e 3 exclusivamente de referências (pp. 31–33). Contagem conservadora inclui os dois apêndices. |
| Título português e inglês (§ 2.8.1) | OK | 15 palavras em cada idioma, subtítulo e caixa de frase, preservados. |
| Resumo e abstract (§ 2.8.2) | OK | 112 e 107 palavras (separação por espaços); ambos informativos, idênticos à E3-C. |
| Palavras-chave e keywords (§ 2.8.3) | OK | Cinco em cada idioma, separadas por ponto e vírgula e com ponto final. |
| Minicurrículos (§ 2.8.4) | Parcial | Quatro notas nativas recuperadas da versão pública; titulação informada como doutorado. Confirmar atualidade, vínculos, contatos e financiamento. |
| Seções e subseções (§ 2.8.5) | OK na forma | 1–7 e subseções numeradas; 8 Referências conforme exemplo do modelo; dois apêndices identificados por letras, antes da lista de referências. Objetivos e perguntas preservados. |
| Citações (§ 2.8.5.5, NBR 10520) | Padronização preliminar | Autor-data; caixa de frase nas chamadas de autoria; sigla OASIS mantida; notas de currículo não usadas para referência. Conferência bibliográfica e de citações literais definitiva pendente. |
| Referências (§ 2.8.6, NBR 6023) | Parcial | 26 registros, ordenados por autoria, alinhados à esquerda, espaço simples e intervalo entre entradas; itálicos mantidos. Autocitação mascarada só na versão cega. Doze referências com URL não apresentam data exata de acesso; lacunas não preenchidas por inferência. |
| Figuras (§ 2.8.5.6) | OK | Três diagramas, não gráficos estatísticos. Cinza verificado; SVG editável, PDF vetorial, PNG de 2.840 px de largura (424 ppi ou mais a 17 cm). Inserção de 15,95–16,63 cm no Word; requisitos de bitmap atendidos. Não há gráficos estatísticos sujeitos ao máximo de 10 cm. |
| Tabelas (§ 2.8.5.6) | OK | Seis tabelas nativas, também em seis arquivos Word separados; títulos, fontes, cabeçalhos repetidos. Tabela do Apêndice B recebeu título e número 6. Todas as células conferidas contra E3-C. |
| Avaliação sem autoria (§ 2.8.5.2) | Parcial | Versão cega sem nomes, currículos, e-mails, link próprio, hashes e branch do projeto; autocitação neutralizada e metadados pessoais removidos. Verificação textual, XML, links e PDF sem identificadores diretos. A publicação prévia permite potencial reidentificação pelo conteúdo. |
| Ineditismo, titulação, termo e cadastro (§§ 2.1, 2.4–2.6) | Pendente | Não se preencheram nem assinaram formulários. Publicidade prévia exige deliberação editorial. |
| Ética, IA e submissão (§§ 3 e 5) | Pendente | Não foi identificada cláusula específica de IA nas orientações consultadas. Confirmar política e declaração antes de enviar; não declarar ineditismo sem deliberação. |

## Integridade e extensão

Conservados oito diplomas, cinco eixos de estudos de caso, três figuras, seis tabelas, dois apêndices, 26 referências e ambos os resumos. As alterações são tipográficas, de caixa das citações, rotulagem de tabela, numeração do título de referências, inserção de currículos documentados e supressão reversível de identificadores na versão cega. Nenhum novo resultado produzido.

**Redução:** não é necessária pela contagem obtida. Como não há folga, recomenda-se avaliar, na revisão científica, margem de 1–2 páginas por eliminação de redundâncias entre introdução, discussão e conclusão e compactação de descrições repetidas de implementação, sem suprimir casos, dados ou apêndices. Nenhuma redução foi aplicada. Confirmar paginação em MS Word com Times New Roman instalada depois das alterações dos coautores.

**Circulação:** usar o Word da pasta 01_Identificado. Para revisão cega, enviar apenas os arquivos de 02_Anonimizado e, se necessários, elementos gráficos/tabelas não identificadores; nunca o ZIP inteiro, que contém autoria e fontes identificadas.
