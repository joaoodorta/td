# Ficha de aquisição e preservação: J-07

Gerada em 2026-12-02T19:20:13Z (UTC) a partir de `02_derivados/metadados/manifesto.csv`.

- Fonte(s): MITRE ATT&CK
- URL(s): https://attack.mitre.org/software/S1202/

| Ficha | Data/hora UTC | Ferramenta | Versão | Parâmetros | Arquivo | SHA-256 | Bytes | Hash hoje | Obs. |
|---|---|---|---|---|---|---|---|---|---|
| F-0016 | 2026-12-01T02:31:03Z | curl | 8.14.1 | -sSL -D | 01_brutos/paginas/J-07.html | 0f01429f4118a566a6654dac76c88eb9db00c23cf172f361b0ac958d3f0173d0 | 93658 | OK |  |
| F-0017 | 2026-12-01T02:31:03Z | curl | 8.14.1 | -sSL -D (cabecalhos) | 01_brutos/paginas/J-07_headers.txt | 7644096e1bbe3cbcb605985713f43d53060ba4d09a6ceb667fcc800900823770 | 660 | OK |  |
| F-0018 | 2026-12-01T02:31:03Z | chromium | Chromium 156.0.8078.114 built on Debian GNU/Linux 13 (trixie) | --headless --print-to-pdf --no-pdf-header-footer | 01_brutos/paginas/J-07.pdf | d0256eb216b4126c272f53478b7aa10683c1c3b2e4cfaba2838fde2c2aabe304 | 300569 | OK |  |
| F-0032 | 2026-12-01T03:06:13Z | beautifulsoup4 | 4.15.0 | html.parser; get_text | 03_extracao/texto/J-07.txt | 6a9f5b0d4ed4acefa269a54473c51bcf049b502f11e88f65672c27fd9bf56d08 | 7153 | OK | origem=01_brutos/paginas/J-07.html sha256=0f01429f4118a566a6654dac76c88eb9db00c23cf172f361b0ac958d3f0173d0 |
| F-0061 | 2026-12-02T11:25:22Z | firefox | Mozilla Firefox 153.8.0esr | captura integral manual | 01_brutos/paginas/J-07_captura.png | bdaf6cce35bef44f0fd3e6c807c121566ab2af69b813e7fe0a28a96cc096496d | 165339 | OK | coleta manual; data_utc = mtime do arquivo (registro posterior) |

Responsável pela coleta: ____________________   Revisor: ____________________   Data: ____________
