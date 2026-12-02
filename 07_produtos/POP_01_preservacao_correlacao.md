# POP-01. Preservação e correlação de fontes abertas multimodais (rascunho)
Base: ABNT NBR ISO/IEC 27037; NIST SP 800-86; CPP arts. 158-A a 158-F (cadeia de custódia); LGPD; Marco Civil da Internet.
Fora do escopo: sítios de vazamento, serviços ocultos, infraestrutura apreendida, amostras de malware, contato com autores, vítimas ou investigados, movimentação de criptoativos.

## 1. Antes de coletar
1. Definir perguntas, objetos, exclusões e critério de parada (`00_plano/plano_de_coleta.md`).
2. Ambiente isolado (venv), versões das ferramentas registradas, todos os horários em UTC.
3. URLs só de páginas oficiais, conferidas no navegador. Nunca de memória.

## 2. Coletar
1. Página: HTML com cabeçalhos HTTP (`curl -sSL -D`), PDF (Chromium headless), captura integral e cópia pelo Firefox.
2. Vídeo: metadados públicos (`yt-dlp --skip-download --write-info-json`), arquivo do vídeo oficial, quadros por FFmpeg ligados ao timestamp.
3. Imagem: só de página oficial, com legenda, origem e contexto; ExifTool.
4. Advisory técnico: extrair indicadores apenas de advisories públicos e neutralizá-los (`hxxp`, `[.]`).

## 3. Validar o conteúdo antes de usá-lo
1. Status HTTP 200, título esperado, tamanho plausível, ausência de página de bloqueio.
2. Dois objetos diferentes com o mesmo hash indicam resposta de bloqueio.
3. Falha não se apaga nem se edita: o arquivo inválido fica no manifesto com observação, e a recoleta usa outra ferramenta ou outro nome.
4. Texto derivado de PDF ou HTML guarda o hash do arquivo de origem na observação.

## 4. Registrar
1. Cada arquivo entra no manifesto por `scripts/registrar.py` (SHA-256, UTC, ferramenta, versão, parâmetros). O arquivo fica somente leitura.
2. Valor de parâmetro que começa com `-` vai como `--parametros=VALOR`.
3. Coleta registrada depois do fato usa o `mtime` como `data_utc` e anota "registro posterior".
4. Conferir a integridade antes de cada commit: `python scripts/registrar.py verificar`.
5. Vídeos não vão para o git (`.gitignore`); o hash fica no manifesto.

## 5. Correlacionar
1. Entidades saem do texto preservado, e uma pessoa revisa cada uma. Extração automática nunca vale como "Confirmado".
2. Aliases não se fundem. Grupo, variante e persona online são entidades distintas até uma fonte oficial estabelecer a relação.
3. Coocorrência no texto não é relação. A relação entra com trecho literal da fonte e atribuição (`declarar_relacao.py`).
4. Quatro classes de aresta: fonte primária, menção, correlação técnica e hipótese. Correlação e hipótese nunca ficam "Confirmado".
5. Fontes do mesmo ecossistema (por exemplo, agências dos EUA) não valem como independentes entre si.
6. Divergências entre fontes ficam registradas sem que se conclua a causa.

## 6. Congelar
1. Versões finais ganham sufixo `_v1`, são registradas no manifesto e nunca mais editadas. Mudança gera `_v2`.
2. Só congelar com o preflight limpo, ou com as pendências declaradas como limitação.
