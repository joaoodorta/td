# Ficha de aquisição e preservação: J-08

Gerada em 2026-12-02T20:07:28Z (UTC) a partir de `02_derivados/metadados/manifesto.csv`.

- Fonte(s): CISA, derivado do projeto
- URL(s): , https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-075a

| Ficha | Data/hora UTC | Ferramenta | Versão | Parâmetros | Arquivo | SHA-256 | Bytes | Hash hoje | Obs. |
|---|---|---|---|---|---|---|---|---|---|
| F-0033 | 2026-12-01T03:58:16Z | curl | 8.14.1 | -sSL -D | 01_brutos/paginas/J-08.html | 1004f9a76637fdd92da09ed163a719037b3b745acfd3e3e2c87bcec63b7c22ce | 139536 | OK |  |
| F-0034 | 2026-12-01T03:58:16Z | curl | 8.14.1 | -sSL -D (cabecalhos) | 01_brutos/paginas/J-08_headers.txt | 1384ba67f28dcf96da35c0bc45e0057fac70cb8d7b6b6f20a9d7404a83ac95e4 | 1425 | OK |  |
| F-0035 | 2026-12-01T03:58:17Z | chromium | Chromium 156.0.8078.114 built on Debian GNU/Linux 13 (trixie) | --headless --print-to-pdf --no-pdf-header-footer | 01_brutos/paginas/J-08.pdf | 06350170ddf37e86306c5c14ba4993b6b272e12898dd668a5d6d46e8a7e37347 | 725853 | OK |  |
| F-0036 | 2026-12-01T04:02:59Z | beautifulsoup4 | 4.15.0 | html.parser; get_text | 03_extracao/texto/J-08.txt | 7ec54dc965fb4035d41fb5d8801f431db15fae073bea9d40c256d9f5158534ba | 37200 | OK | origem=01_brutos/paginas/J-08.html sha256=1004f9a76637fdd92da09ed163a719037b3b745acfd3e3e2c87bcec63b7c22ce |
| F-0037 | 2026-12-01T04:22:54Z | montar_ioc_j08.py | python 3.13.5; pandas 3.1.2 | copia congelada v1 | 04_enriquecimento/ioc_j08_v1.csv | 09eccfd86e2df600971b1a86d0984e550d32be4e659e34edeff270a9dca38681 | 34423 | OK | origem=04_enriquecimento/ioc_j08.csv; gerado por montar_ioc_j08.py |
| F-0062 | 2026-12-02T11:25:45Z | firefox | Mozilla Firefox 153.8.0esr | captura integral manual | 01_brutos/paginas/J-08_captura.png | ade2d8deec305e566b3215e4562a2e07cef12cf59e85fc2b3f0a45c8f0019dec | 5056191 | OK | coleta manual; data_utc = mtime do arquivo (registro posterior) |

Responsável pela coleta: ____________________   Revisor: ____________________   Data: ____________
