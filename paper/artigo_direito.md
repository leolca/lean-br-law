# Análise computacional da legislação brasileira e verificação formal de modelos normativos: evidências e limites jurídicos

**Computational analysis of Brazilian legislation and formal verification of normative models: evidence and legal limits**

Antonio Evangelista de Freitas[^1]; João Pedro Hallack Sansão[^2]; Leonardo Carneiro Araujo[^3]; Michel Carlo Rodrigues Leles[^4]

## Resumo

Textos legislativos compilados acumulam remissões e redações anteriores, dificultando a revisão de sua estrutura e de regras quantitativas. Investiga-se como procedimentos computacionais podem apoiar a técnica legislativa sem substituir a interpretação jurídica. Distinguem-se integridade documental, correção representacional, verificação matemática e correspondência jurídica. A extração e triagem determinísticas de oito diplomas federais produziram 17.740 ocorrências documentais nativas, 365 registros de achados e 23 consultas de remissão ambíguas. Uma abordagem complementar demonstra, em Lean 4, propriedades condicionais de modelos de quóruns, prescrição, sucessão, previdência e transição tributária. Divergências previdenciárias ilustram a diferença entre prova matemática e adequação normativa. Os resultados sustentam uma triagem rastreável, não estimativas de acurácia ou conclusões automatizadas sobre validade jurídica.

**Palavras-chave:** técnica legislativa; informática jurídica; remissões legislativas; verificação formal; representação normativa.

## Abstract

Compiled legislation accumulates cross-references and previous wordings, complicating structural review and the analysis of quantitative rules. This study examines how computational procedures can support legislative drafting without replacing legal interpretation. It distinguishes documentary integrity, representational correctness, mathematical verification and legal correspondence. Deterministic extraction and screening of eight federal instruments yielded 17,740 native document occurrences, 365 finding records and 23 ambiguous reference queries. A complementary approach proves conditional properties of selected voting, limitation, inheritance, pension and tax transition models in Lean 4. Divergent pension formalizations illustrate the distinction between mathematical proof and normative adequacy. The results support traceable screening, not accuracy estimates or automated conclusions about legal validity.

**Keywords:** legislative drafting; legal informatics; legislative cross-references; formal verification; normative representation.

# 1 Introdução

A técnica legislativa não se limita à redação de novos atos. A manutenção de um ordenamento composto por diplomas de diferentes épocas requer identificar dispositivos, acompanhar alterações, reconhecer relações entre textos e examinar as condições nas quais as regras produzem efeitos. Uma remissão aparentemente incompleta pode ser um erro de edição, a referência histórica a uma redação anterior, uma relação ainda juridicamente relevante ou apenas uma falha da ferramenta que tenta localizá-la. De modo semelhante, uma regra que contém limiares numéricos pode ser suficientemente clara em sua formulação aritmética, mas depender de pressupostos temporais, institucionais ou dogmáticos para sua aplicação. Nos dois casos, o problema não se resolve pela simples identificação de padrões no texto.

A Lei Complementar (LC) nº 95/1998 estabelece critérios de elaboração, redação, alteração e consolidação das leis brasileiras, especialmente nos arts. 10 a 12, que disciplinam a articulação e a redação das normas. O Decreto nº 12.002/2024 regulamenta atividades de elaboração, redação, alteração e consolidação normativa no âmbito do Poder Executivo federal, tendo revogado o Decreto nº 9.191/2017 (Brasil, 1998; 2024). É nesse contexto de legística que se coloca a questão da instrumentação computacional da revisão normativa. A padronização dos textos oferece regularidades úteis à análise automática, mas a finalidade da técnica legislativa não se reduz à conformidade com um formato digital. A discussão de Melo Júnior e Oliveira (2023) situa a legística como recurso para a qualidade da produção legislativa, em contexto distinto, o da elaboração de um marco legal de inteligência artificial. A preocupação com a qualidade do processo normativo permite estabelecer uma aproximação entre esse debate e o presente estudo.

A informatização dos textos oficiais não elimina os problemas de representação. Em compilações disponibilizadas na internet, anotações editoriais, redações anteriores tachadas e transcrições de dispositivos de outros atos podem coexistir em uma mesma página. Ao converter esses documentos em estruturas de dados, é necessário decidir quais elementos correspondem a unidades próprias do diploma, quais constituem registros históricos ou citações e como manter as relações entre eles. Uma decisão equivocada nessa etapa pode alterar tanto a quantidade de unidades extraídas quanto os resultados das verificações posteriores. Isso afeta o significado de métricas que, se examinadas sem referência ao documento de origem, parecem objetivas.

A literatura sobre representação de normas, programação de regras legais e métodos formais oferece soluções para problemas específicos, como identificação de documentos, execução de regras ou demonstração de propriedades. O projeto Lean-US-Law constitui uma motivação recente para a análise computacional de remissões e regras da legislação norte-americana (Lexifina, 2026). No entanto, os objetos dessas abordagens, seus formatos de entrada e suas modalidades de evidência não são diretamente comparáveis. O problema investigado neste trabalho é como combinar, em um caso brasileiro concreto, a revisão rastreável da estrutura documental com a demonstração seletiva de propriedades de regras, sem atribuir a essas operações poderes de interpretação jurídica que não possuem.

O objetivo é examinar o potencial de uma metodologia composta por duas abordagens complementares: a extração e triagem de estruturas e remissões de textos compilados e a verificação matemática de modelos explícitos de regras selecionadas. Para organizar o exame, distinguem-se quatro dimensões: integridade documental, correção da representação computacional, verificação matemática e correspondência e interpretação jurídica. A separação orienta a interpretação das evidências e, sobretudo, identifica os pontos nos quais a análise humana permanece necessária.

Três perguntas orientam a pesquisa: (P1) como distinguir ocorrências documentais, endereços normativos e possíveis alvos de remissões de modo a produzir achados rastreáveis? (P2) que propriedades de regras selecionadas podem ser demonstradas com rigor matemático, e sob quais premissas? (P3) quais conclusões são sustentadas quando se consideram os limites da representação, das provas e da validação jurídica? A proposição de trabalho é que a separação entre documento, representação e modelo permite produzir conclusões verificáveis de alcance delimitado, sem pressupor correspondência jurídica. Não se formula hipótese quantitativa de acurácia, pois o desenho disponível não permite estimá-la de forma válida.

As contribuições são: (i) uma representação de ocorrências com identidade contextual e trilha documental, aplicada a um corpus intencional de oito diplomas; (ii) um procedimento reproduzível de triagem que distingue possíveis estados computacionais de resolução de remissões, inclusive a ambiguidade; (iii) estudos de caso de propriedades matemáticas, com explicitação de hipóteses e restrições; e (iv) uma estrutura analítica para interpretar essas evidências sem confundi-las com juízos de validade. Investiga-se o que pode ser delegado a instrumentos computacionais e o que deve ser submetido à análise jurídica. A seção 2 apresenta a fundamentação e as quatro dimensões; a seção 3 descreve os procedimentos; as seções 4 e 5 expõem resultados e casos; as seções 6 e 7 discutem o alcance das evidências e sintetizam as conclusões.

# 2 Fundamentação e trabalhos relacionados

## 2.1 Técnica legislativa e representação de documentos normativos

A organização de dispositivos em artigos, parágrafos, incisos, alíneas e itens é uma referência útil para a estruturação computacional. A LC nº 95/1998 orienta, ainda, a alteração dos atos e a explicitação de revogações (Brasil, 1998). Essas prescrições não tornam automaticamente uniforme a apresentação de textos de épocas e espécies distintas. O Decreto nº 12.002/2024 tem âmbito próprio de aplicação; não se deve convertê-lo em critério universal e retroativo de validade de todos os diplomas existentes. O próprio art. 76 do decreto distingue inobservância de suas disposições e invalidade normativa (Brasil, 2024). O procedimento aqui empregado inspira-se nas regularidades da articulação legislativa, mas não constitui um verificador completo de conformidade com esses atos normativos.

Para a análise computacional de legislação, a representação estruturada constitui um problema anterior à execução de regras. O padrão Akoma Ntoso especifica documentos jurídicos em XML, com elementos para estrutura, identificação e metadados (OASIS, 2018). No Brasil, o projeto LexML fornece instrumentos de identificação e interoperabilidade de informações legislativas, inclusive a URN Lex (Senado Federal, [s. d.]). Esses padrões permitem representar objetos documentais e relações de modo mais explícito do que a leitura de uma página formatada para exibição. Não decorre daí que todo texto disponibilizado em HTML tenha uma representação equivalente já pronta, nem que o esquema local deste estudo possa substituir a identificação persistente dos padrões.

A opção pela extração do HTML arquivado decorre da fonte efetivamente utilizada no corpus e da possibilidade de examinar seus problemas concretos, e não de uma avaliação comparativa de cobertura dos padrões. Não foi realizada conversão a Akoma Ntoso ou LexML. Um emprego futuro desses padrões seria especialmente útil para separar identidade normativa persistente de identificação local de ocorrências e para explicitar o intervalo temporal de cada redação. A representação adotada neste trabalho mantém um localizador no documento preservado, suficiente para auditoria no mesmo conjunto de arquivos, mas não para relacionar automaticamente versões distintas de um ato.

No processamento da linguagem jurídica brasileira, LeNER-Br e UlyssesNER-Br constituem referências sobre reconhecimento de entidades e produção de corpora anotados (Luz de Araujo et al., 2018; Albuquerque et al., 2022). Seus objetivos não coincidem com a verificação da estrutura normativa ou da correção de uma remissão. O presente trabalho emprega regras sintáticas determinísticas para que seja possível inspecionar a origem de cada registro emitido. A opção facilita a reprodução dos resultados na mesma entrada; não demonstra que regras determinísticas sejam superiores a métodos estatísticos nem que identifiquem todas as formas linguísticas relevantes.

## 2.2 Regras como código e verificação matemática

A representação computacional de regras legais tem precedentes que remontam, entre outros, ao estudo de Sergot et al. (1986) sobre a legislação britânica de nacionalidade. A abordagem de *Rules as Code* examina a produção de regras legíveis por pessoas e máquinas e seus possíveis usos institucionais (Mohun; Roberts, 2020). A questão central não é apenas tornar um texto executável, mas identificar a fonte, a autoridade e o processo pelo qual sua representação é produzida e mantida.

Catala explicita aspectos da tradução de regras legais, incluindo exceções e valores definidos por omissão, mediante uma linguagem de programação com semântica formal (Merigoux; Chataing; Protzenko, 2021). OpenFisca representa regras fiscais e de benefícios para realizar cálculos e simulações sobre perfis (OpenFisca, [s. d.]). LegalRuleML, por sua vez, é um padrão para a representação de regras e de seus contextos normativos (OASIS, 2021). Essas iniciativas ajudam a distinguir representação documental, representação de regras e computação das consequências de regras representadas. Neste estudo, não se implementa uma linguagem normativa de propósito geral nem um sistema de apuração de direitos individuais; também não se realiza microsimulação populacional.

Um assistente de demonstração, como Lean 4 (De Moura; Ullrich, 2021), permite enunciar propriedades em uma linguagem formal e construir provas que o núcleo do sistema pode verificar. Por exemplo, uma propriedade sobre todos os valores inteiros de determinada variável pode ser demonstrada sem enumerar um conjunto finito de exemplos. A garantia, porém, é relativa ao enunciado formal, às definições e às hipóteses adotadas. A passagem da norma expressa em linguagem natural para essa formalização requer escolhas que não são justificadas pela verificação da prova em si.

A inspiração direta do Lean-US-Law deve ser reconhecida como antecedente técnico, sem pressupor superioridade, cobertura equivalente ou prioridade científica (Lexifina, 2026). A adaptação brasileira demanda lidar com a identificação dos dispositivos e com as particularidades dos documentos compilados disponíveis. O diferencial examinado aqui reside na combinação de uma representação rastreável desses documentos, tratamento explícito de ambiguidades e análise de modelos selecionados, inclusive de divergências entre eles. Não foram executados instrumentos comparativos em um corpus comum com o Lean-US-Law nem com os demais projetos citados. As referências situam a abordagem; não constituem avaliações de concorrentes.

## 2.3 Quatro dimensões de análise

A Figura 1 organiza a distinção entre os objetos submetidos à revisão. Na dimensão documental, verifica-se se a informação utilizada é localizável na fonte e se as ocorrências são preservadas com contexto suficiente. Na dimensão representacional, examina-se se o procedimento computacional conserva as relações estruturais pertinentes e como identifica possíveis alvos. Na dimensão matemática, pergunta-se se uma propriedade decorre das definições e premissas de um modelo. Na dimensão jurídica, avalia-se se essas premissas correspondem às normas pertinentes, ao regime temporal e às interpretações aplicáveis, e quais conclusões podem ser legitimamente formuladas.

![Figura 1 – Dimensões para a interpretação da evidência em análise normativa.](../../03_Elementos/Figuras/Figura_01_dimensoes.png){width=94%}

Fonte: elaboração dos autores. A disposição não denota sequência automática nem equivalência entre as dimensões.

O interesse dessa distinção é metodológico. A prova de que dois limiares numéricos satisfazem determinada relação de ordem não assegura que ambos incidam sobre o mesmo conjunto de pessoas ou atos. A existência de um identificador único para cada bloco de um documento não garante que a redação presente nesse bloco esteja em vigor. Finalmente, um grafo sem destinos inexistentes não assegura que o conjunto de remissões seja juridicamente completo. Cada dimensão requer um tipo diferente de evidência; a verificação em uma não implica a conclusão em outra.

A classificação proposta articula problemas já reconhecidos pelas abordagens de estruturação documental, regras como código e formalização lógica. Não se reivindica a novidade absoluta dessas categorias. Sua utilidade consiste em tornar explícito, diante de resultados empíricos do corpus brasileiro, quais inferências são legítimas e quais demandam evidência adicional. As duas abordagens computacionais apresentadas em seguida operam em objetos distintos; a correspondência jurídica é transversal a ambas.

# 3 Metodologia

## 3.1 Corpus, delimitação e proveniência

O desenho é um estudo computacional descritivo em corpus intencional, acompanhado de estudos de caso formais. Foram selecionados a Constituição Federal de 1988 (CF) e o Ato das Disposições Constitucionais Transitórias (ADCT), o Código Civil (CC), o Código Penal (CP) e a Consolidação das Leis do Trabalho (CLT) como conjunto central; o Código Tributário Nacional (CTN), a Lei nº 8.213/1991, a Emenda Constitucional (EC) nº 103/2019 e a LC nº 214/2025 formam o conjunto complementar (Brasil, 1940; 1943; 1966; 1988; 1991; 2002; 2019; 2025b). A escolha, herdada do desenho original, privilegia diplomas de funções e épocas distintas e regras de interesse nos eixos constitucional, civil, penal, trabalhista, previdenciário e tributário. Permite examinar tanto códigos extensamente alterados quanto atos com transcrições e regimes de transição. Não é amostragem probabilística da legislação brasileira. A inclusão desses diplomas não demonstra representatividade de toda a produção normativa federal.

A fonte empírica é o conjunto de oito arquivos HTML compilados do Portal da Legislação da Presidência da República, arquivados em 9 de dezembro de 2026 (quatro diplomas centrais) e 16 de dezembro de 2026 (complementares), conforme registro de coleta do projeto. Utiliza-se o conteúdo preservado, e não uma nova coleta. Os textos de consulta do portal não substituem a publicação oficial; o hash (resumo criptográfico SHA-256) de cada arquivo fixa a entrada computacional, não autentica juridicamente o conteúdo nem certifica vigência. As fontes normativas oficiais são mobilizadas separadamente para situar os casos e delimitar premissas.

Duas versões do mesmo acervo são distinguidas para tornar inteligíveis as mudanças de contagem. A primeira é o depósito do projeto no commit `b1aead7f1c5b11a6771633b7bd566ec4da7ba613`, com os resultados originalmente armazenados. A segunda, utilizada para os resultados principais, é a revisão local `7c95508d2e02cc97e37778834e9621e0b362a3e8` da linha `revision/ril-methodology`. A revisão foi incorporada ao repositório público no commit `78de3bb849f3afae9f808c00a1ad428a3e10c05c`: os onze arquivos de implementação, configuração, documentação e testes são idênticos aos da revisão local. Os HTMLs de entrada, os dados históricos depositados e os modelos matemáticos substantivos não foram alterados. As saídas revisadas são derivadas e não substituem os JSON históricos em `data/`. A comparação entre versões serve para examinar os efeitos de escolhas de extração e identificação, não para estimar automaticamente a melhoria do desempenho de detecção.

## 3.2 Da página compilada à estrutura de ocorrências

A abordagem documental utiliza Python e bibliotecas de processamento HTML, em particular Beautiful Soup e lxml. A sequência lógica começa pela extração de blocos textuais e pelas marcas de apresentação, incluindo tachados. A leitura percorre a estrutura HTML e normaliza espaços e cabeçalhos, preservando a sequência dos blocos. Expressões regulares reconhecem artigos, parágrafos, incisos, alíneas e itens, inclusive numeração com sufixos. O contexto estrutural permite associar cada subdivisão ao elemento superior. O resultado é uma árvore sintática abstrata (AST), isto é, uma representação em registros das unidades de texto e de suas relações hierárquicas. Nesse esquema, não se pressupõe que todo bloco seja um dispositivo nativo. Os arquivos apresentam obstáculos concretos já observados no estudo de extração: fechamento HTML prematuro no CC; dispositivos constitucionais em elementos que não são parágrafos HTML; assinaturas que separam a CF do ADCT e o decreto-lei aprovador da CLT da própria Consolidação; pontuação e travessões não uniformes em cabeçalhos e incisos. A sequência de alíneas de diplomas antigos pode omitir k, w e y; o art. 102, I, da CF exemplifica esse padrão histórico. A implementação considera essas convenções, distingue cabeçalhos de menções no corpo do texto e trata notas editoriais reconhecidas; isso não comprova cobertura de todas as variações de apresentação.

É necessário distinguir o endereço lógico de uma unidade — por exemplo, o artigo e o parágrafo de determinado diploma — de sua ocorrência física no documento fixado. O modelo revisado associa a cada unidade nativa um endereço lógico e um identificador contextual de ocorrência que inclui o índice do bloco, o diploma e, quando pertinente, a parte constitucional ou transitória. O hash do HTML situa o identificador no documento específico. As relações de ascendência e de raiz utilizam ocorrências, evitando que duas redações com o mesmo endereço nominal sejam silenciosamente confundidas.

Formalmente, seja $V$ o conjunto de ocorrências nativas, e $L:V\to A$ a função que atribui a cada ocorrência um endereço lógico em $A$. Não se exige que $L$ seja injetiva: várias ocorrências podem possuir o mesmo endereço. A identidade contextual $I:V\to B$, em contrapartida, deve distinguir as ocorrências no documento fixado. Para este corpus isso foi verificado pela inexistência de identificadores contextuais repetidos. Ao examinar um endereço $a$, considera-se o conjunto $L^{-1}(a)$, em vez de impor que o endereço seja chave exclusiva de um registro. O identificador local não é uma URN estável entre novas versões de HTML.

Blocos predominantemente tachados e transcrições reconhecidas são preservados em um acervo documental associado, separado dos registros nativos. Quando uma emenda reproduz o texto de um artigo do diploma alterado, os incisos transcritos não devem ser indistintamente contados como subdivisões da própria emenda. O procedimento preserva o texto, a posição e as informações de contexto disponíveis. Não reconstrói uma cronologia jurídica completa de redações. As marcas editoriais são tratadas como informação do documento; a ausência de marca não significa vigência ou eficácia, e o tachado não é, isoladamente, conclusão sobre revogação ou efeitos jurídicos. A distinção conceitual presente no projeto original entre vigência, revogação, veto, suspensão, exaurimento e controvérsia ajuda a orientar a revisão especializada; não corresponde a seis classes automaticamente reconhecidas pelo extrator. A coexistência de situação temporal, eficácia e controvérsia exige critérios jurídicos próprios.

## 3.3 Triagem, remissões e grafos

Sobre a árvore aplica-se um verificador determinístico de padrões, denominado *linter*. Numeração, coexistência de parágrafo único com parágrafos numerados, endereços lógicos compartilhados, remissões reconhecidas e expressões de vocabulário histórico são examinados por regras separadas. As relações são registradas com o tipo de regra, a ocorrência de origem e, quando disponível, os candidatos de destino e o fragmento textual. Os rótulos internos são operacionais: uma categoria de referência a alvo marcado sinaliza uma marca editorial, e não uma decisão sobre revogação. As categorias de vocabulário identificam indícios por dicionário, não desatualização juridicamente demonstrada.

Para cada consulta de remissão reconhecida, a rotina identifica endereços plausíveis considerando os delimitadores de referência, o contexto do diploma e, quando pertinente, o artigo ao qual a subdivisão pertence. O resolvedor distingue quatro estados: resolvida, quando há um único candidato sem marca detectada; marcada, quando o candidato único tem marca pertinente; ausente, quando não há candidato no conjunto consultado; ambígua, quando há múltiplos candidatos. A distinção possibilita registrar uma remissão não unívoca sem privilegiar arbitrariamente a primeira ou a última ocorrência. Remissões relativas dependem da correta atribuição hierárquica; referências externas são examinadas por heurísticas limitadas, não mediante consulta integral a todos os atos citados.

Um achado é definido como um registro emitido pela execução de uma regra. Sua unidade não é homogênea: pode ser um grupo de ocorrências com endereço compartilhado, uma consulta de referência ou um padrão estrutural/lexical associado a uma unidade. Distintos achados podem referir-se a uma mesma ocorrência. Uma taxa de achados por mil ocorrências é uma medida descritiva de saída do procedimento, não a proporção de dispositivos irregulares. A cobertura das expressões regulares, especialmente em referências com vários alvos ou formulações elípticas, é parcial; ausência de registro emitido não prova ausência de problema.

O grafo de remissões internas representa artigos por ocorrência contextual. Uma aresta dirigida corresponde a um par de ocorrências de artigos de origem e destino, com duplicatas do par descartadas e sem autoarestas. Destinos ambíguos nesse nível não originam aresta; candidatos únicos marcados podem ser representados, com essa informação disponível na trilha. Como o grafo opera no nível do artigo, a ambiguidade de uma subdivisão não necessariamente torna ambíguo o artigo-alvo. O grafo não é uma rede completa de dependências normativas ou de relações entre diplomas.

Para analisar conexões recíprocas, consideram-se componentes fortemente conexas, conjuntos em que existe caminho dirigido entre quaisquer dois vértices. Uma componente pode conter diversos ciclos, não correspondendo necessariamente a um único ciclo simples. A contração de cada componente produz um grafo acíclico dirigido; nele pode ser determinado o maior número de saltos entre componentes. Essas características descrevem conexões textuais reconhecidas pelo procedimento, sem provar dependência lógica, hierarquia ou antinomia.

## 3.4 Formalização seletiva e interface existente

A segunda abordagem representa regras escolhidas por meio de funções, predicados e estruturas em Lean 4, com tipos que delimitam seus domínios. Para uma função que calcula um prazo em meses, por exemplo, podem-se enunciar propriedades de monotonicidade ou de imagem; para regras que fixam limiares de votação, podem-se estabelecer implicações entre as condições de maioria. O interesse é identificar uma consequência lógica da especificação, explicitar as condições sob as quais ela se verifica e examinar sua pertinência jurídica.

Os modelos são especificados diretamente nos módulos Lean, com base em leituras dos dispositivos pertinentes. Não resultam da conversão semântica da AST. Há, contudo, uma interface documental: um gerador projeta a AST constitucional em um catálogo Lean contendo identificadores, metadados e referência ao hash da representação. Esse catálogo serve para transportar a identidade documental, não para atribuir semântica jurídica. Os módulos substantivos de prova não utilizam o catálogo como fonte das definições de regras. A Figura 2 apresenta somente as conexões implementadas.

![Figura 2 – Abordagens computacionais e interface documental efetivamente existente.](../../03_Elementos/Figuras/Figura_02_arquitetura.png){width=98%}

Fonte: elaboração dos autores com base nos módulos do projeto. A especificação manual das regras é uma atividade de modelagem; não existe tradução semântica automática entre a árvore e os modelos.

A demonstração de uma propriedade universal de uma função simplificada é útil quando o domínio e a simplificação são identificados. A aprovação pelo verificador de provas não implica adequação das premissas à norma.

## 3.5 Reprodutibilidade e critérios de evidência

O ambiente da versão revisada foi fixado em Python 3.12.16, Beautiful Soup 4.15.0, lxml 6.1.1, soupsieve 4.1.5 e typing_extensions 4.16.0; o ambiente formal utiliza Lean 4.36.0. O acervo de reprodução contém os arquivos de entrada, versões das dependências, procedimentos de geração e verificação, resultados em JSON e logs. A execução utiliza `src/reproduce_revision.py`; a coleção de regressão é acionada por `python -m unittest discover -s tests -v`; o catálogo gerado é comparado ao arquivo Lean correspondente e a compilação é realizada por `lake build` no diretório `lean`. Os procedimentos são os da revisão preservada, sem recoleta de documentos.

Foram realizadas, naquela revisão, duas execuções com sementes de hash 1 e 7, cujas saídas foram idênticas, e uma reprodução a partir de cópia isolada do histórico local. Vinte e dois testes de regressão passaram, cobrindo propriedades documentais, preservação de registros, identificação, resolução ambígua, catálogo e grafos. A bateria constitui evidência de comportamentos específicos esperados. Não substitui uma avaliação independente de classificação jurídica, tampouco mede generalização a outros diplomas ou versões.

Os resultados deste estudo são descritivos e devem poder ser relacionados às saídas correspondentes do acervo. Não são apresentadas estimativas de precisão (proporção de detecções pertinentes entre as emitidas), de sensibilidade ou *recall* (proporção de casos pertinentes existentes que foram detectados), nem de desempenho em mutações. As amostras e estimativas originalmente relatadas não oferecem, no material disponível, registros suficientes de rotulagem humana independente e de falsos negativos; tampouco se recuperou um conjunto original de mutações com seus rótulos e saídas reproduzíveis. Portanto, sua exclusão não se baseia em resultados de novos testes, e sim no limite de sustentação das evidências preservadas.

# 4 Resultados documentais e computacionais

## 4.1 Integridade e identificação das ocorrências

A Tabela 1 apresenta as contagens das duas versões, associadas às unidades descritas na seção 3. Na versão revisada obtiveram-se 17.740 ocorrências nativas e 17.711 endereços lógicos distintos nos oito diplomas. Todos os identificadores contextuais são distintos. As 29 ocorrências excedentes em relação aos endereços lógicos correspondem a 29 grupos preservados: 28 na LC nº 214/2025 e um na Lei nº 8.213/1991. A presença de ocorrências com o mesmo endereço não é, por si, erro de redação da lei.

Tabela 1 – Ocorrências e achados por diploma: depósito original e revisão do mesmo corpus.

| Diploma | Registros originais | Ocorrências nativas | Achados originais | Achados revisados |
|:---|---:|---:|---:|---:|
| CF/ADCT | 3.436 | 3.436 | 4 | 23 |
| CC | 3.856 | 3.857 | 7 | 7 |
| CP | 1.365 | 1.367 | 4 | 4 |
| CLT | 2.927 | 2.944 | 98 | 89 |
| CTN | 802 | 802 | 14 | 14 |
| Lei nº 8.213/1991 | 801 | 801 | 11 | 11 |
| EC nº 103/2019 | 295 | 217 | 76 | 14 |
| LC nº 214/2025 | 4.510 | 4.316 | 317 | 203 |
| **Total** | **17.992** | **17.740** | **531** | **365** |

Fonte: elaboração dos autores, saídas depositadas e revisadas; comparação por diploma (`comparacao_E2_R1.csv`). As colunas originais referem-se ao depósito, não à reprodução do extrator original, que produziu 17.991 registros e 530 achados (diferença de uma unidade na CLT).

O confronto dos registros com os blocos dos documentos mostra que, dos 17.992 registros originais depositados, 17.719 permanecem nativos com correspondência de bloco e texto, 272 são segregados como transcrições e um passa ao acervo histórico tachado. Além disso, foram recuperados 21 cabeçalhos que não tinham sido reconhecidos como unidades nativas: 18 na CLT, um no CC e dois no CP. A relação 17.719 + 21 explica o total revisado. O caso do art. 154 da CLT, cujo cabeçalho no arquivo preservado apresenta pontuação repetida após a abreviatura de artigo, exemplifica a necessidade de tolerar diferenças de apresentação sem alterar o texto fonte. Quando o cabeçalho não é reconhecido, a associação de subdivisões ao artigo anterior pode afetar remissões posteriores.

O acervo documental separado contém 2.456 entradas. Nele há 1.886 blocos tachados, 575 blocos de transcrição internos ao escopo estrutural e seis de citações após as assinaturas; onze blocos pertencem simultaneamente às classes de tachados e de transcrições. Esses números não são somáveis ao total nativo como se todos fossem dispositivos da lei em vigor. Trata-se de unidades documentais de natureza distinta. A retenção desse material permite localizar informações que seriam perdidas por uma filtragem indiscriminada, mas ainda não constitui um sistema de recuperação de todos os estados temporais dos atos.

Na versão original, eram observados 92 registros excedentes em 67 grupos de endereços lógicos compartilhados no corpus. O procedimento que indexava esses endereços com chave exclusiva podia sobrescrever ocorrências durante a resolução. A representação revisada distingue a identidade das ocorrências e seus possíveis endereços, permite recuperar os grupos e evita a seleção implícita do último registro. Assim, o confronto das versões identifica problemas de representação específicos e seus efeitos, sem tratar as 92 ocorrências excedentes como 92 defeitos jurídicos. A segregação de transcrições é particularmente relevante para a EC nº 103/2019 e a LC nº 214/2025, atos que contêm textos introduzidos em outros diplomas.

## 4.2 Perfil dos achados

Dos 365 registros emitidos na revisão, 123 pertencem aos quatro diplomas centrais e 242 aos complementares. A Tabela 2 agrupa as categorias operacionais das saídas por natureza do candidato, sem reclassificá-lo juridicamente.

Tabela 2 – Registros de achados revisados, por categoria operacional agrupada.

| Natureza do registro | Registros |
|:---|---:|
| Ausência de alvo localizado (consultas de referência) | 196 |
| Referência a candidato com marca editorial | 23 |
| Ambiguidade de consulta de remissão | 23 |
| Grupo de endereço lógico compartilhado | 29 |
| Saltos de numeração reconhecidos | 14 |
| Coexistência de parágrafo único e numerados | 9 |
| Indícios lexicais (moeda/índice ou instituição) | 64 |
| Referência externa sinalizada por heurística | 7 |
| **Total** | **365** |

Fonte: elaboração dos autores, agregação das categorias de `revision_summary.json`. Ausência soma quatro categorias internas de alvo não encontrado; indícios lexicais somam 25 relativos a moedas/índices e 39 a instituições. Nenhuma categoria representa problema jurídico confirmado.

O resolvedor registrou 3.843 chamadas de resolução no verificador, das quais 3.601 produziram candidato único sem marca detectada, 23 candidato marcado, 196 ausência de alvo e 23 ambiguidade. Esses totais são chamadas de rotina, não o número de remissões jurídicas distintas no corpus. De modo semelhante, a coincidência entre algumas categorias da Tabela 2 e os estados do resolvedor decorre do modo de emissão dos registros, não de uma relação geral entre chamadas e achados de outras regras.

A CLT apresenta 89 registros em 2.944 ocorrências (30,23 por mil). No conjunto central, a CF/ADCT apresenta 6,69 registros por mil ocorrências, o CC 1,81 e o CP 2,93. A diferença descritiva deve ser examinada por composição: dos 89 registros da CLT, 59 são indícios lexicais, sendo 20 de moedas ou índices e 39 de instituições. Os demais são dez saltos de numeração, cinco coexistências de parágrafo único e numerados, nove remissões a candidato marcado, quatro sinalizações externas e duas ausências de alvo. O perfil da CLT evidencia a influência das regras empregadas e do vocabulário histórico no volume emitido. Não se realizou teste inferencial de identificação de valores atípicos; não se pode inferir uma densidade real de irregularidades nem menor qualidade jurídica do diploma.

Alguns exemplos permitem contextualizar as saídas. No CC, o art. 1.358-L, § 2º, remete ao § 5º do art. 1.358-J marcado no documento, e os arts. 2.038 a 2.040 mencionam o CC de 1916, caso em que uma relação intertemporal pode explicar o alerta. No CP, o art. 147-A, § 1º, II, remete ao § 2º-A do art. 121 marcado; a alteração legislativa relacionada ao feminicídio é questão a conferir antes de sugerir novo endereço. No art. 216-A, a coexistência do parágrafo único marcado e de parágrafo numerado produz dois alertas estruturais. Na CLT, as grafias “lIl” (art. 133, § 3º) e “lI” (art. 488, parágrafo único) geram buscas sem alvo; devem ser cotejadas com a publicação original. Entre os complementares, o CTN apresenta alvos marcados como arts. 39, 86 e 88 e ausentes como arts. 52 e 57; na Lei nº 8.213/1991, o art. 126, I, gera consulta ao art. 126-A sem candidato. Na LC nº 214/2025, transcrições e redações de mesmo endereço, como no art. 57, § 4º, requerem distinção contextual. São exemplos dos registros revisados, não classificações definitivas de sua relevância jurídica.

A redução de 531 para 365 registros, em relação ao depósito original, não é um indicador de aumento de precisão. Mudou-se a representação, inclusive o conjunto de unidades nativas, e modificou-se o modo de resolver consultas com vários candidatos. Enquanto a EC nº 103/2019 e a LC nº 214/2025 apresentam menos registros, a CF/ADCT passa de quatro para 23, em razão das 19 consultas ambíguas explicitadas. A diferença permite compreender a sensibilidade dos resultados às condições de extração e de resolução. Não permite determinar quantos registros de cada versão seriam julgados pertinentes por avaliadores independentes.

## 4.3 Relações textuais e agregações

Foram obtidos 2.101 pares distintos de ocorrências de artigos conectados no grafo interno revisado, em contraste com os 2.126 pares nominais da versão depositada. Nos diplomas centrais, os totais revisados são 402 (CF/ADCT), 213 (CC), 94 (CP) e 187 (CLT); nos complementares, são 46 (CTN), 80 (Lei nº 8.213/1991), 19 (EC nº 103/2019) e 1.060 (LC nº 214/2025). Igualdade de contagens entre versões não implica igualdade de relações: na CLT foram observados 185 pares nominais em comum, dois removidos e dois acrescentados. O procedimento também registrou 233 chamadas heurísticas de referência externa, das quais 64 nos diplomas centrais; não se trata de arestas verificadas entre diferentes diplomas.

A maior componente fortemente conexa da CF/ADCT contém 32 ocorrências de artigos, e a da LC nº 214/2025, 27. Os maiores caminhos no grafo condensado desses dois diplomas têm oito e treze saltos, respectivamente. Na CF, o art. 195 recebe 24 pares de entrada e o art. 156-A, 18, no grafo revisado. Essa última concentração, preservada do mapa de citações do projeto, é particularmente útil para selecionar textos da reforma tributária para leitura conjunta. A Tabela 4 do Apêndice A detalha os indicadores por diploma. Esses resultados ilustram uma forma de localizar conjuntos de artigos para exame conjunto. Conexões recíprocas podem resultar de técnica legítima de articulação legislativa; não constituem inconsistência lógica. Além disso, a métrica de saltos entre componentes não corresponde à extensão de uma cadeia simples no grafo não condensado.

Distinguir unidades também altera agregações lexicais. Após mascarar, sem apagar da fonte, anotações editoriais parentéticas reconhecidas, 136 ocorrências constitucionais apresentam o padrão de referência a lei complementar, com 139 correspondências da expressão regular. Na LC nº 214/2025 esses números são 641 ocorrências e 671 correspondências, diante de 1.259 ocorrências detectadas no texto bruto. Na avaliação dos prazos expressos em dias dos quatro diplomas centrais, encontraram-se 107 correspondências sem qualificação textual reconhecida de dia útil e uma com qualificação. São exemplos de agregações dependentes da definição de unidade e do tratamento de notas editoriais; não correspondem a um levantamento de delegações pendentes, omissões normativas ou regras de contagem de prazos. No corpus completo, são 116 correspondências sem qualificação textual reconhecida e uma com dias úteis. O Apêndice A distingue ainda dispositivos com padrão de lei complementar e correspondências da expressão regular, com e sem notas. Não se atribuem consequências jurídicas a essas medidas.

# 5 Estudos de caso: da ocorrência à propriedade formal

Os casos a seguir foram selecionados por permitirem contrastar diferentes tipos de evidência e de limite. O primeiro examina resoluções documentais concretas. Os demais tratam de propriedades estruturais ou quantitativas para as quais há enunciados formais e provas no acervo. Os exemplos numéricos reproduzem resultados ou expressões presentes nas definições e teoremas preservados; não constituem novos ensaios experimentais, nem simulações de direitos individuais.

## 5.1 Remissão a endereço compartilhado em texto compilado

Considere-se a consulta extraída do § 7º do art. 252 da LC nº 214/2025, referente ao § 4º do art. 57 do mesmo ato. Na representação revisada, esse endereço lógico está associado a dois candidatos, identificados pelos blocos 802 e 803 do HTML preservado. O segundo possui marca editorial detectada. A rotina anterior podia eleger o último registro; a revisão devolve ambos e classifica a consulta como ambígua (Figura 3). A informação relevante não consiste em presumir que ambos os textos sejam aplicáveis, mas precisamente em tornar visível a alternância de ocorrências e a necessidade de situá-las normativamente.

![Figura 3 – Registro de consulta ambígua na LC nº 214/2025, no documento preservado.](../../03_Elementos/Figuras/Figura_03_remissao.png){width=94%}

Fonte: elaboração dos autores, a partir da entrada do art. 252, § 7º, em `lc214_resolutions.json`. Índices são localizadores de blocos, não números de linhas do texto oficial.

Um segundo tipo de ambiguidade ocorre quando se compartilha a numeração nominal entre a parte permanente da Constituição e o ADCT. O resolvedor registrou 19 consultas constitucionais ambíguas; por exemplo, a referência ao art. 16 no art. 5º do ADCT apresenta candidatos na parte transitória (bloco 3.045) e na parte permanente (bloco 298). Além das 19 ambiguidades, quatro registros de remissões constitucionais originalmente destacados permanecem: ADCT art. 10, § 3º → CF art. 233; ADCT art. 107-A, § 6º → ADCT art. 107; ADCT art. 120, parágrafo único, I, b → ADCT art. 107 (três consultas com candidato marcado); e ADCT art. 71 → ADCT art. 60, § 3º (sem candidato no índice). A distinção entre remissão estática, que pode incorporar redação histórica, e dinâmica, que pode acompanhar alterações do objeto referido, é relevante para examinar essas situações. A natureza da remissão e os efeitos da alteração devem ser justificados pela leitura jurídica, não deduzidos da marca de revogação. A presença de dois candidatos no conjunto de busca não demonstra ambiguidade jurídica do texto: em alguns casos, o contexto histórico e a redação da disposição permitem determinar inequivocamente o alvo. O procedimento deixa de presumir essa determinação quando suas regras sintáticas não a fazem.

Do ponto de vista da técnica legislativa, o resultado oferece uma unidade de trabalho ao revisor: texto de origem, possíveis destinos, localização e marca editorial. A decisão de propor uma correção redacional requer examinar o contexto, a redação aplicável na data pertinente e a finalidade da remissão. Uma referência histórica não deve ser atualizada apenas porque um endereço semelhante existe no texto vigente; essa alteração pode mudar o sentido da disposição original. Também é necessário distinguir falha do extrator de falha do próprio texto. Por isso, a classificação de ambiguidade computacional é um resultado de triagem, não um diagnóstico da qualidade legislativa da remissão examinada.

## 5.2 Quóruns legislativos: implicações entre requisitos numéricos

Os arts. 47, 60, § 2º, e 69 da Constituição disciplinam condições distintas de votação (Brasil, 1988). O módulo `ProcessoLegislativo.lean` representa a quantidade total de membros de uma Casa, a de presentes e a de votos favoráveis, com as restrições de que os presentes não excedam o total e os votos favoráveis não excedam os presentes. A maioria absoluta é expressa por mais da metade dos membros; o limiar de três quintos é expresso mediante multiplicação inteira, evitando arredondamentos de frações de votos. O modelo de maioria simples combina a presença de maioria absoluta dos membros com mais da metade dos presentes em favor da proposição.

O teorema `tres_quintos_implica_maioria_absoluta_geral` demonstra que, para quaisquer números naturais N e f, se N é positivo e 5f ≥ 3N, então 2f > N. A propriedade independe dos totais particulares de membros das Casas. Com os totais de 513 e 81 membros adotados nos exemplos do projeto, os limiares numéricos são respectivamente 308 e 257 votos na Câmara, e 49 e 41 no Senado (três quintos e maioria absoluta). Os endereços documentais cf:art.60:par.2 e cf:art.69 permitem localizar as fontes da comparação, mas a escolha das premissas e a prova são atividades de especificação manual, não um fluxo automático AST–Lean. Outras demonstrações do módulo estabelecem que a maioria absoluta, sob as restrições da estrutura de votação, implica a condição de maioria simples modelada. A formalização identifica uma hierarquia aritmética de requisitos, não uma hierarquia jurídica de espécies normativas.

Trata-se de propriedade matemática elementar em um contexto normativo relevante. Ela permite explicitar os dados mínimos requeridos para comparar limiares e testar a coerência de uma especificação quantitativa. Não estabelece que uma proposta aprovada com maioria qualificada esteja validamente promulgada, nem que se possam substituir condições materiais, circunstanciais, procedimentais ou de turnos de votação por uma desigualdade. Por exemplo, a representação da proposta de emenda incorpora como campos condições relativas ao estado constitucional, às matérias e às votações em cada turno. Uma prova que conclui contradição ao supor um estado excepcional em uma estrutura que já exige normalidade expressa coerência interna da definição, não uma nova conclusão independente de Direito Constitucional. A distinção entre essas classes de propriedades é decisiva para interpretar a contribuição.

## 5.3 Prescrição penal: monotonicidade e fronteiras

O art. 109 do Código Penal estabelece faixas de prazo prescricional da pretensão punitiva consideradas segundo o máximo da pena privativa de liberdade cominada, nas condições disciplinadas pelo próprio Código (Brasil, 1940). O módulo `PrazosPenas.lean` representa a função de prazos em meses inteiros, de 36 a 240 meses, conforme seis faixas. A unidade inteira permite que as desigualdades sejam demonstradas exatamente, sem cálculo com números de ponto flutuante.

Sob esse domínio, o teorema `cp_prescricao_monotona` prova que, se a pena máxima modelada não diminui, o prazo tabular também não diminui. `cp_prescricao_particao_exata` estabelece que toda saída pertence às seis durações definidas; `cp_prescricao_cliff_4anos` demonstra, especificamente, que entradas de 48 e 49 meses produzem prazos de 96 e 144 meses, respectivamente. A tabela formal é monotônica, mas não contínua: a mudança de faixa no modelo altera o resultado discretamente. A prova universal da monotonicidade é mais informativa sobre o comportamento da função do que a mera conferência de um único exemplo.

A identificação de fronteiras pode auxiliar a revisão de novas regras que pretendam alterar limites ou prazos, uma vez definidas as unidades e condições de aplicação. Contudo, a modelagem não calcula o prazo efetivo de um processo penal. A data dos fatos, marcos iniciais e interruptivos, exceções e regras especiais não são representados nessa função. O teorema relativo à redução pela metade do prazo estabelece limites matemáticos de 18 a 120 meses para a operação sobre a função, não a incidência da hipótese legal. O art. 115 do Código Penal foi alterado pela Lei nº 15.160/2025, que inseriu exceção relativa a crimes envolvendo violência sexual contra a mulher (Brasil, 2025a). A regra de redução não pode ser aplicada indistintamente a partir do teorema, que não modela essa exceção nem as condições pessoais e temporais. A atualização normativa evidencia a necessidade de tratar separadamente correspondência jurídica e verificação matemática.

O módulo `CivilPenal.lean` também prova, sobre a função mínimo entre soma de penas e 480 meses, que a saída não supera o teto e é estritamente inferior à soma quando esta excede 480 (`cp_art75_respeita_teto`, `cp_art75_reduz_excesso`). É uma propriedade do modelo associado ao art. 75 do CP, não um cálculo da pena aplicada ou do tempo efetivo de cumprimento, que dependem do regime e de circunstâncias do caso.

A sucessão legítima constitui exemplo complementar de partição. Na hipótese de sucessão intestada em que o cônjuge concorre exclusivamente com n descendentes comuns, em regime que admite concorrência e sem circunstâncias modificadoras da partilha, o modelo associa ao art. 1.832 do CC a reserva de um quarto para o cônjuge quando n ≥ 4. Os teoremas `cc_art1832_soma_quotas_reserva_um_quarto` e `cc_art1832_reserva_protege_conjuge` verificam as relações inteiras n + 3n = 4n e 4 < n + 1 nesse domínio. A primeira representa a soma das quotas com denominador 4n; a segunda mostra que 1/4 supera 1/(n+1). Ilustrativamente, para quatro descendentes, a quota representada é 1/4 para o cônjuge e 3/16 para cada descendente; para cinco, 1/4 e 3/20. Com um, dois ou três descendentes, a partilha igualitária do exemplo original resulta em 1/2, 1/3 e 1/4 por participante, respectivamente. As últimas três frações são ilustrações, não uma partição geral provada de todos os regimes sucessórios. A formalização exige validação das hipóteses de concorrência, não decide a partilha de um espólio concreto.

## 5.4 Transição previdenciária: divergências de especificação

A EC nº 103/2019 instituiu múltiplas regras de transição, cujas condições incluem distintos critérios de filiação, idade, contribuição, forma de cálculo de benefício e hipóteses específicas (Brasil, 2019). Essa multiplicidade oferece um caso instrutivo para examinar a adequação de modelos quantitativos.

No módulo `PrevidenciaEC103.lean`, o tempo adicional associado ao pedágio de 50% é modelado por $f + \lfloor f/2 \rfloor$, e o tempo associado ao pedágio de 100% por 2f, onde f é o número natural de meses faltantes para atingir um tempo mínimo de contribuição na data de referência. Os teoremas demonstram que a primeira expressão não excede a segunda e que é estritamente menor quando f ≥ 2. O resultado decorre da aritmética inteira das funções, independentemente da elegibilidade de um segurado. Interpretá-lo como a possibilidade de aposentadoria necessariamente mais cedo exigiria hipóteses adicionais.

Há uma terceira função no módulo, que seleciona a primeira expressão para f ≤ 24 e a segunda para f > 24. Um teorema calcula as saídas de 36 e 50 meses, respectivamente, para entradas 24 e 25, isto é, uma diferença de 14 meses no modelo. O art. 17, porém, utiliza como condição inicial, entre outras, tempo de contribuição superior a 28 anos para mulher ou 33 para homem, relativamente a mínimos de 30 e 35 anos. Numa representação exata do tempo faltante, isso corresponde a uma falta inferior a dois anos, e não a dois anos inclusive. Ademais, o art. 20, ao tratar de outra regra de transição, exige condições cumulativas independentes; na regra geral, incluem idades de 57 e 60 anos, além de requisitos próprios para certas categorias. Não está demonstrada uma passagem automática de quem não satisfaz o art. 17 para o art. 20.

A Tabela 3 expõe uma divergência de fronteira entre o modelo e a leitura preliminar da norma. Não se propõe aqui corrigir a implementação jurídica sem revisão especializada. Deve-se estabelecer previamente o domínio de elegibilidade, a unidade de contagem temporal e o tratamento de frações. Divisão inteira de meses, embora conveniente matematicamente, pode truncar frações juridicamente importantes.

Tabela 3 – Comparação de premissas para o pedágio: exemplo de fronteira no modelo depositado.

| Falta f (meses inteiros) | Saída da função Lean (meses) | Limite da interpretação |
|:---|---:|:---|
| 23 | 34 | Divisão inteira trunca meio mês; demais condições não verificadas |
| 24 | 36 | Condição inicial estrita do art. 17 não está representada |
| 25 | 50 | A função seleciona 100%, mas não verifica elegibilidade ao art. 20 |

Fonte: elaboração dos autores, a partir de `mesesAdicionaisPedagio` e `ec103_cliff_pedagio50` e do cotejo com os arts. 17 e 20 da EC nº 103/2019. Valores são saídas aritméticas da definição preservada, não orientações previdenciárias.

Também se observou uma divergência entre implementações do coeficiente do art. 26. O script em Python `ec103_dominance.py` limita o coeficiente calculado a 100%, enquanto a função `coeficienteArt26` de Lean não inclui esse limite. No domínio inteiro simplificado de ambas, para a base feminina de 15 anos e 36 anos de contribuição, as próprias expressões conduzem, respectivamente, a 100 e 102 pontos percentuais. Não foi realizada nova campanha de equivalência. Para resolver a divergência, é necessário distinguir os limites monetários da média e do benefício, a fórmula percentual, suas hipóteses de aplicação, regimes e exceções, conforme os parágrafos pertinentes do art. 26. A leitura da emenda, isoladamente, não autoriza oferecer aqui uma decisão sobre o valor efetivo de benefício.

Outras propriedades do módulo merecem ser preservadas. Nas funções gerais dos arts. 15 e 16, em 2026, 93/103 pontos e os mínimos de 30/35 anos de contribuição (mulher/homem) implicam idade aritmética superior a 59,5/64,5 anos; aos 65 anos, um homem com menos de 38 anos de contribuição não atinge 103 pontos no modelo. Nos pontos de referência adotados, a expressão do coeficiente produz 90% para 30/35 anos, 80% para 25/30 anos de contribuição dos professores e 100% para 35/40 anos. A comparação com os 100% da média na hipótese do art. 26, § 3º, I, associada ao art. 20, não equipara as condições de elegibilidade, não mede retorno atuarial e não demonstra tratamento juridicamente inadequado do magistério.

O depósito original contém ainda uma exploração discreta da elegibilidade simplificada em 2026 (script `ec103_dominance.py`, resultado histórico `data/ec103_dominance.json`). Na grade de 532 pares inteiros idade (52–70) × contribuição (15–42) por sexo, 322 combinações femininas e 178 masculinas atendem a pelo menos uma das três condições codificadas. Desse total, somente idade (art. 18): 135/120; idade progressiva sem pontos: 6/6; pontos sem progressiva: 44/10; ambas: 137/42 (mulheres/homens). As restantes 210/354 não satisfazem as condições da grade. A saída histórica é preservada como exemplo de comparação de predicados, não como resultado da revisão documental, estimativa populacional ou prova de dominância jurídica: a grade inclui trajetórias contributivas inviáveis, presume condição de filiação, não tem pesos demográficos e usa coeficiente limitado a 100%. Os predicados e a especificação comum Python–Lean continuam pendentes de validação.

O mesmo módulo demonstra uma propriedade aritmética mais geral relacionada ao descarte de contribuições. Se S é a soma de n contribuições não negativas, n ≥ 2, e uma contribuição x satisfaz x ≤ S e nx < S, o teorema `descarte_aumenta_media` demonstra a desigualdade (S − x)n > S(n − 1). A multiplicação cruzada permite concluir que a média após a exclusão de uma contribuição abaixo da média inicial é maior. A consequência matemática é válida para as hipóteses apresentadas. O § 6º do art. 26, contudo, condiciona a exclusão à manutenção de tempo mínimo de contribuição e impede a utilização do tempo descartado para finalidades ali indicadas. O resultado sobre a média não demonstra que o benefício, que pode envolver coeficiente, teto e outros critérios, aumentará.

Esse caso evidencia por que é produtivo manter a divergência de especificação visível. As provas existentes não são contestadas por uma conclusão jurídica distinta: elas respondem a perguntas sobre as funções efetivamente definidas. O problema que emerge é a correspondência dessas funções com a regra que se pretendia modelar. Em vez de tomar a compilação como garantia de equivalência normativa, o estudo explicita a necessidade de especificação comum e de validação de fronteiras por especialistas. Uma regra com consequências distributivas não deve ser apresentada como formalmente verificada para fins de aplicação se seus requisitos de incidência e de cálculo ainda não foram delimitados.

## 5.5 Transição tributária: invariante de fatores

A transição instituída pela EC nº 132/2023 e a regulamentação da reforma dos tributos sobre consumo pela LC nº 214/2025 envolvem parâmetros temporais e regimes distintos (Brasil, 1988; 2025b). O módulo `TributarioLC214.lean` representa, para cada ano, dois fatores inteiros: a entrada do IBS e a fração remanescente do ICMS/ISS. Na representação, até 2028 os fatores são 0 e 100; de 2029 a 2032 o primeiro cresce em dez pontos percentuais por ano a partir de 10, enquanto o segundo decresce complementarmente; a partir de 2033 são 100 e 0. A modelagem remete ao cronograma constitucional de transição (ADCT, especialmente arts. 128 e 129), sem representar toda a disciplina de alíquotas e incidência.

O teorema `lc214_transicao_soma_sempre_100` prova que os dois fatores somam 100 para qualquer ano natural. Essa é uma propriedade estrutural das funções: estabelece a complementaridade aritmética em todos os ramos temporais, inclusive fora do período de transição. Pode ser usada como verificação de coerência de uma parametrização, por exemplo, caso uma alteração futura proponha mudanças nos fatores e nos anos de corte.

A soma dos fatores não demonstra que a carga tributária total permaneça constante, que não haja dupla incidência ou que inexista lacuna normativa. Alíquotas de referência, bases, créditos, exceções, regras dos regimes e outras condições não fazem parte das duas funções. Mesmo a correspondência integral entre o cronograma representado e a disciplina constitucional e infraconstitucional deve ser examinada por especialista. Apresentar o invariante com esse alcance restrito preserva o significado da prova e evita transformar uma identidade aritmética em conclusão sobre o sistema tributário.

Além dessa propriedade, as funções binárias sobre os anos de vigência modelada de PIS/Cofins e CBS plena permitem demonstrar `lc214_transicao_federal_sem_vacuo`: cada ano natural satisfaz exatamente um dos dois predicados definidos. Isso não comprova a ausência de lacuna normativa real. Em `AdctTransicao.lean`, três teoremas sobre o Fundeb comparam parâmetros dos arts. 212-A, V, da CF e 60 do ADCT: 10 + 10,5 + 2,5 = 23 pontos percentuais, crescimento estrito nos seis valores do cronograma e igualdade do sexto valor a 23%. O mesmo módulo prova que a retenção modelada do IBS é positiva e não supera 90% entre 2029 e 2077; os valores de fronteira são 80% em 2032, 90% em 2033, 88% em 2034, 2% em 2077 e zero em 2078. São verificações aritméticas de parâmetros de transição, não atestados de repasse efetivo, de constitucionalidade ou de correção financeira.

O caso do nanoempreendedor acrescenta uma descontinuidade: no modelo associado ao art. 26 da LC nº 214/2025, com teto MEI parametrizado em R$ 81.000 e fração de 1/2, o limiar é R$ 40.500; considerando um quarto da receita bruta de aplicativos no modelo, em referência ao art. 26, § 10, na redação da LC nº 227/2026 (Brasil, 2026b), o corte bruto é R$ 162.000. Sob as hipóteses artificiais de alíquota nominal de 26%, incidência sobre receita integral acima ou no limiar e ausência de créditos ou enquadramentos alternativos, `lc214_cliff_nanoempreendedor_26pct` prova saídas R$ 0 para R$ 40.499 e R$ 10.530 para R$ 40.500. A alíquota é ilustrativa, a incidência integral é premissa não validada e não se trata de cálculo de tributo devido. Predicados sobre responsabilidade do tomador e crédito (arts. 24, 26 e 47) igualmente expressam propriedades condicionais: no modelo, receita no limiar ou acima, não adesão ao MEI e falta de documento idôneo ativam o predicado de solidariedade; ausência de extinção do débito ou perda do bem zeram o crédito representado. Esses exemplos são relevantes para revisão de especificações e casos de fronteira, mas demandam exame da legislação complementar superveniente e das exceções antes de qualquer aplicação jurídica.

## 5.6 Síntese da evidência formal

Na versão revisada, o catálogo constitucional contém 3.436 entradas, correspondentes às ocorrências da AST. Na versão depositada eram 3.434; a projeção revisada recuperou duas alíneas do inciso I do art. 77 do ADCT. O catálogo e a AST foram cotejados campo a campo e a referência ao hash foi verificada. Esse resultado é de integridade da projeção documental, distinto das propriedades jurídicas ou matemáticas das regras.

O acervo Lean contém 57 teoremas, distribuídos nos módulos de processo legislativo (10), catálogo (1), competências federativas (2), transições do ADCT (9), prazos e penas (9), civil e penal (5), previdência (10) e tributação (11). No módulo de competências, os dois enunciados verificam consequências diretas da classificação de matérias e da delegação por lei complementar, sem decidir a competência concreta para legislar. O catálogo contém uma propriedade de tamanho. O registro de compilação indica 35 tarefas concluídas; a inspeção das dependências dos enunciados identificou 32 teoremas sem axiomas reportados e 25 com axiomas padrão admitidos pelo ambiente: 15 com `propext` e `Quot.sound`, cinco somente com `propext` e cinco com `propext`, `Quot.sound` e `Classical.choice`. Nenhum dos 57 apresenta dependência de `sorryAx`. Assim, há evidência de verificação das provas presentes, mas o número de declarações não corresponde a 57 descobertas jurídicas, nem indica a cobertura formal do conjunto dos diplomas.

A natureza dos teoremas varia. Alguns verificam fatos elementares de aritmética ou expressam restrições já presentes na definição; outros demonstram propriedades para todos os valores do domínio, como monotonicidade, limites ou relações entre regras. Há ainda consequências quantitativas que merecem especial atenção por envolverem mudanças de regime, como a comparação entre funções previdenciárias e a complementaridade temporal dos fatores tributários. A seleção de casos privilegia a informação produzida pela propriedade e a possibilidade de explicitar suas premissas, não uma contagem de demonstrações. A validade de uma prova não depende de uma expectativa de relevância jurídica; a relevância jurídica, por sua vez, depende de como se justificam as premissas.

# 6 Discussão

## 6.1 O que a análise computacional acrescenta à técnica legislativa

O resultado da abordagem documental indica que uma representação de ocorrências rastreáveis permite localizar aspectos que merecem revisão sem confundir a identidade de um endereço com a identidade do texto que o ocupa. A existência de transcrições em atos modificadores e de versões apresentadas em uma mesma página ilustra por que conhecer a estrutura e a proveniência é tão importante quanto reconhecer expressões de referência. Para a revisão de um texto legislativo, preservar candidatos em situação ambígua é mais útil do que obter arbitrariamente um único destino, porque a decisão permanece suscetível de exame.

Uma aplicação plausível é a preparação de fichas de revisão para equipes de técnica legislativa. Em vez de apresentar ao revisor uma lista de erros já julgados, cada ficha poderia indicar o trecho, a fonte arquivada, os possíveis alvos, a regra computacional acionada e a informação ainda necessária. Fichas relativas a saltos de numeração demandariam, por exemplo, distinguir omissões da apresentação, alterações pretéritas e casos que efetivamente exigiriam alteração redacional. Fichas relativas a remissões deveriam separar ausência no índice local, marcas editoriais e possíveis alvos concorrentes. A classificação humana, posteriormente registrada, poderia retroalimentar critérios de triagem. Trata-se de uma possibilidade de uso, não de uma avaliação realizada em ambiente institucional.

Mesmo no caso de uma regra elementar, como a identificação de parágrafo único coexistindo com parágrafos numerados, a análise demanda o documento e o contexto pertinente. Se o texto HTML justapõe uma redação anterior e a atual, a coexistência pode ser um efeito do modo de compilação. Se o erro decorrer da atribuição hierárquica ao artigo precedente, não há sequer evidência de inadequação do texto. A identificação rastreável permite distinguir esses cenários antes de examinar uma hipótese de intervenção no ato normativo.

Os resultados previamente reportados de diferente quantidade de achados entre diplomas devem ser lidos à luz dessas unidades e contextos. O caso da CLT, com forte incidência de termos relativos a instituições e unidades monetárias por regras lexicais, não justifica classificar o diploma como juridicamente mais inconsistente. Demonstra que vocabulário e contexto histórico são fatores que afetam a produção de alertas. Uma equipe pode aproveitar essa informação para organizar a revisão, mas a prioridade jurídica dos casos depende da matéria, da importância do dispositivo, de sua aplicabilidade e da avaliação competente.

A análise de grafos permite identificar agrupamentos de artigos com relações textuais recíprocas e selecionar conjuntos de textos para leitura. Não equivale à análise de dependência entre comandos normativos; dois artigos podem citar-se legitimamente, inclusive para definir regimes complementares. A informação topológica pode ser um recurso para navegação, revisão de impacto documental e seleção de contextos de leitura. Para sustentar uma aplicação institucional específica, seria necessário medir sua utilidade em comparação com práticas de revisão existentes, o que não foi realizado.

A leitura dos autores no manuscrito do projeto oferece exemplos de questões especializadas na CLT: arts. 487, I (aviso prévio), 234, parágrafo único, e 61, § 2º (remuneração de horas extraordinárias e regimes especiais), 413, I (limite semanal e cláusula de adaptação), 192 (base de cálculo de insalubridade) e 503 (redução de salário e negociação coletiva). Não são seis achados jurídicos confirmados, nem constituem amostra de validação do verificador. A EC nº 141/2026 alterou o art. 7º, XIII, da CF; a etapa de 42 horas semanais em dezembro de 2026 constitui contexto temporal que deve ser distinguido do corte documental dos diplomas centrais (Brasil, 2026a). O modelo depositado de jornada representa as fases 44, 42 e 40 horas. Os teoremas que ordenam as constantes literais 8 e 30 dias, 25% e 50%, e 48 horas frente aos três limites modelados não demonstram aplicabilidade a cada regime, nem que uma referência textual seja automaticamente inválida. A pertinência de cada comparação, inclusive regras intertemporais, negociação e jurisprudência, permanece aberta à análise especializada.

O Apêndice B reúne sete questões qualitativas do estudo original de alcance similar, incluindo cláusulas abertas e responsabilidade condicionada. Elas têm natureza exploratória, distinguem-se dos candidatos gerados por regras determinísticas e não sustentam contagem de omissões, estimativa de insegurança jurídica ou confirmação de invalidade.

## 6.2 Da propriedade demonstrada à correspondência jurídica

Na abordagem formal, uma contribuição distinta consiste em revelar consequências de uma especificação matemática que seriam difíceis de controlar em redação extensa, especialmente quando envolve condições combinadas. A propriedade de monotonicidade da função penal sugere, por exemplo, um critério que pode ser examinado em propostas de alteração das faixas. O invariante de soma dos fatores tributários exemplifica uma restrição estrutural verificável em todo o domínio definido, enquanto a divergência previdenciária demonstra que muitas escolhas relevantes situam-se antes da construção de uma prova.

Uma formalização de regra deve declarar, no mínimo, os objetos a que se refere, o domínio e a unidade das variáveis, a redação normativa de referência, as condições de aplicação, as simplificações e a propriedade cuja demonstração se deseja. A ausência dessas informações dificulta identificar se um teorema se aplica a uma questão prática. Por exemplo, selecionar um ramo de função em função dos meses faltantes não representa automaticamente todos os requisitos de elegibilidade de uma regra de transição; limitar um coeficiente também não equivale a limitar o valor monetário de um benefício. Esses são problemas de especificação e de correspondência, distintos da validade aritmética dos enunciados.

No plano do Direito, vigência, validade e eficácia não se confundem. A existência de uma redação no documento compilado, ou sua marca editorial, não determina por si só sua posição no ordenamento, suas restrições temporais ou a incidência sobre um caso. A análise constitucional e a interpretação de remissões podem exigir fontes e razões que não estão presentes na AST. No plano computacional, por sua vez, a consistência interna de um modelo significa que propriedades específicas podem ser demonstradas no sistema formal utilizado; não equivale à inexistência de contradições em todo o universo de normas. A prova não deve receber um alcance além do enunciado.

A estrutura das quatro dimensões permite explicitar o papel dos especialistas ao longo do trabalho, e não apenas na confirmação de resultados ao final. A leitura dos casos documentais exige critérios que distingam fenômeno editorial, referência histórica, construção sintática e problema normativo. A especificação de modelos requer a definição do regime, do intervalo temporal, das exceções e do domínio. A apreciação de eventual consequência jurídica demanda ainda fontes e argumentos pertinentes à questão. A colaboração entre pesquisadores de Computação e de Direito é, portanto, condição para ampliar o alcance do método, e não um procedimento dispensável diante da execução determinística ou da compilação de provas.

A abordagem estudada não confere automaticamente segurança jurídica. A expressão é inadequada como resultado quantitativo decorrente do número de achados ou teoremas. Sua utilidade potencial está em permitir que determinadas alegações sejam conferidas, contestadas e revistas com evidências explícitas. Sob essa perspectiva, registrar que uma referência não pôde ser resolvida ou que duas implementações divergem é um resultado útil mesmo se nenhuma irregularidade jurídica for confirmada. A transparência sobre a incerteza é parte do valor metodológico.

## 6.3 Limitações e avaliação futura

Há limites em cada dimensão. A fonte representa um recorte de compilações e não um levantamento de todas as publicações e redações históricas. A classificação de blocos, os padrões de remissões, o vocabulário e o reconhecimento de notas editoriais são incompletos. As hipóteses assumidas na formação de grafos limitam a interpretação das conexões. Os modelos formais abrangem regras selecionadas, por vezes em domínios simplificados, e não foram obtidos por tradução automática do texto. A verificação das provas e os testes de regressão não constituem evidência de correspondência jurídica integral. Os casos tributário e previdenciário merecem, em particular, revisão da especificação antes de qualquer utilização operacional.

A cobertura do corpus é intencional e a temporalidade dos documentos é fixada pelo acervo. Se o portal alterar a formatação ou o conteúdo, os índices físicos podem mudar. Pesquisas futuras podem adotar identificadores interoperáveis e representação explícita de versões e seus intervalos temporais, preservando o vínculo com a fonte. Isso requer decisões metodológicas; não está implementado na revisão aqui relatada.

Não se dispõe de rotulagem especializada suficiente para estimar a capacidade de detecção. Para avaliar a precisão das categorias, seria necessário definir o que constitui um achado pertinente, uma unidade de exame e critérios de decisão para cada natureza de registro. Uma revisão independente de candidatos, preferencialmente com dois avaliadores e resolução de discordâncias, permitiria distinguir utilidade documental e confirmação jurídica. Avaliar falsos negativos exigiria uma estratégia diferente: formar uma amostra independente da saída do verificador e examinar manualmente possíveis casos não sinalizados. Como determinadas irregularidades podem ser raras, uma amostra reduzida sem casos positivos não justificaria concluir sensibilidade elevada. O planejamento deve prever estratificação, registros de julgamento e intervalos de incerteza adequados ao desenho.

Um conjunto prospectivo de mutações poderia avaliar a capacidade de reconhecer alterações artificiais especificadas, com operadores, sementes e casos de controle previamente registrados. Esse resultado teria significado de capacidade sob alterações sintéticas, distinto da detecção de irregularidades reais. A comparação de implementações de uma mesma regra quantitativa, como as expressões previdenciárias, exigiria especificação comum validada, unidades compatíveis e testes de fronteira em pontos de mudança de regime. Essas avaliações são pertinentes para uma etapa posterior. Não são apresentadas aqui como executadas, e não constituem condição para demonstrar as propriedades matemáticas dos modelos já definidos.

O alcance das contribuições sustentadas é, portanto, delimitado: extração e representação contextual em um corpus fixado, triagem determinística com trilha verificável, exame descritivo de suas saídas e demonstração de propriedades condicionais dos modelos. A literatura de regras como código e de padrões documentais indica possíveis direções de evolução, mas não permite inferir eficácia desta implementação em processos legislativos reais. Para tanto, a avaliação deveria considerar tanto desempenho computacional quanto pertinência e utilidade para revisores especializados, em condições de uso definidas.

# 7 Conclusão

O trabalho investigou formas computacionais complementares de apoiar a análise da legislação brasileira. A primeira estrutura textos compilados, distingue ocorrências de endereços lógicos e explicita candidatos de remissão; a segunda demonstra propriedades de modelos selecionados. Nos oito diplomas examinados, foram obtidas 17.740 ocorrências nativas e 365 registros de achados, incluindo 23 consultas com múltiplos candidatos. As contagens descrevem a saída de um procedimento rastreável, e não a frequência de irregularidades jurídicas. A comparação de versões sobre o mesmo corpus evidencia os efeitos das escolhas de representação e resolução.

Os estudos de caso mostram que propriedades de ordem entre quóruns, monotonicidade de prazos, relações aritméticas da previdência e invariantes de uma transição tributária podem ser verificadas com rigor relativamente às premissas formalizadas. Mostram também que uma prova correta pode responder a uma especificação inadequada ou limitada, como ocorre na comparação de condições de transição previdenciária. A correspondência com as normas deve ser examinada separadamente.

A distinção entre integridade documental, correção representacional, verificação matemática e correspondência jurídica constitui a estrutura de interpretação da contribuição. Os resultados respondem às perguntas de pesquisa no recorte estudado: a identidade contextual torna a triagem auditável; as provas delimitam consequências de modelos; nenhuma dessas operações dispensa o juízo especializado. O trabalho não estima precisão ou sensibilidade nem confirma a validade jurídica de achados. A agenda futura inclui validação independente, especificações jurídicas de fronteira e comparação de implementações, preservando a transparência das hipóteses e dos limites. Essa orientação permite que a Computação contribua para a técnica legislativa como instrumento de revisão e explicitação de propriedades, sem substituir as atribuições próprias da análise jurídica.

**Disponibilidade dos artefatos.** O acervo original do projeto está disponível em [github.com/leolca/lean-br-law](https://github.com/leolca/lean-br-law) (Freitas et al., 2026). Os resultados principais provêm do acervo de execução da revisão identificada na seção 3.1, cujo código foi incorporado integralmente no commit público indicado. Os arquivos em data/ continuam a representar o depósito histórico, e não as saídas do esquema revisado. O histórico isolado, as saídas fixadas, as instruções de reprodução e a identificação dos arquivos de entrada estão no acervo de pesquisa preservado pelos autores.

# Apêndice A – Indicadores computacionais complementares

Tabela 4 – Estrutura e grafo interno por diploma na revisão (ocorrências de artigos; marcas editoriais de unidades nativas; pares dirigidos; componentes fortemente conexas não triviais; saltos máximos no DAG condensado).

| Diploma | Artigos | Marcadas | Arestas | CFC (maior) | Saltos |
|:---|---:|---:|---:|---:|---:|
| CF/ADCT | 428 | 54 | 402 | 2 (32) | 8 |
| CC | 2.083 | 92 | 213 | 0 (–) | 3 |
| CP | 434 | 60 | 94 | 1 (2) | 4 |
| CLT | 1.027 | 266 | 187 | 1 (2) | 3 |
| CTN | 231 | 23 | 46 | 0 (–) | 4 |
| Lei nº 8.213/1991 | 178 | 84 | 80 | 4 (3) | 6 |
| EC nº 103/2019 | 36 | 0 | 19 | 1 (2) | 1 |
| LC nº 214/2025 | 580 | 51 | 1.060 | 17 (27) | 13 |
| **Total** | **4.997** | **630** | **2.101** | **26** | – |

Fonte: elaboração dos autores, `revision_summary.json` e `deep_checks_summary.json`. Alvos em nível de artigo marcados e ainda citados: 2 CF/ADCT, 1 CC, 6 CLT, 3 CTN; zero nos demais. A marca editorial não corresponde necessariamente a juízo de revogação.

Tabela 5 – Padrões lexicais por diploma: ocorrências nativas com padrão de lei complementar no texto bruto e após mascaramento; correspondências limpas; prazos em dias sem qualificação reconhecida e qualificados como úteis.

| Diploma | LC bruto | LC limpo | Matches LC | Dias sem qualif. | Dias úteis |
|:---|---:|---:|---:|---:|---:|
| CF/ADCT | 139 | 136 | 139 | 29 | 1 |
| CC | 3 | 2 | 2 | 53 | 0 |
| CP | 4 | 0 | 0 | 1 | 0 |
| CLT | 0 | 0 | 0 | 24 | 0 |
| CTN | 198 | 2 | 2 | 1 | 0 |
| Lei nº 8.213/1991 | 33 | 4 | 4 | 7 | 0 |
| EC nº 103/2019 | 7 | 7 | 7 | 0 | 0 |
| LC nº 214/2025 | 1.259 | 641 | 671 | 1 | 0 |
| **Total** | **1.643** | **792** | **825** | **116** | **1** |

Fonte: elaboração dos autores, `agregacoes_R1.csv` e `deep_checks_summary.json`. As duas primeiras colunas medem dispositivos com ao menos um padrão; as demais medem correspondências de expressões regulares. Não são contagens de delegações ou lacunas.

# Apêndice B – Questões qualitativas para revisão especializada

Os exemplos, provenientes da leitura exploratória do grupo, ilustram diferentes dificuldades de especificação. Não são parte de uma avaliação estatística nem atestam lacunas, risco efetivo ou situação jurídica presente.

Tabela 6 – Questões qualitativas para revisão especializada.

| Dispositivo | Questão a examinar | Limite da evidência |
|:---|:---|:---|
| LC 214, arts. 24 e 26 | Sujeição passiva, limiar e documento fiscal | Premissas do predicado devem ser validadas; não demonstra responsabilidade efetiva. |
| LC 214, art. 47 | Extinção do débito, estorno e sinistros | Modelo simplificado do crédito; regimes e exceções não exauridos. |
| LC 214, arts. 22 e 97 | Plataformas digitais e remessas internacionais | Leitura exploratória; delimitar destinatário e condições de solidariedade. |
| CTN, art. 116, parágrafo único | Procedimento de desconsideração e ADI 2.446 | Conferir regulamentação e jurisprudência; não concluir ausência de lei aplicável. |
| CF, art. 7º, XXVII | Proteção em face da automação | Verificar alcance da reserva legal e normas protetivas existentes. |
| CLT, art. 2º, §§ 2º e 3º, e art. 448-A | Grupo econômico e sucessão | Distinguir os regimes; não inferir solidariedade geral ou frequência de litígios. |
| CC, art. 927, parágrafo único | Critério de atividade de risco | Cláusula aberta exige interpretação; não é defeito documental. |

Fonte: elaboração dos autores, exemplos do manuscrito original e da versão pública, com delimitação das hipóteses.

# 8 Referências

ALBUQUERQUE, H. O. et al. UlyssesNER-Br: a corpus of Brazilian legislative documents for named entity recognition. In: INTERNATIONAL CONFERENCE ON COMPUTATIONAL PROCESSING OF THE PORTUGUESE LANGUAGE (PROPOR), 2022. *Proceedings [...]*. Springer, 2022. DOI: [10.1007/978-3-030-98305-5_1](https://doi.org/10.1007/978-3-030-98305-5_1).

BRASIL. *Decreto-Lei nº 2.848, de 7 de dezembro de 1940*. Código Penal. Brasília, DF: Presidência da República. Texto compilado. Disponível em: <https://www.planalto.gov.br/ccivil_03/decreto-lei/del2848compilado.htm>. Acesso em: 18 dez. 2026.

BRASIL. *Decreto-Lei nº 5.452, de 1º de maio de 1943*. Aprova a Consolidação das Leis do Trabalho. Rio de Janeiro: Presidência da República. Texto compilado. Disponível em: <https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452compilado.htm>. Acervo de dez. 2026.

BRASIL. *Lei nº 5.172, de 25 de outubro de 1966*. Código Tributário Nacional. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l5172compilado.htm>. Acervo de dez. 2026.

BRASIL. [Constituição (1988)]. *Constituição da República Federativa do Brasil de 1988*, incluindo o Ato das Disposições Constitucionais Transitórias. Brasília, DF: Presidência da República. Texto compilado. Disponível em: <https://www.planalto.gov.br/ccivil_03/constituicao/constituicaocompilado.htm>. Acesso em: 18 dez. 2026.

BRASIL. *Lei nº 8.213, de 24 de julho de 1991*. Dispõe sobre os Planos de Benefícios da Previdência Social e dá outras providências. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/l8213cons.htm>. Acervo de dez. 2026.

BRASIL. *Lei Complementar nº 95, de 26 de fevereiro de 1998*. Dispõe sobre a elaboração, a redação, a alteração e a consolidação das leis. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp95.htm>. Acesso em: 18 dez. 2026.

BRASIL. *Lei nº 10.406, de 10 de janeiro de 2002*. Institui o Código Civil. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm>. Acervo de dez. 2026.

BRASIL. *Emenda Constitucional nº 103, de 12 de novembro de 2019*. Altera o sistema de previdência social e estabelece regras de transição e disposições transitórias. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc103.htm>. Acesso em: 18 dez. 2026.

BRASIL. *Decreto nº 12.002, de 22 de abril de 2024*. Estabelece normas para elaboração, redação, alteração e consolidação de atos normativos. Brasília, DF: Presidência da República. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2024/decreto/d12002.htm>. Acesso em: 18 dez. 2026.

BRASIL. *Lei nº 15.160, de 3 de julho de 2025*. Altera o Código Penal. Brasília, DF: Presidência da República, 2025a. Disponível em: <https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15160.htm>. Acesso em: 18 dez. 2026.

BRASIL. *Lei Complementar nº 214, de 16 de janeiro de 2025*. Institui o Imposto sobre Bens e Serviços (IBS), a Contribuição Social sobre Bens e Serviços (CBS) e o Imposto Seletivo (IS). Brasília, DF: Presidência da República, 2025b. Texto compilado. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm>. Acesso em: 18 dez. 2026.

BRASIL. *Emenda Constitucional nº 141, de 16 de outubro de 2026*. Brasília, DF: Presidência da República, 2026a. Disponível em: <https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc141.htm>. Acesso em: 18 dez. 2026.

BRASIL. *Lei Complementar nº 227/2026*. Brasília, DF: Presidência da República, 2026b. Disponível em: <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp227.htm>. Acesso em: 18 dez. 2026.

DE MOURA, Leonardo; ULLRICH, Sebastian. The Lean 4 theorem prover and programming language. In: INTERNATIONAL CONFERENCE ON AUTOMATED DEDUCTION (CADE-28), 2021. *Proceedings [...]*. Cham: Springer, 2021. p. 625–635. DOI: [10.1007/978-3-030-79876-5_37](https://doi.org/10.1007/978-3-030-79876-5_37).

FREITAS, Antonio Evangelista de et al. *Lean-BR-Law: formal verification and structural linting of Brazilian federal law*. GitHub, 2026. Disponível em: <https://github.com/leolca/lean-br-law>. Versão original: commit b1aead7f1c5b11a6771633b7bd566ec4da7ba613; integração revisada: commit 78de3bb849f3afae9f808c00a1ad428a3e10c05c.

LEXIFINA. *Lean-US-Law: formally detecting logical errors in US law*. 2026. Texto técnico do projeto. Disponível em: <https://lexifina.com/blog/logical-errors-in-us-law>. Consultado em dez. 2026.

LUZ DE ARAUJO, P. H. et al. LeNER-Br: a dataset for named entity recognition in Brazilian legal text. In: INTERNATIONAL CONFERENCE ON COMPUTATIONAL PROCESSING OF THE PORTUGUESE LANGUAGE (PROPOR), 2018. *Proceedings [...]*. Springer, 2018. p. 313–323. Disponível em: <https://teodecampos.github.io/LeNER-Br/>.

MELO JÚNIOR, José Eustáquio de; OLIVEIRA, Gustavo Paschoal Teixeira de Castro. Contributos da Legística para a elaboração do marco legal da inteligência artificial no Brasil. *Revista de Informação Legislativa*, Brasília, DF, v. 60, n. 237, p. 99–114, 2023. Disponível em: <https://www12.senado.leg.br/ril/edicoes/60/237/ril_v60_n237_p99>.

MERIGOUX, Denis; CHATAING, Nicolas; PROTZENKO, Jonathan. Catala: a programming language for the law. *Proceedings of the ACM on Programming Languages*, v. 5, ICFP, art. 77, p. 1–29, 2021. DOI: [10.1145/3473582](https://doi.org/10.1145/3473582).

MOHUN, James; ROBERTS, Alex. *Cracking the code: rulemaking for humans and machines*. Paris: OECD Publishing, 2020. OECD Working Papers on Public Governance, n. 42. DOI: [10.1787/3afe6ba5-en](https://doi.org/10.1787/3afe6ba5-en).

OASIS. *Akoma Ntoso version 1.0: LegalDocML XML standard*. 2018. Disponível em: <https://www.oasis-open.org/standard/akn-v1-0/>.

OASIS. *LegalRuleML core specification version 1.0*. OASIS Standard, 2021. Disponível em: <https://www.oasis-open.org/standard/legalruleml-core-specification-version-1-0-oasis-standard/>.

OPENFISCA. *OpenFisca documentation*. [S. l.], [s.d.]. Disponível em: <https://openfisca.org/doc/>.

SENADO FEDERAL. *Projeto LexML Brasil: apresentação*. Brasília, DF: Senado Federal, [s.d.]. Disponível em: <https://projeto.lexml.gov.br/documentacao/Apresentacao.pdf>.

SERGOT, M. J. et al. The British Nationality Act as a logic program. *Communications of the ACM*, v. 29, n. 5, p. 370–386, 1986. DOI: [10.1145/5689.5920](https://doi.org/10.1145/5689.5920).

[^1]: Graduado em Direito, especialista em Direito Eletrônico e Doutor em Engenharia de Materiais pela Universidade Federal de Ouro Preto (REDEMAT/UFOP, Ouro Preto, MG, Brasil). Professor do Departamento de Tecnologia em Engenharia Civil, Computação, Automação, Telemática e Humanidades (DTECH) da Universidade Federal de São João del-Rei (UFSJ), Campus Alto Paraopeba, Ouro Branco, MG, Brasil. E-mail: aefreitas@ufsj.edu.br.

[^2]: Doutor em Engenharia Elétrica pela Universidade Federal de Minas Gerais (UFMG, Belo Horizonte, MG, Brasil). Professor do DTECH e do Programa de Pós-Graduação em Ciência da Computação da UFSJ, Ouro Branco, MG, Brasil. E-mail: joao@ufsj.edu.br.

[^3]: Doutor em Engenharia Elétrica pela UFMG (Belo Horizonte, MG, Brasil). Professor do DTECH da UFSJ, Campus Alto Paraopeba, Ouro Branco, MG, Brasil. E-mail: leolca@ufsj.edu.br.

[^4]: Doutor em Engenharia Elétrica pela UFMG (Belo Horizonte, MG, Brasil). Professor do DTECH da UFSJ, Campus Alto Paraopeba, Ouro Branco, MG, Brasil. E-mail: mleles@ufsj.edu.br.
