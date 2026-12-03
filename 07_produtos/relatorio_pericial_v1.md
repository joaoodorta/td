# Relatório Técnico-Pericial: Operação “Cronos Brasil”

<p class="autores">João Victor Machado Dorta Silva<sup>1</sup>, João Benedito dos Santos Junior<sup>1</sup></p>

<p class="afil"><sup>1</sup>Instituto de Ciências Exatas e Informática – Pontifícia Universidade Católica de Minas Gerais (PUC Minas) <i>Campus</i> Poços de Caldas</p>

<p class="email">JaumJVictor@gmail.com, joao@pucpcaldas.br</p>

<p class="abs"><b>Abstract.</b> This report presents a preliminary open-source analysis of the hypothetical case “Operação Cronos Brasil”, an extortion attempt attributed to the LockBit ransomware with synthetic indicators, checked against eight real public objects from the NCA, the U.S. Department of Justice and Treasury, CISA, and MITRE ATT&amp;CK. The objects were preserved with SHA-256 hashes in an append-only manifest (78 records, all intact), entities were reviewed by a human analyst, and relations entered the graph only with a literal excerpt and attribution. The three techniques of the case appear in all three technical sources but have low discriminating power, and the discriminating indicators appear in none. The hypotheses of convergence with LockBit, brand imitation, and false attribution remain inconclusive, and the report lists the formal steps that could separate them.</p>

<p class="abs"><b>Resumo.</b> Este relatório apresenta a análise preliminar, em fontes abertas, do caso hipotético “Operação Cronos Brasil”, uma tentativa de extorsão atribuída ao ransomware LockBit com indicadores sintéticos, confrontada com oito objetos públicos reais da NCA, do Departamento de Justiça e do Tesouro dos EUA, da CISA e do MITRE ATT&amp;CK. Os objetos foram preservados com SHA-256 em manifesto de acréscimo exclusivo (78 registros, todos íntegros), as entidades foram revisadas por humano e as relações só entraram no grafo com trecho literal e atribuição. As três técnicas do caso constam nas três fontes técnicas, mas têm baixo poder discriminante, e os indicadores discriminantes não constam em nenhuma. As hipóteses de convergência com o LockBit, imitação de marca e falsa atribuição permanecem inconclusivas, e o relatório indica as diligências formais que poderiam separá-las.</p>

## 1. Finalidade

Uma empresa brasileira (hipotética) comunica tentativa de extorsão digital atribuída ao ransomware LockBit e apresenta uma imagem de mensagem, referência ao pseudônimo LockBitSupp, uma URL, um vídeo sobre operação policial internacional e indicadores técnicos encontrados em equipamento corporativo. A autoridade solicita análise preliminar para verificar se esses objetos **convergem com informações públicas sobre o LockBit** ou se representam **imitação, reutilização de marca criminosa ou falsa atribuição**.

O exame mantém separadas três camadas: o que as fontes públicas dizem (informação externa), o que se correlaciona tecnicamente com o caso (correlação) e o que se conclui (inferência ou hipótese). Nenhuma afirmação deste relatório sobe de camada sem evidência preservada que a sustente. O caso brasileiro é **hipotético** e seus indicadores são **sintéticos**; os objetos institucionais (J-01 a J-08) são reais e públicos.

## 2. Questões de inteligência

<p class="leg">Tabela 2.1. Questões de inteligência</p>

| ID | Questão |
|---|---|
| PI-01 | Que objetos, entidades, pseudônimos, organizações, localidades, técnicas e eventos aparecem nas fontes? |
| PI-02 | Qual o papel de cada fonte: primária, republicação ou interpretação? Quais são independentes entre si? |
| PI-03 | Os indicadores do caso convergem com os advisories públicos e com o MITRE ATT&CK? |
| PI-04 | Qual a proveniência e o contexto temporal das imagens e do vídeo? |
| PI-05 | Que conclusões permanecem inconclusivas e que diligências formais seriam necessárias? |
| PI-06 | Como representar relações e confiança sem sugerir autoria por proximidade? |

<p class="fonte">Fonte: Elaborado pelo autor.</p>

## 3. Material examinado

### 3.1. Objetos públicos

<p class="leg">Tabela 3.1. Objetos públicos examinados</p>

<div class="longa" markdown="1">

| Objeto | Objeto público | Publicação | URL |
|---|---|---|---|
| J-01 | NCA (YouTube): The NCA announces the disruption of LockBit (vídeo, 90 s) | 2024-02-29 | https://www.youtube.com/watch?v=qxsQ73uFFZc |
| J-02 | NCA: International investigation disrupts the world’s most harmful cyber crime group | 2024-02-20 | https://www.nationalcrimeagency.gov.uk/news/nca-leads-international-investigation-targeting-worlds-most-harmful-ransomware-group |
| J-03 | NCA: LockBit leader unmasked and sanctioned | 2024-05-07 | https://www.nationalcrimeagency.gov.uk/news/lockbit-leader-unmasked-and-sanctioned |
| J-04 | DOJ (EUA): U.S. and U.K. Disrupt LockBit Ransomware Variant | 2024-02-20 (revisada em 2025-02-06) | https://www.justice.gov/archives/opa/pr/us-and-uk-disrupt-lockbit-ransomware-variant |
| J-05 | Tesouro (EUA): United States Sanctions Senior Leader of the LockBit Ransomware Group | 2024-05-07 | https://home.treasury.gov/news/press-releases/jy2326 |
| J-06 | CISA: AA23-165A: Understanding Ransomware Threat Actors: LockBit | 2023-06-14 | https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-165a |
| J-07 | MITRE ATT&CK: LockBit 3.0, Software S1202 | 2025-02-05 (modificada em 2025-10-21) | https://attack.mitre.org/software/S1202/ |
| J-08 | CISA: AA23-075A: #StopRansomware: LockBit 3.0 | 2023-03-16 | https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-075a |

</div>

<p class="fonte">Fonte: Elaborado pelo autor a partir das páginas oficiais preservadas.</p>

### 3.2. Integridade

Cada arquivo preservado tem registro no manifesto (`02_derivados/metadados/manifesto.csv`) com fonte, URL, data e hora UTC, ferramenta, versão, parâmetros, SHA-256 e tamanho, e ficha de aquisição por objeto em `07_produtos/fichas/`. Além dos 8 objetos, o manifesto registra o material complementar coletado durante o exame (imagens, busca reversa e dados do ATT&CK, F-0064 a F-0078; ver 5.3 e 5.4). A conferência de hash dos 78 registros não encontrou arquivo ausente ou alterado.

O manifesto só recebe acréscimos. Dois registros com erro foram corrigidos por errata (F-0069), sem edição da linha original: F-0045 era o resultado vazio do ExifTool sobre uma imagem de J-05 ainda não coletada (coletada depois, F-0066 a F-0068); F-0046 trazia texto de modelo no lugar da legenda e a URL duplicada. O vídeo J-01 e os três conjuntos do ATT&CK ficam fora do controle de versão por tamanho; seus hashes no manifesto permitem conferir nova cópia obtida das mesmas URLs.

## 4. Metodologia e ferramentas

### 4.1. Etapas

O exame seguiu as sete etapas do plano de coleta (planejamento a disseminação), conforme os POP_01 e POP_02; `scripts/refazer_tudo.sh` confere o manifesto e regenera grafo, matriz, fichas e pacote STIX. Pontos que afetam a leitura dos achados:

- **Coleta redundante.** Páginas preservadas por `curl` (HTML e cabeçalhos), em PDF e, para J-02 a J-04, por cópia manual no Firefox. Como o site da NCA recusa (403) o `curl`, o texto de J-02 e J-03 veio do PDF.
- **Extração e curadoria.** Entidades extraídas por regras do texto de J-02 a J-07 e **revisadas uma a uma por revisor humano**; J-08 contribui só com indicadores e técnicas.
- **Relações declaradas.** Uma relação só entra no grafo se uma fonte a afirmar, com trecho literal conferido automaticamente contra o texto preservado e atribuição explícita (“segundo a NCA…”). Coocorrência não gera relação.
- **Dados do coletor.** A localização (busca reversa do Google) e o IP (yt-dlp) do pesquisador, gravados sem aviso pelas ferramentas, foram removidos; cada remoção está anotada no manifesto.

### 4.2. Ferramentas

<p class="leg">Tabela 4.1. Ferramentas empregadas no exame</p>

| Ferramenta | Versão | Uso |
|---|---|---|
| curl; Firefox; Chromium | 8.14.1; 153.8.0esr; 156.0.8078.114 | Coleta com cabeçalhos HTTP; cópia manual e busca reversa; impressão em PDF |
| yt-dlp; FFmpeg/ffprobe; Tesseract | 2026.11.23; 7.1.5; 5.5.0 | Vídeo J-01 e metadados; quadros; OCR (verificação da transcrição manual) |
| pdftotext/pdfimages; ExifTool | 25.03.0; 13.25 | Texto e imagens dos PDFs; metadados de imagens e vídeo |
| Google Lens | não informada | Busca reversa (visão geral gerada por IA ignorada) |
| Python, pandas, Matplotlib, stix2 | 3.13.5; 3.1.2 | Normalização, comparação, grafo, figuras e STIX 2.1 |

<p class="fonte">Fonte: Elaborado pelo autor.</p>

### 4.3. Escala de confiança

<p class="leg">Tabela 4.2. Escala de confiança</p>

| Nível | Critério | Uso |
|---|---|---|
| Confirmado | Fonte primária, ou duas fontes independentes consistentes com evidência preservada | Pode sustentar achado, com referência |
| Provável | Múltiplos indícios convergentes, sem confirmação primária | Apresentar premissas e limitação |
| Possível | Indício compatível, com alternativas igualmente plausíveis | Manter como hipótese investigativa |
| Inconclusivo | Dados insuficientes, divergentes ou não verificáveis | Não sustentar atribuição nem exclusão |
| Refutado | Evidência confiável contradiz a hipótese | Documentar o motivo da exclusão |

<p class="fonte">Fonte: Elaborado pelo autor.</p>

Quando uma fonte afirma algo, “Confirmado” qualifica apenas **que a fonte afirma**; não confirma o conteúdo da afirmação.

## 5. Achados

### 5.1. PI-01: objetos e entidades

Os 8 objetos estão preservados e verificáveis por SHA-256 (fato observado; Confirmado). A curadoria humana aceitou 105 entidades: 1 grupo de malware (LockBit), 5 variantes (LockBit 2.0 ou “Red”, 3.0 ou “Black”, Green), 1 persona online (LockBitSupp), 1 pessoa nomeada pelas fontes (E-0073), 10 organizações (NCA, FBI, DOJ, Tesouro/OFAC, Europol, CISA, FCDO, MITRE), 18 locais, 7 CVEs (entre elas CVE-2021-44228, Log4Shell) e 62 técnicas ATT&CK. Aliases foram mantidos como entidades distintas (grupo, variantes e persona), sem fusão. Duplicatas de grafia (NCA / National Crime Agency; U.S. / United States; U.K. / United Kingdom) foram aceitas com referência cruzada na justificativa. Para “China”, só a menção de J-03 (“top five countries hit”) é conteúdo; as de J-05 e J-06 vêm de menus do site.

### 5.2. PI-02: papel e independência das fontes

<p class="leg">Tabela 5.1. Papel das fontes (proposta do analista)</p>

| Objeto | Papel |
|---|---|
| J-01 | Primária: vídeo do canal oficial da NCA (ver 5.4) |
| J-02, J-03 | Primárias para as afirmações da NCA; J-03 relata sanções de Reino Unido, EUA e Austrália |
| J-04 | Primária para as acusações do DOJ, com ressalva expressa de presunção de inocência |
| J-05 | Primária para a designação do Tesouro; relata a recompensa do Departamento de Estado |
| J-06, J-08 | Primárias para os advisories da CISA, que consolidam dados de parceiros |
| J-07 | Interpretação: classificação do MITRE baseada em relatos de terceiros |

<p class="fonte">Fonte: Elaborado pelo autor.</p>

Inferência, nível **Provável**. J-04, J-05, J-06 e J-08 são do governo dos EUA e **não contam como fontes independentes entre si**; J-02 e J-03 são da NCA. As fontes do Reino Unido e dos EUA também não são plenamente independentes, porque descrevem a mesma operação coordenada (Cronos).

### 5.3. PI-03: convergência técnica

**Conferência de versões do ATT&CK (lacuna L-07, resolvida).** As fontes declaram versões diferentes: J-08 usa a v12, J-06 a v13.1 e J-07 a v20.1. Os 62 IDs de técnica citados foram conferidos contra os dados oficiais de cada versão (`04_enriquecimento/tecnicas_versoes_attack.csv`):

- 57 IDs estão ativos e com o mesmo nome nas três versões.
- T1562 e T1562.001 (J-06) foram revogadas na v20.1 em favor de T1685, que J-07 cita; T1070.001 foi revogada em favor de T1685.005.
- T1219 mudou de nome (“Remote Access Software” → “Remote Access Tools”).
- **As três técnicas do caso (T1486, T1490 e T1489) estão ativas e com o mesmo nome nas três versões**, de modo que a comparação com o caso não depende da versão.

Comparar só IDs subestimaria a concordância: J-06 e J-07 têm 12 técnicas em comum depois de mapeadas as revogações, e não 11 (Figura 5.1).

![Figura 5.1](figuras/fig3_tecnicas_fontes.png)

<p class="leg">Figura 5.1. Distribuição das 60 técnicas distintas (IDs da v20.1) entre J-06, J-07 e J-08. As três técnicas do caso estão entre as seis citadas pelas três fontes.</p>

<p class="fonte">Fonte: Elaborado pelo autor a partir dos dados oficiais do MITRE ATT&amp;CK.</p>

**Indicadores do caso.** Dos 5 indicadores sintéticos do caso, 3 coincidem com valores das fontes públicas e 2 não constam nelas (Tabela 5.2).

<p class="leg">Tabela 5.2. Convergência dos indicadores do caso com as fontes públicas</p>

| Indicador | Tipo | Valor | Discriminante | Resultado | Nível |
|---|---|---|---|---|---|
| S-01 | Técnica | T1486 (Data Encrypted for Impact) | baixo | Consta em J-06, J-07 e J-08 | Possível |
| S-02 | Técnica | T1490 (Inhibit System Recovery) | baixo | Consta em J-06, J-07 e J-08 | Possível |
| S-03 | Técnica | T1489 (Service Stop) | baixo | Consta em J-06, J-07 e J-08 | Possível |
| S-04 | Domínio | resgate-exemplo[.]invalid | alto | Não consta nas fontes | Inconclusivo |
| S-05 | SHA-256 | valor fictício (zeros) | alto | Não consta nas fontes | Inconclusivo |

<p class="fonte">Fonte: Elaborado pelo autor.</p>

As três coincidências são de técnicas de **baixo poder discriminante**: cifrar dados, apagar cópias de sombra e parar serviços são comportamentos de quase todo ransomware, compatíveis com o LockBit, com imitação ou com outra família; por isso o nível máximo é Possível. Os dois indicadores de alto poder discriminante não aparecem nas fontes, o que **não exclui nem sustenta** atribuição.

### 5.4. PI-04: proveniência e contexto temporal

**Vídeo (J-01).** Publicado em 2024-02-29 no canal “National Crime Agency” (`UCwcS_SzqIT9Ze0KfcxiE5sA`, @NationalCrimeAgency), nove dias depois dos comunicados da NCA e do DOJ (divergência D-01, causa não determinada; Figura 5.2). O site oficial da NCA incorpora outro vídeo do mesmo canal (“Op Cronos highlights reel”, F-0070 a F-0072): **Confirmado** o vínculo do canal, não o do vídeo J-01, que não aparece no site.

**Imagem de J-03.** Extraída do PDF preservado (pdfimages). Sem legenda formal: o texto alternativo é “DK1” e a frase adjacente diz que a pessoa sancionada está “(pictured)”. Sem EXIF, XMP, IPTC, autor, datas ou GPS (ExifTool). A busca reversa (Google Lens) retornou 15 domínios sobre o caso (NCA, The Guardian, WIRED, CNN, entre outros), o mais antigo de 7 de maio de 2024, data do comunicado.

**Imagem de J-05.** Baixada do servidor do Tesouro (F-0066), sem metadados de autoria. O `last-modified` (2026-08-19) é posterior à publicação: a cópia servida hoje pode diferir da original. Busca reversa não feita (L-09).

A ausência de metadados não prova adulteração nem autenticidade, e o resultado de busca reversa não prova autoria. A identidade da pessoa retratada vem das legendas e textos oficiais, **sem comparação facial**.

![Figura 5.2](figuras/fig2_linha_do_tempo.png)

<p class="leg">Figura 5.2. Linha do tempo. Círculos: datas da própria fonte (publicação ou revisão); triângulos: eventos relatados pela fonte.</p>

<p class="fonte">Fonte: Elaborado pelo autor a partir dos dados do projeto.</p>

### 5.5. PI-05: hipóteses

As três hipóteses estão em **Inconclusivo**: H1, o caso converge com o LockBit real; H2, é imitação ou reutilização de marca; H3, é falsa atribuição. Nenhuma tem evidência independente suficiente para ser sustentada ou excluída. O que o caso oferece (técnicas genéricas, pseudônimo e marca na mensagem) é o que um imitador também reproduziria, e o método proíbe atribuir por logotipo, nota de resgate, extensão de arquivo ou pseudônimo.

**Relação declarada pelas fontes.** Duas fontes afirmam que a pessoa nomeada (E-0073) opera a persona LockBitSupp:

- J-03, segundo a NCA, no anúncio de sanções (modalidade: afirmação);
- J-05, segundo o Tesouro dos EUA (OFAC), na designação de sanções (modalidade: designação).

Informação externa; Confirmado **apenas quanto ao fato de as fontes afirmarem**. Acusação e sanção não são declaração de culpa, e as duas fontes não são independentes (mesma operação coordenada). A relação também não liga o caso brasileiro ao LockBit: a menção a LockBitSupp na mensagem é o elemento que um imitador copiaria.

### 5.6. PI-06: representação

O grafo distingue quatro classes de aresta (Figura 5.3): **relação declarada por fonte primária** (linha cheia, com trecho e atribuição), **correlação técnica** (tracejada, nunca acima de Possível), **menção** (linha clara; não é relação entre entidades) e **hipótese** (sem aresta). Os nós têm tamanho fixo, para que centralidade não seja lida como evidência, e a validação automática recusa correlação ou hipótese marcadas como Confirmado (resultado: 0 erros, 0 avisos).

![Figura 5.3](figuras/fig1_grafo_relacoes.png)

<p class="leg">Figura 5.3. Recorte do grafo de relacionamentos. A pessoa nomeada pelas fontes aparece só pelo identificador (ver L-10).</p>

<p class="fonte">Fonte: Elaborado pelo autor a partir dos dados do projeto.</p>

## 6. Divergências observadas

<p class="leg">Tabela 6.1. Divergências observadas</p>

<div class="longa" markdown="1">

| ID | Tema | Divergência | Tratamento |
|---|---|---|---|
| D-01 | Data de publicação | J-02 e J-04: 2024-02-20 × J-01 (YouTube): 2024-02-29 | Registrar sem concluir a causa |
| D-02, D-03 | Versão do ATT&CK | J-06; J-08: 13.1; 12 × J-07: 20.1 | Resolvidas por conferência contra os dados oficiais (5.3) |
| D-04 | ID de técnica no mesmo advisory | J-08, texto: T1078 e T1567 × J-08, link: t1078/002 e t1567/002 | Usar o ID do texto e registrar a divergência |
| D-05 | GUID da interface COM | J-08, trecho 1: último grupo com 11 caracteres × J-08, exemplo: último grupo com 12 caracteres | Divergência interna da fonte; registrar as duas formas |
| D-06 | Atualização da página | J-04: publicada em 2024-02-20 × J-04 (Updated): 2025-02-06 | Usar a publicação na cronologia e registrar a atualização |
| D-07 | Data do arquivo de imagem | J-05, página: publicada em 2024-05-07 × J-05, servidor: last-modified 2026-08-19 | Registrar; a cópia servida hoje pode diferir da original |
| D-08 | Técnicas revogadas | J-06 (v13.1): T1562, T1562.001, T1070.001 × ATT&CK v20.1: revogadas → T1685, T1685.005 | Comparar fontes pelo ID mapeado para a v20.1 |

</div>

<p class="fonte">Fonte: Elaborado pelo autor.</p>

## 7. Limitações, lacunas e diligências formais

Os indicadores do caso são sintéticos, a base de fontes é estreita em independência, J-01 e J-08 ficaram fora da extração de entidades e as métricas do vídeo valem só para a data da coleta. As demais limitações e as diligências que poderiam superá-las estão na Tabela 7.1.

<p class="leg">Tabela 7.1. Lacunas e diligências formais</p>

<div class="longa" markdown="1">

| ID | Lacuna | Diligência proposta | Base; responsável |
|---|---|---|---|
| L-01 | Equipamento corporativo e indicadores reais indisponíveis (PI-05) | Imagem forense do equipamento com ficha de aquisição e cadeia de custódia | ABNT NBR ISO/IEC 27037; CPP arts. 158-A a 158-F; Autoridade requisitante e perito |
| L-02 | Imagem da mensagem de extorsão e URL do caso sem metadados nem hash (PI-04) | Obter os originais e preservá-los com SHA-256 e análise de metadados | ISO/IEC 27037; NIST SP 800-86; Perito |
| L-03 | Autenticidade da nota (imitação ou reuso de marca) não verificável em fontes abertas (PI-05) | Consulta formal às agências estrangeiras (NCA, FBI) por canal de cooperação | Cooperação internacional (autoridade central); Autoridade requisitante |
| L-04 | Origem da comunicação e infraestrutura do caso desconhecidas (PI-05) | Requisição judicial de registros de conexão e de acesso a aplicações | Lei 12.965/2014 (Marco Civil da Internet); Autoridade, com ordem judicial |
| L-05 | Comparação de amostras exige análise de binários (PI-03) | Análise por perito em ambiente isolado (fora do escopo: o plano proíbe baixar amostras e executar ransomware) | Procedimento pericial; Perito |
| L-06 | Fontes dos EUA não independentes entre si (PI-02) | Ampliar com fontes defensivas independentes e peças processuais públicas, preservadas com hash | Método; Pesquisador |
| L-08 | *Resolvida para o canal:* site da NCA incorpora vídeo do mesmo canal; o vídeo J-01 em si não é incorporado (PI-04) | Opcional: localizar página da NCA que cite J-01 | Método; Pesquisador |
| L-09 | Proveniência das imagens parcial: sem metadados de autoria; busca reversa só de J-03; cópia de J-05 posterior à publicação (PI-04) | Limitação declarada | Método; Pesquisador |
| L-10 | Tratamento de dado pessoal da pessoa nomeada pelas fontes no corpus e no pacote STIX (PI-05) | Decidir com o orientador; até lá, só o identificador E-0073 (o STIX exporta a persona, sem o nome real nem indicadores do caso) | LGPD (Lei 13.709/2018); Pesquisador e orientador |

</div>

<p class="fonte">Fonte: Elaborado pelo autor.</p>

## 8. Conclusão

### 8.1. Resposta à autoridade

Com base exclusivamente nos elementos preservados, **não é possível afirmar nem excluir** que o caso converge com o LockBit real (H1), que é imitação ou reutilização de marca (H2) ou que é falsa atribuição (H3). As três hipóteses permanecem **Inconclusivo**. Os elementos do caso disponíveis em fontes abertas não têm poder discriminante para separar as hipóteses. Esse é também um resultado sobre o framework: a separação entre informação externa, correlação e conclusão, a exigência de trecho literal para relações declaradas, a revisão humana e a conferência de versões do ATT&CK impediram que técnicas genéricas e um pseudônimo conhecido fossem lidos como atribuição.

### 8.2. Fundamentos

As três técnicas do caso aparecem nas três fontes técnicas sobre o LockBit em todas as versões do ATT&CK conferidas (5.3), mas também ocorreriam com outra família ou com um imitador; por isso a correlação não passa de **Possível**. A afirmação oficial sobre quem opera LockBitSupp é informação externa (5.5) e não aproxima o caso do grupo: pseudônimo, logotipo e nota de resgate são o que um imitador reproduz com menos custo, e depois da Operação Cronos (fevereiro de 2024), com a persona exposta, o uso da marca por terceiros não pode ser descartado sem evidência técnica do caso.

### 8.3. O que mudaria a conclusão

Separar as hipóteses exige evidência do próprio caso:

1. **Preservação forense do equipamento e da mensagem originais** (L-01, L-02), com indicadores de alto poder discriminante.
2. **Análise de amostra por perito em ambiente isolado** (L-05), o elemento mais capaz de separar H1 de H2. Segundo J-06, desde setembro de 2022 o construtor vazado do LockBit 3.0 permite que operadores de fora do grupo gerem o ransomware (“Non-LockBit affiliates able to use LockBit 3.0 after its builder was leaked”); mesmo uma amostra idêntica não bastaria para H1, e a análise teria de buscar o que distingue a operação do grupo (configuração, infraestrutura, canal de negociação).
3. **Registros de conexão por ordem judicial** (L-04) e **consulta às agências estrangeiras** por canal formal (L-03), sobre infraestrutura e autenticidade.

Indicadores discriminantes coincidentes com o LockBit (hash de amostra, infraestrutura conhecida) elevariam H1 a Provável; construtor vazado ou infraestrutura sem relação com o grupo sustentariam H2; plantio deliberado de marcas do LockBit, H3.
