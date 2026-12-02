# Guia Operacional de Fusão de Inteligências em Investigações Cibernéticas (rascunho)
Caso de validação: Operação "Cronos Brasil" (hipotético; objetos institucionais reais e públicos). Revisão pelo orientador pendente.

## 1. Princípio
Separar sempre três camadas: informação pública (o que a fonte diz), correlação técnica (o que coincide) e conclusão pericial (o que a evidência sustenta).
Nenhum logotipo, nota de resgate, extensão de arquivo, pseudônimo ou proximidade em grafo atribui um caso a um grupo.

## 2. Fluxo
| Etapa | O que fazer | Ferramenta do projeto | Produto |
|---|---|---|---|
| 1 Planejamento | Perguntas, objetos, exclusões, critério de parada | `00_plano/plano_de_coleta.md` | Plano e matriz inicial |
| 2 Preservação | HTML, PDF, captura, vídeo, imagem; hash e UTC | `coletar_paginas.sh`, `registrar.py` | Manifesto e fichas (`gerar_fichas.py`) |
| 3 Extração | Texto, entidades, datas, técnicas, IOCs | `extrair_texto.py`, `extrair_candidatos.py`, `montar_ioc_j08.py` | Tabelas candidatas |
| 4 Enriquecimento | ATT&CK, comparação entre fontes | `mitre_comparar.py`, `comparar_pai.py` | Camada e tabelas |
| 5 Fusão | Nós, arestas, relações declaradas | `construir_grafo.py`, `declarar_relacao.py` | Grafo, linha do tempo |
| 6 Validação | Escala de confiança, lacunas | `validar_grafo.py`, `gerar_matriz.py` | Matriz, respostas, diligências |
| 7 Disseminação | Relatório, STIX, corpus sanitizado | `gerar_relatorio.py`, `gerar_stix.py`, `sanitizar_corpus.py` | Produtos finais |
Cadeia completa: `scripts/refazer_tudo.sh`. Conferência de pendências: `scripts/preflight.py`.

## 3. Escala de confiança
Confirmado, Provável, Possível, Inconclusivo e Refutado.
- Em achado mecânico, "Confirmado" significa "observado no arquivo preservado".
- Em relação declarada, significa "a fonte afirma", com trecho literal e atribuição.
- Nunca significa "verdadeiro no mundo".
- Correlação técnica e hipótese nunca ficam "Confirmado".
- Fontes do mesmo ecossistema (por exemplo, agências dos EUA) não contam como independentes entre si.

## 4. Regras que os scripts impõem
1. Arquivo registrado fica somente leitura; falha não se apaga nem se edita (recoleta com outro nome).
2. Coocorrência no texto não vira aresta; relação exige trecho literal verificado no texto preservado.
3. Aliases não se fundem: grupo, variante e persona online são entidades distintas até uma fonte oficial relacionar.
4. Indicador do caso só chega a "Possível" por coincidência com lista pública.
5. Texto de busca reversa que sugere identidade por semelhança é recusado; identidade vem de fonte oficial.
6. Pacote STIX sai sem Indicators; o corpus sanitizado é verificado contra vazamento de nome.

## 5. Erros reais do piloto (use no treinamento)
| Sintoma | Causa | Prevenção |
|---|---|---|
| Dois objetos com o mesmo SHA-256 | `curl` recebeu a mesma página de bloqueio (HTTP 403) | Conferir status, título e tamanho; comparar hashes entre objetos |
| HTML de 2 KB com título vazio | Página-casca dependente de JavaScript | Usar o PDF do navegador e registrar a limitação |
| `argparse` recusa `-layout` | Valor de parâmetro começa com `-` | Passar `--parametros=VALOR` |
| Arquivo derivado criado, registro falhou | Script gravou antes de registrar | Conferir o manifesto antes de rodar de novo |
| CSV não lê (campos a mais) | Vírgula em texto livre sem aspas | Gravar CSV com o módulo `csv` |
| Imagem "Confirmado" na matriz só por existir | Regra baseada em existência de arquivo | Validar por conteúdo, não por presença |
| Resumo de IA com "parece ser [pessoa]" | Interpretação tratada como resultado de busca | Registrar a origem, nível Inconclusivo, filtro de linguagem |
| Data de publicação trocada | 20/02/2024 em J-05 era evento citado | Classificar a natureza de cada data |
| Divergência aparente de técnicas ATT&CK | Versões 12, 13.1 e 20.1; escopos diferentes | Registrar versões; comparar também na técnica-mãe |
| Placeholder literal executado | `NUMERO_DA_VERSAO` e trecho-modelo colados | Scripts recusam valor inválido |
| Lock e `__pycache__` no git | `.gitignore` tardio | Criar o `.gitignore` no Passo 0 |
| Mensagem de commit afirma o que não foi feito | Comandos encadeados sem `&&` | Commit só depois de teste bem-sucedido |

## 6. Antes de congelar uma versão (`_v1`)
1. `python scripts/registrar.py verificar` sem nada fora de OK.
2. `python scripts/preflight.py`: pendências resolvidas ou declaradas como limitação.
3. Matriz revisada linha a linha ("proposta (revisar)" substituída por revisão humana).
4. `python scripts/sanitizar_corpus.py` com `saida=0`.
5. Decisão do orientador sobre dados pessoais (lacuna L-10) antes de qualquer publicação.

## 7. Limitações do piloto
Indicadores do caso sintéticos; nenhuma amostra de código analisada; relações declaradas e curadoria de entidades dependem de revisão humana; STIX com AttackPatterns identificados só pelo ID da técnica.
