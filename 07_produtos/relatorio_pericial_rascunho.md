# Relatório técnico-pericial: Operação “Cronos Brasil” (RASCUNHO)

Gerado em 2026-12-02T20:39:51Z UTC; repositório no commit `1ccd5e2`. **Rascunho: todo conteúdo é proposta até revisão humana.**

O caso brasileiro é **hipotético** e os indicadores do caso são **sintéticos**. Os objetos institucionais são reais e públicos.

## 1. Finalidade
Verificar se os objetos do caso convergem com informações públicas sobre o LockBit ou representam imitação, reutilização de marca ou falsa atribuição, mantendo separadas informação pública, correlação técnica e conclusão pericial.

## 2. Questões de inteligência
- PI-01. Objetos, entidades, pseudônimos, organizações, localidades, técnicas e eventos presentes nas fontes
- PI-02. Papel de cada fonte: primária, republicação ou interpretação
- PI-03. Convergência dos indicadores com os advisories e com o MITRE ATT&CK
- PI-04. Proveniência e contexto temporal das imagens e do vídeo
- PI-05. Conclusões inconclusivas e diligências formais necessárias
- PI-06. Representação de relações e confiança sem sugerir autoria por proximidade

## 3. Material examinado
| Objeto | Fonte | URL | Arquivos | Primeira coleta (UTC) |
|---|---|---|---|---|
| J-01 | NCA (YouTube) | https://www.youtube.com/watch?v=qxsQ73uFFZc | 15 | 2026-12-01T02:42:31Z |
| J-02 | NCA | https://www.nationalcrimeagency.gov.uk/news/nca-leads-international-investigation-targeting-worlds-most-harmful-ransomware-group | 7 | 2026-12-01T02:30:26Z |
| J-03 | NCA | https://www.nationalcrimeagency.gov.uk/news/lockbit-leader-unmasked-and-sanctioned | 14 | 2026-12-01T02:30:30Z |
| J-04 | DOJ | https://www.justice.gov/archives/opa/pr/us-and-uk-disrupt-lockbit-ransomware-variant | 7 | 2026-12-01T02:30:35Z |
| J-05 | US Treasury | https://home.treasury.gov/news/press-releases/jy2326 | 9 | 2026-12-01T02:30:55Z |
| J-06 | CISA | https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-165a | 5 | 2026-12-01T02:30:59Z |
| J-07 | MITRE ATT&CK | https://attack.mitre.org/software/S1202/ | 5 | 2026-12-01T02:31:03Z |
| J-08 | CISA | https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-075a | 6 | 2026-12-01T03:58:16Z |

Integridade na geração: 78 arquivo(s) OK; 0 fora de OK. Fichas de aquisição em `07_produtos/fichas/`.

## 4. Metodologia e ferramentas
| Ferramenta | Versão |
|---|---|
| Google Lens (IA) | nao informada |
| beautifulsoup4 | 4.15.0 |
| chromium | Chromium 156.0.8078.114 built on Debian GNU/Linux 13 (trixie) |
| classificar_datas.py | python 3.13.5; pandas 3.1.2 |
| comparar_pai.py | python 3.13.5; pandas 3.1.2 |
| curl | 8.14.1 |
| edicao manual |  |
| exiftool | 13.25 |
| ffmpeg | 7.1.5-0+deb13u1 |
| ffprobe | 7.1.5-0+deb13u1 |
| firefox | Mozilla Firefox 153.8.0esr |
| mitre_comparar.py | python 3.13.5; pandas 3.1.2 |
| montar_ioc_j08.py | python 3.13.5; pandas 3.1.2 |
| pdfimages | 25.03.0 |
| pdftotext | 25.03.0 |
| tesseract | 5.5.0 |
| yt-dlp | 2026.11.23 |

Procedimentos: POP-01 e POP-02 (`07_produtos/`). Escala de confiança: Confirmado, Provável, Possível, Inconclusivo e Refutado.

## 5. Achados

### PI-01
| ID | Afirmação | Tipo | Nível | Independência | Limitações | Revisão |
|---|---|---|---|---|---|---|
| M-0001 | 8 de 8 objetos preservados e verificaveis por hash SHA-256; ausentes: nenhum | fato_observado | Confirmado |  | HTML do curl de J-02/J-03 (HTTP 403) e J-04 (pagina-casca) sao invalidos; o texto desses objetos veio do PDF | proposta (revisar) |

### PI-02
| ID | Afirmação | Tipo | Nível | Independência | Limitações | Revisão |
|---|---|---|---|---|---|---|
| M-0002 | Fontes classificadas por papel (primaria, republicacao, interpretacao); J-07 e interpretacao do MITRE sobre relatos de terceiros | inferencia | Provavel | J-04, J-05, J-06 e J-08 sao do governo dos EUA e nao sao independentes entre si; J-02 e J-03 sao da NCA (Reino Unido) | classificacao do analista, a confirmar por releitura de cada fonte (ver 00_plano/classificacao_fontes.md) | proposta (revisar) |

### PI-03
| ID | Afirmação | Tipo | Nível | Independência | Limitações | Revisão |
|---|---|---|---|---|---|---|
| M-0005 | No nivel de tecnica-mae, J-06 e J-07 listam 16 IDs em comum; 19 so em J-06; 15 so em J-07 | fato_observado | Confirmado | J-06 e J-07 sao fontes distintas (CISA e MITRE) | versoes do ATT&CK diferentes (13.1 e 20.1) e escopos diferentes (afiliados x software); mede convergencia de IDs, nao de comportamento | proposta (revisar) |
| M-0006 | Dos 5 indicadores do caso, 3 coincidem com valores das fontes publicas (Possivel) e 2 nao constam nelas (Inconclusivo) | correlacao | Possivel |  | indicadores do caso sao SINTETICOS; tecnicas genericas (ex.: criptografia para impacto) sao comuns a quase todo ransomware; a coincidencia nao prova autoria | proposta (revisar) |
| M-0011 | D-02: versao do ATT&CK: J-06 = 13.1 x J-07 = 20.1 | fato_observado | Confirmado |  | a divergencia e observada; a causa e inconclusiva. Tratamento: limita a comparacao de IDs entre fontes | proposta (revisar) |
| M-0012 | D-03: versao do ATT&CK: J-08 = 12 x J-07 = 20.1 | fato_observado | Confirmado |  | a divergencia e observada; a causa e inconclusiva. Tratamento: idem | proposta (revisar) |
| M-0013 | D-04: ID de tecnica no mesmo advisory: J-08 texto = T1078 e T1567 x J-08 link = t1078/002 e t1567/002 | fato_observado | Confirmado |  | a divergencia e observada; a causa e inconclusiva. Tratamento: usar o ID do texto e registrar a divergencia | proposta (revisar) |
| M-0014 | D-05: GUID da interface COM: J-08 trecho 1 = ultimo grupo com 11 caracteres x J-08 exemplo = ultimo grupo com 12 caracteres | fato_observado | Confirmado |  | a divergencia e observada; a causa e inconclusiva. Tratamento: divergencia interna da fonte; registrar as duas formas | proposta (revisar) |
| M-0015 | D-06: atualizacao da pagina: J-04 = publicado em 2024-02-20 x J-04 (Updated) = 2025-02-06 | fato_observado | Confirmado |  | a divergencia e observada; a causa e inconclusiva. Tratamento: usar a publicacao na cronologia e registrar a atualizacao | proposta (revisar) |

### PI-04
| ID | Afirmação | Tipo | Nível | Independência | Limitações | Revisão |
|---|---|---|---|---|---|---|
| M-0003 | Video J-01 publicado em 2024-02-29 no canal 'National Crime Agency' (id qxsQ73uFFZc); a publicacao de J-02 e J-04 e de 2024-02-20 (divergencia D-01, causa nao determinada); canal verificado segundo o YouTube: nao informado | fato_observado | Confirmado |  | a data e metadado da plataforma; a oficialidade do canal ainda depende do vinculo com o site da NCA (ate la: Provavel) | proposta (revisar) |
| M-0004 | Proveniencia das imagens oficiais: coletadas, analise a revisar | fato_observado | Confirmado |  | busca reversa e ExifTool: ausencia de metadados e achado; resultado de busca reversa nao prova autoria | proposta (revisar) |
| M-0010 | D-01: data de publicacao: J-02 e J-04 (NCA e DOJ) = 2024-02-20 x J-01 (YouTube) = 2024-02-29 | fato_observado | Confirmado |  | a divergencia e observada; a causa e inconclusiva. Tratamento: registrar sem concluir a causa | proposta (revisar) |

### PI-05
| ID | Afirmação | Tipo | Nível | Independência | Limitações | Revisão |
|---|---|---|---|---|---|---|
| M-0007 | H1 (converge com o LockBit real), H2 (imitacao/reuso de marca) e H3 (falsa atribuicao) permanecem sem evidencia independente suficiente para sustentar ou excluir qualquer uma | hipotese | Inconclusivo |  | nao atribuir por logotipo, nota de resgate, extensao de arquivo ou pseudonimo (secao 4 do documento) | proposta (revisar) |
| M-0008 | segundo a NCA (Reino Unido), no anuncio de sancoes: 'Dmitry Yuryevich Khoroshev' operaria_persona 'LockBitSupp' (modalidade: afirmacao) | informacao_externa | Confirmado | uma fonte por linha; nao fundir fontes | a fonte afirma; nao e conclusao propria; acusacao e sancao nao sao prova de culpa. Trecho: Khoroshev, AKA LockBitSupp, who thrived on anonymity | proposta (revisar) |
| M-0009 | segundo o Tesouro dos EUA (OFAC), na designacao de sancoes: 'Dmitry Yuryevich Khoroshev' operaria_persona 'LockBitSupp' (modalidade: designacao) | informacao_externa | Confirmado | uma fonte por linha; nao fundir fontes | a fonte afirma; nao e conclusao propria; acusacao e sancao nao sao prova de culpa. Trecho: Dmitry Yuryevich Khoroshev ( Khoroshev ), a Russian national and a leader of LockBit, is the primary operator of the well-known and public-facing LockBit-related cybercrime moniker, “LockBitSupp.” | proposta (revisar) |

## 6. Divergências observadas
| ID | Tema | Fonte A | Valor A | Fonte B | Valor B | Tratamento |
|---|---|---|---|---|---|---|
| D-01 | data de publicacao | J-02 e J-04 (NCA e DOJ) | 2024-02-20 | J-01 (YouTube) | 2024-02-29 | registrar sem concluir a causa |
| D-02 | versao do ATT&CK | J-06 | 13.1 | J-07 | 20.1 | limita a comparacao de IDs entre fontes |
| D-03 | versao do ATT&CK | J-08 | 12 | J-07 | 20.1 | idem |
| D-04 | ID de tecnica no mesmo advisory | J-08 texto | T1078 e T1567 | J-08 link | t1078/002 e t1567/002 | usar o ID do texto e registrar a divergencia |
| D-05 | GUID da interface COM | J-08 trecho 1 | ultimo grupo com 11 caracteres | J-08 exemplo | ultimo grupo com 12 caracteres | divergencia interna da fonte; registrar as duas formas |
| D-06 | atualizacao da pagina | J-04 | publicado em 2024-02-20 | J-04 (Updated) | 2025-02-06 | usar a publicacao na cronologia e registrar a atualizacao |

## 7. Limitações e pendências
- Indicadores do caso sintéticos; técnicas genéricas são comuns a quase todo ransomware.
- Versões do ATT&CK diferentes entre as fontes (12, 13.1 e 20.1) e escopos diferentes.
- J-04, J-05, J-06 e J-08 vêm do governo dos EUA e não são independentes entre si.

## 8. Lacunas e diligências formais
| ID | PI | Lacuna | Diligência proposta | Base | Responsável |
|---|---|---|---|---|---|
| L-01 | PI-05 | Equipamento corporativo e indicadores reais do caso nao disponiveis | Preservar imagem forense do equipamento com ficha de aquisicao e cadeia de custodia | ABNT NBR ISO/IEC 27037; CPP arts. 158-A a 158-F | Autoridade requisitante e perito |
| L-02 | PI-04 | Imagem da mensagem de extorsao e URL do caso sem metadados nem hash | Obter os originais e preserva-los com hash SHA-256 e analise de metadados (ExifTool) | ISO 27037; NIST SP 800-86 | Perito |
| L-03 | PI-05 | Autenticidade da nota (imitacao ou reuso de marca) nao verificavel com fontes abertas | Consulta formal as agencias estrangeiras (NCA, FBI) por canal de cooperacao policial ou juridica; confirmar o canal com a autoridade | Cooperacao internacional (autoridade central; confirmar com o orientador) | Autoridade requisitante |
| L-04 | PI-05 | Origem da comunicacao e infraestrutura do caso desconhecidas | Requisicao judicial de registros de conexao e de acesso a aplicacoes quando cabivel | Lei 12.965/2014 (Marco Civil da Internet) | Autoridade com ordem judicial |
| L-05 | PI-03 | Comparacao de amostras de codigo malicioso exige execucao ou analise de binarios | Analise por perito em ambiente isolado; fora do escopo do TD (o documento proibe baixar amostras e executar ransomware) | Procedimento pericial | Perito |
| L-06 | PI-02 | Fontes dos EUA (J-04, J-05, J-06, J-08) nao sao independentes entre si | Ampliar com fontes defensivas independentes e pecas processuais publicas; preservar cada uma com hash | Metodo do documento (secao 8) | Pesquisador |
| L-07 | PI-03 | IDs conferidos contra os dados oficiais do ATT&CK v12.1, v13.1 e v20.1 (F-0073 a F-0078): 57 de 62 sem divergencia; T1562, T1562.001 e T1070.001 revogadas na v20.1 (-> T1685, T1685.005); T1219 renomeada; tecnicas do caso (T1486, T1490, T1489) estaveis | Nenhuma adicional. Comparacoes entre fontes devem usar 04_enriquecimento/tecnicas_versoes_attack.csv (J-06 x J-07: 12 em comum apos mapear revogacoes, nao 11) | Metodo | Pesquisador |
| L-08 | PI-04 | Canal de J-01 vinculado ao site da NCA (pagina F-0070 incorpora video do mesmo canal); o video J-01 em si nao e incorporado no site | Nenhuma adicional para o canal. Opcional: localizar pagina da NCA que incorpore ou cite o video J-01 (qxsQ73uFFZc) | Metodo | Pesquisador |
| L-09 | PI-04 | Proveniencia das imagens oficiais parcial: ExifTool de J-03 e J-05 sem metadados de autoria; busca reversa feita so para J-03 (15 dominios sobre o caso); J-05 servida com last-modified 2026-08-19, posterior a publicacao | Limitacao declarada: busca reversa de J-05 nao realizada por decisao do pesquisador; ausencia de metadados nao prova adulteracao nem autenticidade | Metodo | Pesquisador |
| L-10 | PI-05 | Tratamento de dado pessoal de pessoa nominada pelas fontes no corpus final | Decidir com o orientador o que permanece no corpus sanitizado e no pacote STIX | LGPD (Lei 13.709/2018); secao 8 do documento | Pesquisador e orientador |

## 9. Conclusão (modelo)
Com base exclusivamente nos elementos preservados, **não é possível afirmar nem excluir** que o caso converge com o LockBit real (H1), é imitação ou reutilização de marca (H2) ou é falsa atribuição (H3). Nenhum indicador isolado, logotipo, nota de resgate, extensão de arquivo ou pseudônimo sustenta atribuição. A correlação técnica registrada alcança no máximo o nível Possível.

## 10. Ressalvas
- Acusações, alegações e sanções não são declaração de culpa; as ressalvas das fontes foram preservadas.
- Identidades vêm de fonte oficial, sem comparação facial.
- Metadados podem ser removidos ou alterados; a ausência não prova adulteração.
- Resultado de busca reversa não prova autoria nem autenticidade.
- Este rascunho cita pessoa nomeada pelas fontes: mantê-lo privado até a decisão sobre dados pessoais (LGPD; L-10).

## 11. Anexos
`02_derivados/metadados/manifesto.csv`; `07_produtos/fichas/`; `05_grafo/` (nós, arestas, grafo, linha do tempo); `06_validacao/`; `scripts/`.
