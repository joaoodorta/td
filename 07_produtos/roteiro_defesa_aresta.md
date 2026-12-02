# Roteiro para a defesa: rastreamento de uma aresta do grafo

Aresta escolhida: **A-0173**, `S-01 —compativel_com→ E-0113 (T1486)`, classe `correlacao_tecnica`, nível **Possível** (`05_grafo/arestas.csv`).
É a relação que mais se parece com "prova" de que o caso é LockBit, e por isso a melhor para mostrar o limite do método.

## 1. Da aresta à fonte

| Passo | Onde está | O que mostrar |
|---|---|---|
| 1. A aresta | `05_grafo/arestas.csv`, linha A-0173 | fonte `06_validacao/convergencia_indicadores.csv`; hash `e726595b…cecd2d`; tipo `correlacao`; justificativa "valor consta em fonte publica (J-06;J-07); compativel, sem prova de autoria; discriminante=baixo" |
| 2. A origem (S-01) | `04_enriquecimento/caso_indicadores.csv` e nó S-01 em `05_grafo/nos.csv` | indicador do caso: T1486, "equipamento corporativo (hipotetico)", `origem_do_dado=SINTETICO`, discriminante baixo |
| 3. O destino (E-0113) | `03_extracao/entidades.csv` e nó E-0113 | técnica T1486, citada em J-06 e J-07, revisada por joaoodorta; tipo `informacao_externa` |
| 4. Menções que ligam E-0113 às fontes | arestas A-0144 (J-06) e A-0145 (J-07) | classe `mencao`, Confirmado: a fonte contém o termo |
| 5. Trecho nas fontes | `03_extracao/texto/J-06.txt` (l. 674–676); `03_extracao/texto/J-07.txt` (l. 156–158) | J-06: "Data Encrypted for Impact / T1486 / LockBit 3.0 encrypts data on target systems…"; J-07: "T1486 / Data Encrypted for Impact / LockBit 3.0" |
| 6. Registro de custódia | `02_derivados/metadados/manifesto.csv` | **F-0013** `01_brutos/paginas/J-06.html` (CISA AA23-165A, curl, 2026-12-01T02:30:59Z, SHA-256 `1dcd7234…4ae505`); **F-0016** `01_brutos/paginas/J-07.html` (MITRE S1202, curl, 2026-12-01T02:31:03Z, SHA-256 `0f01429f…0173d0`). Texto extraído: F-0031 e F-0032; cópias pelo Firefox: F-0060 e F-0061 |
| 7. Conferência ao vivo | terminal | `sha256sum 01_brutos/paginas/J-06.html 01_brutos/paginas/J-07.html` deve repetir os hashes do manifesto; `python scripts/registrar.py verificar` confere todos os itens; ficha legível em `07_produtos/fichas/ficha_J-06.md` e `ficha_J-07.md` |

O mesmo hash aparece na aresta de menção (A-0144/A-0145), no nó E-0113 e no manifesto: é isso que liga a afirmação ao arquivo preservado.

## 2. Por que esta relação, sozinha, não sustenta atribuição

1. **O que a aresta afirma é pouco.** Ela diz que o valor do indicador do caso (T1486) *consta* em boletins sobre o LockBit. Não diz que o caso foi praticado pelo LockBit.
2. **Baixo poder discriminante.** Cifrar dados para causar impacto é o comportamento que define ransomware: quase toda família usa T1486. A coincidência é igualmente esperada se o autor for o LockBit, um imitador ou outro grupo.
3. **Direção do raciocínio.** "LockBit usa T1486" não implica "quem usa T1486 é LockBit".
4. **A fonte é informação externa.** J-06 e J-07 relatam o que governo e MITRE atribuem ao LockBit; o framework preserva e confere esse relato, não o observa no caso.
5. **Fontes pouco independentes.** CISA e MITRE descrevem o mesmo ecossistema a partir de relatos parcialmente comuns; duas menções não equivalem a duas observações independentes.
6. **O indicador é sintético** e não há artefato do equipamento (imagem forense, amostra) que confirme que T1486 ocorreu de fato (lacunas L-01 e L-05).
7. **Os indicadores discriminantes não convergem.** O domínio (S-04) e o hash (S-05), que poderiam separar LockBit de imitação, não constam nas fontes.

Por isso o validador do grafo (`scripts/validar_grafo.py`) impede que uma aresta de correlação seja marcada como Confirmado, e as hipóteses H1–H3 permanecem Inconclusivas (relatório v1, seções 5.5 e 9).

## 3. O que mudaria o nível

Uma amostra do binário comparada em ambiente isolado com o LockBit 3.0 (L-05), ou a infraestrutura do caso (domínio/hash) presente em fonte independente. Mesmo assim, o vazamento do construtor do LockBit 3.0 em setembro de 2022 (J-06) mantém a imitação como alternativa a ser excluída.
