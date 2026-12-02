# Ficha de aquisição e preservação: J-05

Gerada em 2026-12-02T20:07:28Z (UTC) a partir de `02_derivados/metadados/manifesto.csv`.

- Fonte(s): US Treasury
- URL(s): https://home.treasury.gov/news/press-releases/jy2326

| Ficha | Data/hora UTC | Ferramenta | Versão | Parâmetros | Arquivo | SHA-256 | Bytes | Hash hoje | Obs. |
|---|---|---|---|---|---|---|---|---|---|
| F-0010 | 2026-12-01T02:30:55Z | curl | 8.14.1 | -sSL -D | 01_brutos/paginas/J-05.html | 8c384b3a205ca75da3044620d017524de5ffa2f8f2d0fabebb4396449ea7998c | 75896 | OK |  |
| F-0011 | 2026-12-01T02:30:55Z | curl | 8.14.1 | -sSL -D (cabecalhos) | 01_brutos/paginas/J-05_headers.txt | 14a289f1a4a2baded56b019ad7c3c284df59120dae1b39b5aac26ff3b859b2de | 779 | OK |  |
| F-0012 | 2026-12-01T02:30:55Z | chromium | Chromium 156.0.8078.114 built on Debian GNU/Linux 13 (trixie) | --headless --print-to-pdf --no-pdf-header-footer | 01_brutos/paginas/J-05.pdf | fcd4a41b2095dcecf5f2d10a7f9e8ff19fda110a357e7e02ee279861b4e82727 | 208628 | OK |  |
| F-0030 | 2026-12-01T03:06:13Z | beautifulsoup4 | 4.15.0 | html.parser; get_text | 03_extracao/texto/J-05.txt | d7333a9397a8ed5d9910c6c0d79ee78a337be2b19d16262e7b4b11e5083b30c1 | 16449 | OK | origem=01_brutos/paginas/J-05.html sha256=8c384b3a205ca75da3044620d017524de5ffa2f8f2d0fabebb4396449ea7998c |
| F-0045 | 2026-12-01T12:21:33Z | exiftool | 13.25 | -json | 02_derivados/metadados/J-05_img01_exif.json | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | 0 | OK |  |
| F-0059 | 2026-12-02T11:22:25Z | firefox | Mozilla Firefox 153.8.0esr | captura integral manual | 01_brutos/paginas/J-05_captura.png | 05d37b02e157f8c6209c5b08286fbfe5907b2c3ba42b1e42e8d0015fb2b17e25 | 1321913 | OK | coleta manual; data_utc = mtime do arquivo (registro posterior) |

Responsável pela coleta: ____________________   Revisor: ____________________   Data: ____________
