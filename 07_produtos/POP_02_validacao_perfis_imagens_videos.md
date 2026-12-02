# POP-02. Validação de perfis, imagens, vídeos e publicações institucionais (rascunho)

## A. Publicações institucionais
1. Órgão, título, data de publicação e data de revisão exibidos na página.
2. Separar texto do órgão, citação e interpretação do pesquisador.
3. Classificar o papel: primária, republicação ou interpretação. Relatos de ato de outro órgão (por exemplo, recompensa ou sanção de terceiro) mantêm a atribuição ao órgão original.
4. Acusação, alegação e sanção não são declaração de culpa. Preservar as ressalvas da fonte (por exemplo, presunção de inocência).

## B. Vídeo e rede social
1. Registrar título, canal, identificador, data de publicação, duração e métricas, estas sempre com o horário da coleta (dados voláteis).
2. A oficialidade do canal exige vínculo no site do órgão (página que liga ao canal ou ao vídeo). Sem o vínculo, o nível é "Provável".
3. Comparar a data do vídeo com a das publicações escritas. Divergência fica registrada, com causa inconclusiva.
4. Quadros: um arquivo por timestamp, com o hash do vídeo de origem na observação.

## C. Imagens
1. Obter só de página oficial, com legenda e contexto. Se vier extraída de PDF, registrar que não é o arquivo original do servidor.
2. ExifTool. Separar campos de origem (Make, Software, Creator, datas, GPS) de campos do arquivo local (File*), que descrevem a cópia e não a publicação.
3. Ausência de metadados é achado e não prova adulteração. Metadados podem ser removidos ou alterados.
4. Busca reversa (TinEye e Google Lens): uma linha por imagem e por serviço, com UTC, domínios observados, data mais antiga indexada e captura de tela registrada. O resultado não prova autoria nem autenticidade.

## D. Identidade
1. Não concluir identidade por semelhança facial. A identificação de uma pessoa vem da legenda ou do texto de fonte oficial, citada com atribuição.
2. Nomes, aliases, fotos e perfis podem ser copiados ou personificados.

## E. Resumos e ferramentas de IA
1. Resumo gerado por IA (por exemplo, a visão geral do Lens) é interpretação e não resultado de busca. Registrar com a origem declarada, nível "Inconclusivo", e não usar em relação do grafo.
2. Qualquer frase de identificação por aparência é descartada.

## F. Decisão de nível
Confirmado, Provável, Possível, Inconclusivo ou Refutado, conforme a escala do projeto. "Confirmado" em relação declarada significa "a fonte afirma", e em achado mecânico significa "observado no arquivo preservado". Nunca significa "verdadeiro no mundo".
