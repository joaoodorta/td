# Ficha de aquisição e preservação: J-03

Gerada em 2026-12-02T17:50:21Z (UTC) a partir de `02_derivados/metadados/manifesto.csv`.

- Fonte(s): Google Lens, Google Lens (resumo gerado por IA), NCA, derivado do projeto
- URL(s): , https://lens.google.com, https://www.nationalcrimeagency.gov.uk/news/lockbit-leader-unmasked-and-sanctioned, https://www.nationalcrimeagency.gov.uk/news/lockbit-leader-unmasked-and-sanctioned
https://www.nationalcrimeagency.gov.uk/news/lockbit-leader-unmasked-and-sanctioned, n/a (busca por envio da imagem J-03_img01.jpg)

| Ficha | Data/hora UTC | Ferramenta | Versão | Parâmetros | Arquivo | SHA-256 | Bytes | Hash hoje | Obs. |
|---|---|---|---|---|---|---|---|---|---|
| F-0004 | 2026-12-01T02:30:30Z | curl | 8.14.1 | -sSL -D | 01_brutos/paginas/J-03.html | 3c2a2b3d779e25c77b2b62a6f0b2e2436e017d5ab6ac8f1ba0cce55761eb03d3 | 195 | OK |  |
| F-0005 | 2026-12-01T02:30:30Z | curl | 8.14.1 | -sSL -D (cabecalhos) | 01_brutos/paginas/J-03_headers.txt | 034b3210679b374a1a816d62c5a54a9752bc90a680413465c8ec761c79bb5908 | 203 | OK |  |
| F-0006 | 2026-12-01T02:30:30Z | chromium | Chromium 156.0.8078.114 built on Debian GNU/Linux 13 (trixie) | --headless --print-to-pdf --no-pdf-header-footer | 01_brutos/paginas/J-03.pdf | dd2221f29746ccb365459c963cd430fb56b050dbd4e630b2e725c4b7e029c506 | 3880013 | OK |  |
| F-0028 | 2026-12-01T03:06:12Z | pdftotext | 25.03.0 | -layout | 03_extracao/texto/J-03.txt | a39bc2d55108ba44e7fad3bbf8ef87e7a6a24258620781ed9f228361d1baf226 | 11111 | OK | origem=01_brutos/paginas/J-03.pdf sha256=dd2221f29746ccb365459c963cd430fb56b050dbd4e630b2e725c4b7e029c506 |
| F-0046 | 2026-12-01T12:28:06Z | pdfimages | 25.03.0 | -all | 01_brutos/imagens/J-03_img01.jpg | d6ad92abf7d6e55cb7383e16ff4ef0c33fa25f4aed0f10c83d9584c8f8b74b3c | 78478 | OK | extraida do PDF preservado (J-03.pdf sha256=dd2221f29746ccb365459c963cd430fb56b050dbd4e630b2e725c4b7e029c506); NAO e o arquivo original do servidor; legenda: COLE_A_LEGENDA |
| F-0047 | 2026-12-01T12:28:07Z | exiftool | 13.25 | -json | 02_derivados/metadados/J-03_img01_exif.json | 9414d3f186448676384ebd45ae49bab5ff9b0f68348775cfb533f734681b79bf | 773 | OK |  |
| F-0048 | 2026-12-01T12:33:55Z | Google Lens (IA) | nao informada | upload de J-03_img01.jpg | 02_derivados/metadados/busca_reversa.md | 9e995c37edeea5c192ab9f34057ba0d121a95beb6d0174da9d6b0cbf53b31ae5 | 939 | OK | texto gerado por IA a partir da imagem; interpretacao, nao resultado de busca; NAO usar como evidencia de identidade; data_utc = mtime do arquivo |
| F-0049 | 2026-12-02T02:16:03Z | exiftool | 13.25 | exiftool J-03_img01.jpg (saida em texto) | 02_derivados/metadados/exiftoolIMG.txt | 8375e892573be42e2d3c02fb8e550f2ca9127e83e4f08536f567832596e4c8a5 | 1012 | OK | metadados de 01_brutos/imagens/J-03_img01.jpg; nome fora do padrao ({objeto}_{img}_exif); data_utc = mtime do arquivo |
| F-0053 | 2026-12-02T03:50:44Z | firefox | Mozilla Firefox 153.8.0esr | captura integral manual | 01_brutos/paginas/J-03_captura.png | 2fad1794264d18f6d4645f0650c75df6157b74be702cabd2c83179b79717bfee | 2613104 | OK | coleta manual; data_utc = mtime do arquivo (registro posterior) |
| F-0054 | 2026-12-02T11:19:00Z | firefox | Mozilla Firefox 153.8.0esr | salvamento manual, pagina completa | 01_brutos/paginas/J-03_firefox.html | 57676061b71fa2b9cf109d6ac99d2ebe76ddbff0b2d349ebad66770c98d5dc76 | 62765 | OK | coleta manual; data_utc = mtime do arquivo (registro posterior) |
| F-0055 | 2026-12-02T11:20:00Z | firefox | Mozilla Firefox 153.8.0esr | recursos da pagina salva (pasta compactada) | 01_brutos/paginas/J-03_firefox_files.tar.gz | 62629d1035efa43dae7d9ebfc1698b8791423f9a2f2cbf08bbb6f4cfe1cbce4f | 4500338 | OK | recursos da copia Firefox; hash do tar.gz |
| F-0064 | 2026-12-02T17:39:16Z | firefox | Mozilla Firefox 153.8.0esr | captura integral manual da pagina de resultados | 02_derivados/metadados/busca_reversa_J-03_img01_lens.png | ff28e210baf64d5bde0a5def76b95e20c70f2bf764409e1cfc9bdf71d7913009 | 1906043 | OK | busca reversa de J-03_img01.jpg; data_utc = mtime do arquivo (registro posterior); visao geral de IA presente na pagina e ignorada; local do pesquisador exibido pelo Google tarjado (png) e substituido por [local removido] (html) antes do versionamento por ser dado pessoal; hash e tamanho sao do arquivo tarjado |
| F-0065 | 2026-12-02T17:39:41Z | firefox | Mozilla Firefox 153.8.0esr | salvamento manual, pagina completa | 02_derivados/metadados/busca_reversa_J-03_img01_lens.html | cc024116c532ac95c575e7c3a811652524c9f5d719fc085ccd49eb9e76a36be4 | 1855435 | OK | busca reversa de J-03_img01.jpg; data_utc = mtime do arquivo (registro posterior); visao geral de IA presente na pagina e ignorada; local do pesquisador exibido pelo Google tarjado (png) e substituido por [local removido] (html) antes do versionamento por ser dado pessoal; hash e tamanho sao do arquivo tarjado |

Responsável pela coleta: ____________________   Revisor: ____________________   Data: ____________
