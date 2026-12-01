# Respostas às perguntas de inteligência (rascunho)

## PI-01. Objetos, entidades, pseudônimos, organizações, localidades, técnicas e eventos
Resposta: [N] objetos preservados; [N] entidades revisadas por tipo ([ver 03_extracao/entidades.csv]).
Aliases tratados como entidades distintas: grupo/malware, variantes e persona online.
Nível: Confirmado (para "a fonte menciona"). Lacunas: [pendências do pré-voo].

## PI-02. Primárias, republicações e interpretações
Resposta: [tabela de 00_plano/classificacao_fontes.md]. Independência: J-04, J-05, J-06 e J-08 são do governo dos EUA e não valem como fontes independentes entre si.
Nível: Provável (classificação do analista).

## PI-03. Os indicadores convergem com os advisories e o ATT&CK?
Resposta: [contagens da matriz]. Os indicadores do caso são sintéticos. A coincidência de técnicas genéricas permite no máximo "Possível".
Nível: Possível. Limitação: versões do ATT&CK distintas (13.1, 12 e 20.1) e escopos diferentes.

## PI-04. Proveniência e contexto temporal de imagens e vídeo
Resposta: vídeo publicado em [data] pelo canal [nome]; divergência de [N] dias em relação aos comunicados (causa não determinada).
Imagens: [coletadas / não coletadas].
Nível: [Confirmado para o metadado; oficialidade do canal Provável até haver vínculo no site da NCA].

## PI-05. Conclusões inconclusivas e diligências formais
Resposta: H1, H2 e H3 permanecem Inconclusivo. Diligências em 06_validacao/lacunas_diligencias.csv.
Nível: Inconclusivo.

## PI-06. Representação de relações e confiança sem sugerir autoria por proximidade
Resposta: quatro classes de aresta (fonte primária, menção, correlação técnica, hipótese), distintas visualmente; correlação e hipótese nunca Confirmado; relação declarada exige trecho literal e atribuição; coocorrência não vira aresta; tamanho dos nós fixo (centralidade não é evidência).
Nível: Confirmado (é uma propriedade do método, verificável em scripts/validar_grafo.py).
