# Roteiro de revisão de entidades

Preparado em 2026-12-02 a partir de `03_extracao/entidades_auto.csv`. **As colunas "sugestão" são propostas para agilizar a revisão, não decisões**: só o revisor humano aceita ou descarta, em `scripts/revisar_entidades.py`.

Aceitar significa "a fonte menciona esta entidade neste papel" (o script grava `Confirmado` + "mencionado em J-xx"). Não significa confirmação independente de identidade, autoria ou vínculo.

```
python3 scripts/revisar_entidades.py --revisor "<nome>" --tipo GRUPO_MALWARE
```
Sugestão de ordem: GRUPO_MALWARE → VARIANTE_MALWARE → PERSONA_ONLINE → PESSOA → ORGANIZACAO → LOCAL → CVE → TECNICA. O script é retomável (grava a cada decisão em `03_extracao/entidades.csv`).

## Fila: 105 entidades

| Tipo | Qtd | Observação |
|---|---|---|
| GRUPO_MALWARE | 1 | E-0001 LockBit |
| VARIANTE_MALWARE | 5 | E-0002 a E-0006 |
| PERSONA_ONLINE | 1 | E-0007 LockBitSupp |
| PESSOA | 1 | E-0073 (E-0072 e E-0074 já mesclados nela) |
| ORGANIZACAO | 10 | E-0062 a E-0071 |
| LOCAL | 18 | E-0044 a E-0061 |
| CVE | 7 | E-0008 a E-0014 |
| TECNICA | 62 | E-0075 a E-0136 |

Fora da fila (o script não revisa estes tipos): DATA (14, classificadas em `classificar_datas.py`), URL (17), DOMINIO_CITADO (8), DOMINIO (6 descartados automaticamente + E-0036 `pendente`).

## Pontos que pedem atenção

1. **E-0073 Dmitry Yuryevich Khoroshev (PESSOA).** A mescla com E-0072/E-0074 agora preserva as fontes: `objeto_origem` = J-03;J-05 (corrigido em `curar_auto.py` em 2026-12-02).
   - Motivo sugerido ao aceitar: "nome citado por J-05 (designação OFAC) e J-03 (sanção NCA/FCDO); identidade não verificada de forma independente; sem comparação facial".
2. **E-0007 LockBitSupp (PERSONA_ONLINE).** As fontes (J-03, J-05) *afirmam* que Khoroshev é LockBitSupp. Aceite como persona mencionada; o vínculo pessoa↔persona deve ser uma relação declarada ("a fonte afirma"), não uma fusão de entidades.
3. **Duplicatas de nome** (mesma entidade, linhas diferentes). Aceite ambas e cite a outra no motivo, ou descarte uma com "duplicata de E-xxxx":
   - E-0069 NCA ↔ E-0070 National Crime Agency
   - E-0058 U.S. ↔ E-0061 United States
   - E-0057 U.K. ↔ E-0060 United Kingdom
   - E-0064 Department of the Treasury ⊃ E-0071 OFAC (OFAC é um escritório do Tesouro; não são duplicata, são hierarquia)
4. **E-0046 China: contexto quebrado.** O trecho exemplo é "Germany and (https://www China", artefato da extração do link em J-03. Conferir na página original de J-03 antes de aceitar.
5. **E-0068 MITRE.** Aparece como autora do framework ATT&CK e de J-07, não como ator do caso. Aceitar com motivo "autor/mantenedor do ATT&CK" ou descartar como "sem papel no caso".
6. **Técnicas T1680, T1685, T1688 (J-07).** IDs recentes do ATT&CK (não existiam na v13.1 usada por J-06). São válidas como menção de J-07; registrar no motivo a versão do ATT&CK da página de J-07.
   - **Correção (L-07, 2026-12-02):** a versão anterior deste roteiro dizia para não fundir T1685 e T1562.001. Os dados oficiais do ATT&CK v20.1 registram T1562 e T1562.001 como revogadas por T1685, e T1070.001 por T1685.005. Para comparar J-06 (v13.1) com J-07 (v20.1), use `04_enriquecimento/tecnicas_versoes_attack.csv`.
7. **Técnicas e CVEs vêm todas de J-06/J-07** (CISA e MITRE). Lembrete do relatório: as fontes do governo dos EUA não são independentes entre si.

## Sugestões por tipo

### GRUPO_MALWARE, VARIANTE_MALWARE, PERSONA_ONLINE
| ID | Valor | Fontes | Sugestão |
|---|---|---|---|
| E-0001 | LockBit | J-02 a J-07 | aceitar |
| E-0002 | LockBit 2.0 | J-06, J-07 | aceitar |
| E-0003 | LockBit 3.0 | J-05, J-06, J-07 | aceitar |
| E-0004 | LockBit Black | J-06, J-07 | aceitar; J-06 diz "LockBit 3.0, also known as LockBit Black" |
| E-0005 | LockBit Green | J-06 | aceitar; fonte única |
| E-0006 | LockBit Red | J-06 | aceitar; J-06 diz "LockBit 2.0, also known as LockBit Red" |
| E-0007 | LockBitSupp | J-03, J-05, J-06 | aceitar (ver ponto 2) |

### PESSOA
| ID | Valor | Fontes | Sugestão |
|---|---|---|---|
| E-0073 | Dmitry Yuryevich Khoroshev | J-03, J-05 | aceitar com o motivo do ponto 1 |

### ORGANIZACAO
| ID | Valor | Fontes | Sugestão |
|---|---|---|---|
| E-0062 | CISA | J-06, J-07 | aceitar |
| E-0063 | Department of Justice | J-02 a J-05 | aceitar |
| E-0064 | Department of the Treasury | J-03 a J-05 | aceitar |
| E-0065 | Europol | J-02 a J-04 | aceitar |
| E-0066 | FBI | J-02 a J-04, J-06, J-07 | aceitar |
| E-0067 | FCDO | J-03 | aceitar; fonte única |
| E-0068 | MITRE | J-06, J-07 | decidir (ponto 5) |
| E-0069 | NCA | J-02 a J-04 | aceitar |
| E-0070 | National Crime Agency | J-02 a J-05 | aceitar como duplicata de E-0069 ou descartar |
| E-0071 | OFAC | J-03, J-05 | aceitar |

### LOCAL
Todos são países citados como alvo, parceiro de operação ou origem. Sugestão: aceitar, exceto onde indicado.

| ID | Valor | Papel na fonte | Observação |
|---|---|---|---|
| E-0044 | Australia | sancionou (J-03) | |
| E-0045 | Canada | parceiro (RCMP) | |
| E-0046 | China | país atingido | conferir contexto (ponto 4) |
| E-0047 | Finland | apoio à operação | |
| E-0048 | France | parceiro / atingido | |
| E-0049 | Germany | parceiro / atingido | |
| E-0050 | Japan | parceiro | |
| E-0051 | Netherlands | parceiro | |
| E-0052 | New Zealand | coautor de J-06 (CERT NZ) | |
| E-0053 | Poland | local de prisão (J-02) | fonte única |
| E-0054 | Russia | origem citada | |
| E-0055 | Sweden | parceiro | |
| E-0056 | Switzerland | parceiro | |
| E-0057 | U.K. | | duplicata de E-0060 |
| E-0058 | U.S. | | duplicata de E-0061 |
| E-0059 | Ukraine | local de prisão (J-02) | fonte única |
| E-0060 | United Kingdom | | |
| E-0061 | United States | | |

### CVE
Todas de J-06, citadas como vulnerabilidades exploradas por afiliados. Sugestão: aceitar todas (E-0008 a E-0014), com o motivo "citada por J-06; não observada no caso".

### TECNICA
62 IDs ATT&CK de J-06 (tabelas da CISA) e J-07 (página do MITRE). Os trechos conferem com o nome oficial da técnica em todos os casos verificados. Sugestão: aceitar, com atenção ao ponto 6 (T1680, T1685, T1688). Se usar o aceite em lote (`t`), revise antes uma amostra de pelo menos 10, incluindo as três acima.
