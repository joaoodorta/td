# Relatório técnico-pericial: Operação “Cronos Brasil”

**Versão 1.** Base: 78 registros no manifesto de preservação, todos íntegros na conferência de hash. Texto redigido (não regenerado pelos scripts); após nova coleta, conferir os números com `relatorio_pericial_rascunho.md`.

> O caso brasileiro é **hipotético** e os indicadores do caso são **sintéticos**. Os objetos institucionais (J-01 a J-08) são reais e públicos. Trechos marcados como *proposta* dependem de revisão do pesquisador e do orientador.

## 1. Finalidade

Uma empresa brasileira (hipotética) comunica tentativa de extorsão digital atribuída ao ransomware LockBit e apresenta uma imagem de mensagem, referência ao pseudônimo LockBitSupp, uma URL, um vídeo sobre operação policial internacional e indicadores técnicos encontrados em equipamento corporativo. A autoridade solicita análise preliminar para verificar se esses objetos **convergem com informações públicas sobre o LockBit** ou se representam **imitação, reutilização de marca criminosa ou falsa atribuição**.

O exame mantém separadas três camadas: o que as fontes públicas dizem (informação externa), o que se correlaciona tecnicamente com o caso (correlação) e o que se conclui (inferência ou hipótese). Nenhuma afirmação deste relatório sobe de camada sem evidência preservada que a sustente.

## 2. Questões de inteligência

| ID | Questão |
|---|---|
| PI-01 | Que objetos, entidades, pseudônimos, organizações, localidades, técnicas e eventos aparecem nas fontes? |
| PI-02 | Qual o papel de cada fonte: primária, republicação ou interpretação? Quais são independentes entre si? |
| PI-03 | Os indicadores do caso convergem com os advisories públicos e com o MITRE ATT&CK? |
| PI-04 | Qual a proveniência e o contexto temporal das imagens e do vídeo? |
| PI-05 | Que conclusões permanecem inconclusivas e que diligências formais seriam necessárias? |
| PI-06 | Como representar relações e confiança sem sugerir autoria por proximidade? |

## 3. Material examinado

### 3.1 Objetos públicos

| Objeto | Órgão | Título | Publicação | URL |
|---|---|---|---|---|
| J-01 | NCA (YouTube) | The NCA announces the disruption of LockBit (vídeo, 90 s) | 2024-02-29 | https://www.youtube.com/watch?v=qxsQ73uFFZc |
| J-02 | NCA | International investigation disrupts the world’s most harmful cyber crime group | 2024-02-20 | https://www.nationalcrimeagency.gov.uk/news/nca-leads-international-investigation-targeting-worlds-most-harmful-ransomware-group |
| J-03 | NCA | LockBit leader unmasked and sanctioned | 2024-05-07 | https://www.nationalcrimeagency.gov.uk/news/lockbit-leader-unmasked-and-sanctioned |
| J-04 | DOJ (EUA) | U.S. and U.K. Disrupt LockBit Ransomware Variant | 2024-02-20 (revisada em 2025-02-06) | https://www.justice.gov/archives/opa/pr/us-and-uk-disrupt-lockbit-ransomware-variant |
| J-05 | Tesouro (EUA) | United States Sanctions Senior Leader of the LockBit Ransomware Group | 2024-05-07 | https://home.treasury.gov/news/press-releases/jy2326 |
| J-06 | CISA | AA23-165A: Understanding Ransomware Threat Actors: LockBit | 2023-06-14 | https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-165a |
| J-07 | MITRE ATT&CK | LockBit 3.0, Software S1202 | 2025-02-05 (modificada em 2025-10-21) | https://attack.mitre.org/software/S1202/ |
| J-08 | CISA | AA23-075A: #StopRansomware: LockBit 3.0 | 2023-03-16 | https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-075a |

### 3.2 Material complementar coletado durante o exame

Para PI-04: imagem de J-05 com cabeçalhos HTTP e metadados (F-0066 a F-0068); busca reversa da imagem de J-03 (F-0064, F-0065); página oficial da NCA que incorpora vídeo do canal de J-01 (F-0070 a F-0072, lacuna L-08). Para PI-03: dados oficiais do ATT&CK Enterprise v12.1, v13.1 e v20.1 em STIX 2.1 (F-0073 a F-0078, lacuna L-07). F-0069 é a errata do manifesto (3.3).

### 3.3 Integridade

Cada arquivo preservado tem registro no manifesto (`02_derivados/metadados/manifesto.csv`) com fonte, URL, data e hora UTC, ferramenta, versão, parâmetros, SHA-256 e tamanho, e ficha de aquisição por objeto em `07_produtos/fichas/`. A conferência de hash dos 78 registros não encontrou arquivo ausente ou alterado.

O manifesto só recebe acréscimos. Dois registros com erro foram corrigidos por errata (F-0069), sem edição da linha original: F-0045 era o resultado vazio do ExifTool sobre uma imagem de J-05 ainda não coletada (coletada depois, F-0066 a F-0068); F-0046 trazia texto de modelo no lugar da legenda e a URL duplicada. O vídeo J-01 e os três conjuntos do ATT&CK ficam fora do controle de versão por tamanho; seus hashes no manifesto permitem conferir nova cópia obtida das mesmas URLs.

## 4. Metodologia e ferramentas

### 4.1 Etapas

O exame seguiu as sete etapas do plano de coleta (planejamento, preservação, extração, enriquecimento, fusão, validação e disseminação), conforme `POP_01_preservacao_correlacao.md` e `POP_02_validacao_perfis_imagens_videos.md`. O fluxo é refeito por `scripts/refazer_tudo.sh`, que confere o manifesto antes de regenerar grafo, matriz, fichas, relatório e pacote STIX. Pontos que afetam a leitura dos achados:

- **Coleta redundante.** Páginas preservadas por `curl` (HTML e cabeçalhos), em PDF e, para J-02 a J-04, por cópia manual no Firefox. O site da NCA responde 403 a requisições sem identificação de navegador; o texto de J-02 e J-03 foi extraído do PDF.
- **Extração e curadoria.** Entidades extraídas por regras do texto de J-02 a J-07, normalizadas e **revisadas uma a uma por revisor humano** (105 aceitas, com justificativa). J-01 e J-08 ficaram fora da extração; J-08 contribui com indicadores e técnicas.
- **Relações declaradas.** Uma relação só entra no grafo se uma fonte a afirmar, com trecho literal conferido automaticamente contra o texto preservado e atribuição explícita (“segundo a NCA…”). Coocorrência não gera relação.
- **Dados do coletor.** Foram removidos dados pessoais do pesquisador gravados sem aviso pelas ferramentas: a localização no rodapé da busca reversa do Google (tarjada) e o endereço IP nas URLs de formatos gravadas pelo yt-dlp. Cada remoção alterou o hash e está anotada no manifesto.

### 4.2 Ferramentas

| Ferramenta | Versão | Uso |
|---|---|---|
| curl; Firefox; Chromium | 8.14.1; 153.8.0esr; 156.0.8078.114 | Coleta com cabeçalhos HTTP; cópia manual e busca reversa; impressão em PDF |
| yt-dlp; FFmpeg/ffprobe; Tesseract | 2026.11.23; 7.1.5; 5.5.0 | Vídeo J-01 e metadados; quadros; OCR (verificação da transcrição manual) |
| pdftotext/pdfimages; ExifTool | 25.03.0; 13.25 | Texto e imagens dos PDFs; metadados de imagens e vídeo |
| Google Lens | não informada | Busca reversa (visão geral gerada por IA ignorada) |
| Python, pandas, Matplotlib, stix2 | 3.13.5; 3.1.2 | Normalização, comparação, grafo, figuras e STIX 2.1 |

### 4.3 Escala de confiança

| Nível | Critério | Uso |
|---|---|---|
| Confirmado | Fonte primária, ou duas fontes independentes consistentes com evidência preservada | Pode sustentar achado, com referência |
| Provável | Múltiplos indícios convergentes, sem confirmação primária | Apresentar premissas e limitação |
| Possível | Indício compatível, com alternativas igualmente plausíveis | Manter como hipótese investigativa |
| Inconclusivo | Dados insuficientes, divergentes ou não verificáveis | Não sustentar atribuição nem exclusão |
| Refutado | Evidência confiável contradiz a hipótese | Documentar o motivo da exclusão |

Quando uma fonte afirma algo, “Confirmado” qualifica apenas **que a fonte afirma**; não confirma o conteúdo da afirmação.

## 5. Achados

### 5.1 PI-01: objetos e entidades

Os 8 objetos estão preservados e verificáveis por SHA-256 (fato observado; Confirmado). A curadoria humana aceitou 105 entidades mencionadas nas fontes:

| Tipo | Quantidade | Exemplos |
|---|---|---|
| Grupo de malware | 1 | LockBit |
| Variante | 5 | LockBit 2.0 (também “Red”), 3.0 (também “Black”), Green |
| Persona online | 1 | LockBitSupp |
| Pessoa | 1 | Pessoa nomeada pelas fontes (E-0073) |
| Organização | 10 | NCA, FBI, DOJ, Tesouro/OFAC, Europol, CISA, FCDO, MITRE |
| Local | 18 | Países citados como alvo, parceiro da operação ou local de prisão |
| CVE | 7 | CVE-2021-44228 (Log4Shell), CVE-2023-0669, CVE-2023-27350 |
| Técnica ATT&CK | 62 | T1486, T1490, T1489, T1562.001 |

Aliases foram mantidos como entidades distintas (grupo, variantes e persona), sem fusão. Duplicatas de grafia (NCA / National Crime Agency; U.S. / United States; U.K. / United Kingdom) foram aceitas com referência cruzada na justificativa. Para “China”, só a menção de J-03 (“top five countries hit”) é conteúdo; as de J-05 e J-06 vêm de menus do site.

### 5.2 PI-02: papel e independência das fontes

| Objeto | Papel (*proposta do analista*) |
|---|---|
| J-01 | Primária: vídeo do canal oficial da NCA (ver 5.4) |
| J-02, J-03 | Primárias para as afirmações da NCA; J-03 relata sanções de Reino Unido, EUA e Austrália |
| J-04 | Primária para as acusações do DOJ, com ressalva expressa de presunção de inocência |
| J-05 | Primária para a designação do Tesouro; relata a recompensa do Departamento de Estado |
| J-06, J-08 | Primárias para os advisories da CISA, que consolidam dados de parceiros |
| J-07 | Interpretação: classificação do MITRE baseada em relatos de terceiros |

Inferência, nível **Provável**. J-04, J-05, J-06 e J-08 são do governo dos EUA e **não contam como fontes independentes entre si**; J-02 e J-03 são da NCA. As fontes do Reino Unido e dos EUA também não são plenamente independentes, porque descrevem a mesma operação coordenada (Cronos).

### 5.3 PI-03: convergência técnica

**Conferência de versões do ATT&CK (lacuna L-07).** As fontes declaram versões diferentes: J-08 usa a v12, J-06 a v13.1 e J-07 a v20.1. Os 62 IDs de técnica citados foram conferidos contra os dados oficiais de cada versão (`04_enriquecimento/tecnicas_versoes_attack.csv`):

- 57 IDs estão ativos e com o mesmo nome nas três versões.
- T1562 e T1562.001 (J-06) foram revogadas na v20.1 em favor de T1685, que J-07 cita; T1070.001 foi revogada em favor de T1685.005.
- T1219 mudou de nome (“Remote Access Software” → “Remote Access Tools”).
- **As três técnicas do caso (T1486, T1490 e T1489) estão ativas e com o mesmo nome nas três versões**, de modo que a comparação com o caso não depende da versão.

Comparar só IDs subestimaria a concordância: J-06 e J-07 têm 12 técnicas em comum depois de mapeadas as revogações, e não 11.

![Figura 3](figuras/fig3_tecnicas_fontes.png)

*Figura 3. Distribuição das 60 técnicas distintas (IDs da v20.1) entre J-06, J-07 e J-08. As três técnicas do caso estão entre as seis citadas pelas três fontes.*

**Indicadores do caso.** Dos 5 indicadores sintéticos do caso, 3 coincidem com valores das fontes públicas e 2 não constam nelas:

| Indicador | Tipo | Valor | Discriminante | Resultado | Nível |
|---|---|---|---|---|---|
| S-01 | Técnica | T1486 (Data Encrypted for Impact) | baixo | Consta em J-06, J-07 e J-08 | Possível |
| S-02 | Técnica | T1490 (Inhibit System Recovery) | baixo | Consta em J-06, J-07 e J-08 | Possível |
| S-03 | Técnica | T1489 (Service Stop) | baixo | Consta em J-06, J-07 e J-08 | Possível |
| S-04 | Domínio | resgate-exemplo[.]invalid | alto | Não consta nas fontes | Inconclusivo |
| S-05 | SHA-256 | valor fictício (zeros) | alto | Não consta nas fontes | Inconclusivo |

As três coincidências são de técnicas de **baixo poder discriminante**: cifrar dados, apagar cópias de sombra e parar serviços são comportamentos de quase todo ransomware, compatíveis com o LockBit, com imitação ou com outra família; por isso o nível máximo é Possível. Os dois indicadores de alto poder discriminante não aparecem nas fontes, o que **não exclui nem sustenta** atribuição.

### 5.4 PI-04: proveniência e contexto temporal

**Vídeo (J-01).** Publicado em 2024-02-29 no canal “National Crime Agency” (`UCwcS_SzqIT9Ze0KfcxiE5sA`, @NationalCrimeAgency), nove dias depois dos comunicados da NCA e do DOJ (divergência D-01, causa não determinada). O vínculo do canal com a NCA foi estabelecido pelo próprio site oficial: a página “The NCA announces the disruption of LockBit with Operation Cronos” incorpora o vídeo “Op Cronos highlights reel”, publicado no mesmo canal (F-0070 a F-0072). Fato observado; **Confirmado** para o vínculo do canal. Limitação: o vídeo J-01 em si não aparece incorporado no site.

**Imagem de J-03.** Extraída do PDF preservado (pdfimages). Sem legenda formal: o texto alternativo é “DK1” e a frase adjacente diz que a pessoa sancionada está “(pictured)”. O ExifTool encontrou só campos técnicos de JPEG, sem EXIF, XMP, IPTC, autor, software, datas ou GPS. A busca reversa (Google Lens) retornou 15 domínios com páginas sobre o caso (entre eles NCA, The Guardian, WIRED, CNN, The Register e Krebs on Security); as demais correspondências não tinham relação com o caso. Os resultados datados mais antigos são de 7 de maio de 2024, data do comunicado.

**Imagem de J-05.** Baixada do servidor do Tesouro (F-0066). Também sem metadados de autoria. O servidor informa `last-modified` de 2026-08-19, posterior à publicação de 2024-05-07: a cópia servida hoje pode não ser byte a byte a publicada originalmente. A busca reversa desta imagem não foi feita (limitação declarada, L-09).

A ausência de metadados não prova adulteração nem autenticidade, e o resultado de busca reversa não prova autoria. A identidade da pessoa retratada vem das legendas e textos oficiais, **sem comparação facial**.

![Figura 2](figuras/fig2_linha_do_tempo.png)

*Figura 2. Linha do tempo. Círculos: datas da própria fonte (publicação ou revisão). Triângulos: eventos relatados pela fonte.*

### 5.5 PI-05: hipóteses

As três hipóteses estão em **Inconclusivo**: H1, o caso converge com o LockBit real; H2, é imitação ou reutilização de marca; H3, é falsa atribuição. Nenhuma tem evidência independente suficiente para ser sustentada ou excluída. O que o caso oferece (técnicas genéricas, pseudônimo e marca na mensagem) é o que um imitador também reproduziria, e o método proíbe atribuir por logotipo, nota de resgate, extensão de arquivo ou pseudônimo.

**Relação declarada pelas fontes.** Duas fontes afirmam que a pessoa nomeada (E-0073) opera a persona LockBitSupp:

- J-03, segundo a NCA, no anúncio de sanções (modalidade: afirmação);
- J-05, segundo o Tesouro dos EUA (OFAC), na designação de sanções (modalidade: designação).

Informação externa; Confirmado **apenas quanto ao fato de as fontes afirmarem**. Acusação e sanção não são declaração de culpa, e as duas fontes não são independentes (mesma operação coordenada). A relação também não liga o caso brasileiro ao LockBit: a menção a LockBitSupp na mensagem é o elemento que um imitador copiaria.

### 5.6 PI-06: representação

O grafo (`05_grafo/`) distingue quatro classes de aresta, e o recorte da Figura 1 mostra como elas aparecem: **relação declarada por fonte primária** (linha cheia escura, com trecho e atribuição), **correlação técnica** (tracejada, nunca acima de Possível), **menção** (linha clara: a fonte cita a entidade, o que não é relação entre entidades) e **hipótese** (sem aresta, porque nada a sustenta). O tamanho dos nós é fixo, para que centralidade não seja lida como evidência, e a validação automática (`scripts/validar_grafo.py`) recusa correlação ou hipótese marcadas como Confirmado. Resultado da validação: 0 erros e 0 avisos.

![Figura 1](figuras/fig1_grafo_relacoes.png)

*Figura 1. Recorte do grafo de relacionamentos. A pessoa nomeada pelas fontes aparece só pelo identificador (ver seção 10).*

## 6. Divergências observadas

| ID | Tema | Fonte A | Valor A | Fonte B | Valor B | Tratamento |
|---|---|---|---|---|---|---|
| D-01 | Data de publicação | J-02 e J-04 | 2024-02-20 | J-01 (YouTube) | 2024-02-29 | Registrar sem concluir a causa |
| D-02, D-03 | Versão do ATT&CK | J-06; J-08 | 13.1; 12 | J-07 | 20.1 | Resolvidas por conferência contra os dados oficiais (5.3) |
| D-04 | ID de técnica no mesmo advisory | J-08, texto | T1078 e T1567 | J-08, link | t1078/002 e t1567/002 | Usar o ID do texto e registrar a divergência |
| D-05 | GUID da interface COM | J-08, trecho 1 | último grupo com 11 caracteres | J-08, exemplo | último grupo com 12 caracteres | Divergência interna da fonte; registrar as duas formas |
| D-06 | Atualização da página | J-04 | publicada em 2024-02-20 | J-04 (Updated) | 2025-02-06 | Usar a publicação na cronologia e registrar a atualização |
| D-07 | Data do arquivo de imagem | J-05, página | publicada em 2024-05-07 | J-05, servidor | last-modified 2026-08-19 | Registrar; a cópia servida hoje pode diferir da original |
| D-08 | Técnicas revogadas | J-06 (v13.1) | T1562, T1562.001, T1070.001 | ATT&CK v20.1 | revogadas → T1685, T1685.005 | Comparar fontes pelo ID mapeado para a v20.1 |

## 7. Limitações

Os indicadores do caso são sintéticos, e as técnicas coincidentes são comuns a quase todo ransomware. A base de fontes é estreita em independência e não inclui relatórios de fornecedores nem peças processuais (L-06). J-01 e J-08 ficaram fora da extração de entidades. A proveniência das imagens é parcial (L-09) e o vínculo comprovado do vídeo é o do canal, não o do vídeo J-01 (L-08). As métricas do vídeo valem só para a data da coleta, e a verificação do vídeo e dos dados do ATT&CK depende de nova cópia das mesmas URLs (3.3).

## 8. Lacunas e diligências formais

| ID | PI | Lacuna | Diligência proposta | Base | Responsável |
|---|---|---|---|---|---|
| L-01 | PI-05 | Equipamento corporativo e indicadores reais indisponíveis | Imagem forense do equipamento com ficha de aquisição e cadeia de custódia | ABNT NBR ISO/IEC 27037; CPP arts. 158-A a 158-F | Autoridade requisitante e perito |
| L-02 | PI-04 | Imagem da mensagem de extorsão e URL do caso sem metadados nem hash | Obter os originais e preservá-los com SHA-256 e análise de metadados | ISO/IEC 27037; NIST SP 800-86 | Perito |
| L-03 | PI-05 | Autenticidade da nota (imitação ou reuso de marca) não verificável em fontes abertas | Consulta formal às agências estrangeiras (NCA, FBI) por canal de cooperação | Cooperação internacional (autoridade central) | Autoridade requisitante |
| L-04 | PI-05 | Origem da comunicação e infraestrutura do caso desconhecidas | Requisição judicial de registros de conexão e de acesso a aplicações | Lei 12.965/2014 (Marco Civil da Internet) | Autoridade, com ordem judicial |
| L-05 | PI-03 | Comparação de amostras exige análise de binários | Análise por perito em ambiente isolado (fora do escopo: o plano proíbe baixar amostras e executar ransomware) | Procedimento pericial | Perito |
| L-06 | PI-02 | Fontes dos EUA não independentes entre si | Ampliar com fontes defensivas independentes e peças processuais públicas, preservadas com hash | Método | Pesquisador |
| L-07 | PI-03 | *Resolvida:* IDs conferidos contra o ATT&CK oficial (5.3) | Nenhuma adicional | Método | Pesquisador |
| L-08 | PI-04 | *Resolvida para o canal:* site da NCA incorpora vídeo do mesmo canal; o vídeo J-01 em si não é incorporado | Opcional: localizar página da NCA que cite J-01 | Método | Pesquisador |
| L-09 | PI-04 | Proveniência das imagens parcial: sem metadados de autoria; busca reversa só de J-03; cópia de J-05 posterior à publicação | Limitação declarada | Método | Pesquisador |
| L-10 | PI-05 | Tratamento de dado pessoal da pessoa nomeada pelas fontes no corpus e no pacote STIX | Decidir com o orientador | LGPD (Lei 13.709/2018) | Pesquisador e orientador |

## 9. Conclusão

### 9.1 Resposta à autoridade

Com base exclusivamente nos elementos preservados, **não é possível afirmar nem excluir** que o caso converge com o LockBit real (H1), que é imitação ou reutilização de marca (H2) ou que é falsa atribuição (H3). As três hipóteses permanecem **Inconclusivo**. O resultado não decorre de falta de esforço de coleta, e sim de que os elementos do caso disponíveis em fontes abertas não têm poder discriminante para separar as hipóteses.

### 9.2 Fundamentos

**O que converge, e por que não basta.** As três técnicas do caso aparecem nas três fontes técnicas sobre o LockBit, em todas as versões do ATT&CK conferidas (5.3). A convergência é real e verificável, mas ocorreria também com outra família ou com um imitador; por isso não passa de **Possível**. A ausência do domínio e do hash do caso nas fontes públicas é neutra.

**O pseudônimo e a marca.** A afirmação oficial de que LockBitSupp é operada por pessoa determinada foi registrada como informação externa (5.5) e não aproxima o caso do grupo real: pseudônimo, logotipo, nota de resgate e extensão de arquivo são o que um imitador reproduz com menos custo. Depois da Operação Cronos (fevereiro de 2024), com a infraestrutura apreendida e a persona exposta, o uso da marca por terceiros não pode ser descartado sem evidência técnica do próprio caso.

**As fontes.** O contexto institucional está bem estabelecido (objetos preservados com hash, canal do vídeo vinculado ao site da NCA, divergências registradas), mas a base é estreita em independência (5.2): a convergência entre as fontes é, em boa parte, a mesma informação contada por órgãos parceiros.

### 9.3 O que mudaria a conclusão

A distinção entre as hipóteses depende de evidência do próprio caso, que fontes abertas não fornecem:

1. **Preservação forense do equipamento e da mensagem originais** (L-01, L-02), para comparar indicadores de alto poder discriminante.
2. **Análise de amostra por perito em ambiente isolado** (L-05), o elemento mais capaz de separar H1 de H2. Segundo J-06, desde setembro de 2022 o construtor vazado do LockBit 3.0 permite que operadores de fora do grupo gerem o ransomware (“Non-LockBit affiliates able to use LockBit 3.0 after its builder was leaked”); mesmo uma amostra idêntica não bastaria para H1, e a análise teria de buscar o que distingue a operação do grupo (configuração, infraestrutura, canal de negociação).
3. **Registros de conexão por ordem judicial** (L-04) e **consulta às agências estrangeiras** por canal formal (L-03), para verificar a infraestrutura e a autenticidade da comunicação.

Se essas diligências produzirem indicadores discriminantes coincidentes com o LockBit (por exemplo, hash de amostra ou infraestrutura conhecida), H1 poderia subir para Provável; se apontarem construtor vazado ou infraestrutura sem relação com o grupo, H2 ganharia sustentação; indícios de plantio deliberado de marcas do LockBit sustentariam H3.

### 9.4 Contribuição do método

Para o Trabalho de Diplomação, o resultado inconclusivo é também um resultado sobre o framework: ele impediu que técnicas genéricas e um pseudônimo conhecido fossem lidos como atribuição. Contribuíram a separação entre informação externa, correlação e conclusão; a exigência de trecho literal e atribuição para relações declaradas; a revisão humana de cada entidade; a conferência de versões do ATT&CK; e o registro de divergências, erratas e lacunas. O processo também expôs um risco que a literatura de OSINT costuma omitir: ferramentas gravando dados do próprio investigador (localização e IP) nos artefatos preservados.

## 10. Ressalvas

- Acusações, alegações e sanções não são declaração de culpa; as ressalvas das fontes foram preservadas.
- Identidades vêm de fontes oficiais, sem comparação facial. Este texto identifica a pessoa nomeada pelas fontes só pelo identificador E-0073 até a decisão sobre dados pessoais (L-10); o nome consta nas fontes e no rascunho gerado.
- Metadados podem ser removidos ou alterados; sua ausência não prova adulteração.
- Resultado de busca reversa não prova autoria nem autenticidade.
- O pacote STIX 2.1 (`07_produtos/stix/cronos_lockbit_v1.json`) exporta técnicas, variantes e a persona LockBitSupp, sem o nome real e sem indicadores do caso.

## 11. Anexos

Manifesto e errata (`02_derivados/metadados/`), fichas de aquisição (`07_produtos/fichas/`), entidades revisadas (`03_extracao/entidades.csv`), conferência de versões do ATT&CK (`04_enriquecimento/`), grafo, linha do tempo e divergências (`05_grafo/`), matriz de evidências e lacunas (`06_validacao/`), pacote STIX 2.1 (`07_produtos/stix/`), corpus sanitizado (`07_produtos/corpus_sanitizado/`), figuras (`07_produtos/figuras/`, geradas por `scripts/gerar_figuras.py`) e scripts (`scripts/`).
