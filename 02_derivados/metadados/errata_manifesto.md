# Errata do manifesto

O `manifesto.csv` só recebe acréscimos: uma linha registrada não é editada. Correções de registros anteriores ficam aqui, e este arquivo é registrado no manifesto.

## E-01 · F-0045 (`02_derivados/metadados/J-05_img01_exif.json`): arquivo vazio
- Encontrado em 2026-12-02: o arquivo tem 0 bytes. O SHA-256 registrado (`e3b0c442…b855`) é o de um arquivo vazio. O ExifTool rodou sem a imagem de J-05, que nunca tinha sido coletada (não havia `01_brutos/imagens/J-05_img01.jpg`).
- Correção: imagem baixada do servidor do Tesouro e registrada (F-0066, cabeçalhos HTTP em F-0067). ExifTool refeito em `J-05_img01_exif_v2.json` (F-0068).
- F-0045 continua no manifesto como registro do erro e não deve ser usado como evidência.

## E-02 · F-0046 (`01_brutos/imagens/J-03_img01.jpg`): legenda não preenchida e URL duplicada
- A observação termina em `legenda: COLE_A_LEGENDA`, um texto de modelo que nunca foi preenchido.
- A página de J-03 não tem legenda formal para a imagem. O texto alternativo é `DK1`, e a frase ao lado diz: "The sanctions against Russian national Dmitry Khoroshev (pictured), the administrator and developer of the LockBit ransomware group…". Fonte: cópia Firefox de J-03, `01_brutos/paginas/J-03_firefox.html`.
- J-03_img01.jpg (843×1156) tem a mesma proporção da imagem DK1 exibida na página (275×377).
- O campo `url` de F-0046 (e de F-0047) contém a URL duas vezes, separadas por quebra de linha. A URL correta é `https://www.nationalcrimeagency.gov.uk/news/lockbit-leader-unmasked-and-sanctioned`.
