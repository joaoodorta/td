# Ficha de aquisição e preservação: J-05

Gerada em 2026-12-02T20:23:12Z (UTC) a partir de `02_derivados/metadados/manifesto.csv`.

- Fonte(s): US Treasury, derivado do projeto
- URL(s): , https://home.treasury.gov/news/press-releases/jy2326, https://home.treasury.gov/system/files/136/jy2326-dmitry.jpg

| Ficha | Data/hora UTC | Ferramenta | Versão | Parâmetros | Arquivo | SHA-256 | Bytes | Hash hoje | Obs. |
|---|---|---|---|---|---|---|---|---|---|
| F-0010 | 2026-12-01T02:30:55Z | curl | 8.14.1 | -sSL -D | 01_brutos/paginas/J-05.html | 8c384b3a205ca75da3044620d017524de5ffa2f8f2d0fabebb4396449ea7998c | 75896 | OK |  |
| F-0011 | 2026-12-01T02:30:55Z | curl | 8.14.1 | -sSL -D (cabecalhos) | 01_brutos/paginas/J-05_headers.txt | 14a289f1a4a2baded56b019ad7c3c284df59120dae1b39b5aac26ff3b859b2de | 779 | OK |  |
| F-0012 | 2026-12-01T02:30:55Z | chromium | Chromium 156.0.8078.114 built on Debian GNU/Linux 13 (trixie) | --headless --print-to-pdf --no-pdf-header-footer | 01_brutos/paginas/J-05.pdf | fcd4a41b2095dcecf5f2d10a7f9e8ff19fda110a357e7e02ee279861b4e82727 | 208628 | OK |  |
| F-0030 | 2026-12-01T03:06:13Z | beautifulsoup4 | 4.15.0 | html.parser; get_text | 03_extracao/texto/J-05.txt | d7333a9397a8ed5d9910c6c0d79ee78a337be2b19d16262e7b4b11e5083b30c1 | 16449 | OK | origem=01_brutos/paginas/J-05.html sha256=8c384b3a205ca75da3044620d017524de5ffa2f8f2d0fabebb4396449ea7998c |
| F-0045 | 2026-12-01T12:21:33Z | exiftool | 13.25 | -json | 02_derivados/metadados/J-05_img01_exif.json | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | 0 | OK |  |
| F-0059 | 2026-12-02T11:22:25Z | firefox | Mozilla Firefox 153.8.0esr | captura integral manual | 01_brutos/paginas/J-05_captura.png | 05d37b02e157f8c6209c5b08286fbfe5907b2c3ba42b1e42e8d0015fb2b17e25 | 1321913 | OK | coleta manual; data_utc = mtime do arquivo (registro posterior) |
| F-0066 | 2026-12-02T20:19:18Z | curl | 8.14.1 | -sSL -A <Firefox 128 UA> -D | 01_brutos/imagens/J-05_img01.jpg | 100bac8fd6cb9dc4687d15d16847b0884f2c852ba5d013ed5ae3dac28d69bd32 | 14628 | OK | imagem do comunicado J-05 (alt: Dmitry Yuryevich Khoroshev (Khoroshev) a Russian national and a leader of LockBit); baixada do servidor; last-modified do servidor 2026-08-19T15:56:14Z (posterior a publicacao de 2024-05-07) |
| F-0067 | 2026-12-02T20:19:18Z | curl | 8.14.1 | -D | 01_brutos/imagens/J-05_img01_headers.txt | 1b34d8dd8c720c2eaf0d1c8a5132c2e0a854f01e90cfb67b083d6e0bb35b237a | 668 | OK | cabecalhos HTTP do download de J-05_img01.jpg |
| F-0068 | 2026-12-02T20:19:30Z | exiftool | 13.25 | -json | 02_derivados/metadados/J-05_img01_exif_v2.json | 05240c1269a7581f90076d40692c99e1400b309df490d720ef6e3d7246de7a4d | 739 | OK | substitui F-0045 (arquivo vazio: exiftool rodou sem a imagem) |

Responsável pela coleta: ____________________   Revisor: ____________________   Data: ____________
