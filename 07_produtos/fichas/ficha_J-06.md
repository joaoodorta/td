# Ficha de aquisição e preservação: J-06

Gerada em 2026-12-02T17:50:21Z (UTC) a partir de `02_derivados/metadados/manifesto.csv`.

- Fonte(s): CISA
- URL(s): https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-165a

| Ficha | Data/hora UTC | Ferramenta | Versão | Parâmetros | Arquivo | SHA-256 | Bytes | Hash hoje | Obs. |
|---|---|---|---|---|---|---|---|---|---|
| F-0013 | 2026-12-01T02:30:59Z | curl | 8.14.1 | -sSL -D | 01_brutos/paginas/J-06.html | 1dcd72349bb26e0a5595a160237558d70228c631751423438faf9e62494ae505 | 137602 | OK |  |
| F-0014 | 2026-12-01T02:30:59Z | curl | 8.14.1 | -sSL -D (cabecalhos) | 01_brutos/paginas/J-06_headers.txt | 675bc6192f853a17fa673b6320256adca8f63d34b2d43bb4d6073e9bd7774e62 | 1426 | OK |  |
| F-0015 | 2026-12-01T02:30:59Z | chromium | Chromium 156.0.8078.114 built on Debian GNU/Linux 13 (trixie) | --headless --print-to-pdf --no-pdf-header-footer | 01_brutos/paginas/J-06.pdf | dfa6a255c8fe05c936b4e0d5ee9e3ae8abc5a94a52802ec5a580d94839a70149 | 1070268 | OK |  |
| F-0031 | 2026-12-01T03:06:13Z | beautifulsoup4 | 4.15.0 | html.parser; get_text | 03_extracao/texto/J-06.txt | 4ce9a5b6fa07ac2b525a56978d76dcdaf747d7f9ab296448472a023f0209bd3d | 54593 | OK | origem=01_brutos/paginas/J-06.html sha256=1dcd72349bb26e0a5595a160237558d70228c631751423438faf9e62494ae505 |
| F-0060 | 2026-12-02T11:24:56Z | firefox | Mozilla Firefox 153.8.0esr | captura integral manual | 01_brutos/paginas/J-06_captura.png | f67bb825da22692f7e434fefa118837fc72beda0be1d953dbf068efee586df29 | 5948024 | OK | coleta manual; data_utc = mtime do arquivo (registro posterior) |

Responsável pela coleta: ____________________   Revisor: ____________________   Data: ____________
