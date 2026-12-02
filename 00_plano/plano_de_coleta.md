# Finalidade
Verificar se os objetos do caso hipotético convergem com informações públicas sobre o LockBit ou representam imitação, reutilização de marca ou falsa atribuição. Declarando que o caso brasileiro é hipotético.

## Perguntas da Inteligência
1. Quais objetos, entidades, pseudônimos, organizações, localidades, técnicas e eventos aparecem nas fontes?
2. Quais fontes são primárias, quais são republicações e quais apenas interpretam dados de terceiros?
3. Os indicadores do caso hipotético convergem com os advisories e com o MITRE ATT&CK?
4. As imagens e o vídeo possuem proveniência verificável e contexto temporal consistente?
5. Quais conclusões permanecem inconclusivas e quais diligências formais seriam necessárias para avançar?
6. Como representar relações e graus de confiança sem sugerir autoria por mera proximidade em grafo?

## Objetos, Fontes e Uso

| Código | Objeto Público Real | Uso Investigativo |
| :--- | :--- | :--- |
| **J-01** | Vídeo da National Crime Agency: https://www.youtube.com/watch?v=qxsQ73uFFZc | SOCMINT e videografia: publicação, canal, descrição, quadros e contexto |
| **J-02** | NCA: International investigation disrupts the world’s most harmful cyber crime group | Fonte institucional sobre a Operação Cronos, participantes e eventos |
| **J-03** | NCA: LockBit leader unmasked and sanctioned | Pseudônimo LockBitSupp, identidade revelada, contexto e imagem |
| **J-04** | DOJ: U.S. and U.K. Disrupt LockBit Ransomware Variant | Cronologia, infraestrutura apreendida, acusações e cooperação internacional |
| **J-05** | U.S. Treasury: United States Sanctions Senior Leader of the LockBit Ransomware Group | Perfil, imagem, pseudônimo e sanções de Dmitry Khoroshev |
| **J-06** | CISA AA23-165A: Understanding Ransomware Threat Actors LockBit | Táticas, técnicas, procedimentos e indicadores técnicos |
| **J-07** | MITRE ATT&CK S1202 LockBit 3.0: https://attack.mitre.org/software/S1202/ | Classificação padronizada de comportamentos observados |

## Exclusões
1. Utilizar páginas institucionais, publicações públicas, artefatos sanitizados e indicadores já divulgados por fontes defensivas;
2. Não acessar sítios de vazamento, serviços ocultos, infraestrutura apreendida, contas ou perfis não públicos;
3. Não executar ransomware, baixar amostras, interagir com autores, vítimas ou investigados, nem movimentar criptoativos;
4. Não converter alegações, acusações ou sanções em declaração de culpa; preservar a linguagem e as ressalvas das fontes;
5. Não atribuir uma ocorrência ao LockBit apenas por logotipo, nota de resgate, extensão de arquivo ou pseudônimo;
6. Respeitar LGPD, Marco Civil, direitos autorais, termos de uso e regras de preservação de evidência digital.

## Critérios de Parada
Preservado com hash, cada PI com resposta classificada na escala de confiança, e nenhuma coleta nova além do escopo.

## Hipóteses Concorrentes
* **H1:** o caso converge com o LockBit real.
* **H2:** é imitação ou reutilização de marca.
* **H3:** é falsa atribuição.

## URLs efetivamente coletadas
| Código | URL registrada no manifesto | Primeira coleta (UTC) |
|---|---|---|
| J-01 | https://www.youtube.com/watch?v=qxsQ73uFFZc | 2026-12-01T02:42:31Z |
| J-02 | https://www.nationalcrimeagency.gov.uk/news/nca-leads-international-investigation-targeting-worlds-most-harmful-ransomware-group | 2026-12-01T02:30:26Z |
| J-03 | https://www.nationalcrimeagency.gov.uk/news/lockbit-leader-unmasked-and-sanctioned | 2026-12-01T02:30:30Z |
| J-04 | https://www.justice.gov/archives/opa/pr/us-and-uk-disrupt-lockbit-ransomware-variant | 2026-12-01T02:30:35Z |
| J-05 | https://home.treasury.gov/news/press-releases/jy2326 | 2026-12-01T02:30:55Z |
| J-06 | https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-165a | 2026-12-01T02:30:59Z |
| J-07 | https://attack.mitre.org/software/S1202/ | 2026-12-01T02:31:03Z |
| J-08 | https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-075a | 2026-12-01T03:58:16Z |

## Ampliação de escopo
- **J-08, CISA AA23-075A (#StopRansomware: LockBit 3.0)**, incluído em 2026-12-01.
  Motivo: J-06 remete a esse advisory para os IOCs e TTPs. Base: seção 4 (item 1) e seção 8.4 do documento (indicadores só de advisories públicos de fontes defensivas).
  Situação: a confirmar com o orientador.

## Objetos do caso hipotético (seção 2 do enunciado)
| Item do enunciado | Situação |
|---|---|
| Imagem da mensagem de extorsão | a definir |
| Referência ao pseudônimo LockBitSupp | citado só nas fontes públicas (J-03, J-05, J-06) |
| URL de publicação | a definir |
| Captura de perfil | a definir |
| Vídeo sobre a operação policial internacional | J-01 (real e público) |
| Indicadores técnicos do equipamento corporativo | sintéticos (`04_enriquecimento/caso_indicadores.csv`) |

## Disciplinas de inteligência (estado do piloto)
| Disciplina | Produto ou situação |
|---|---|
| OSINT, CYBINT | executados (preservação, extração, ATT&CK, IOCs de J-08) |
| SOCMINT | metadados do vídeo coletados; interações públicas não coletadas |
| IMINT | quadros extraídos; ExifTool e busca reversa pendentes |
| GEOINT | nenhum produto (produzir mapa contextual ou justificar a exclusão) |
| FININT | nenhum produto (contextualizar sanções e recompensas citadas ou justificar a exclusão) |
| HUMINT | depende das relações declaradas (pendentes) |

## Critérios de parada (operacionalização)
1. `python scripts/registrar.py verificar` sem nada fora de OK.
2. `python scripts/preflight.py` sem pendências, ou pendências declaradas como limitação no relatório.
3. Cada PI com resposta em `06_validacao/respostas_pi.md`, com nível da escala.
4. Nenhuma coleta fora de J-01 a J-08.

## Registro de alterações
- Correção da URL de J-01: o espaço do enunciado era quebra de linha do PDF.
- HTML do `curl` de J-02 e J-03 (HTTP 403) e de J-04 (página-casca) invalidados; PDFs do navegador usados como cópia principal (ver `notas_paginas.md`).
- Horários sempre em UTC; indicadores do caso sintéticos (`origem_do_dado=SINTETICO`).
- H1, H2 e H3 começam em "Inconclusivo" e só mudam com evidência independente.
