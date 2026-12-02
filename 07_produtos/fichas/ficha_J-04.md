# Ficha de aquisição e preservação: J-04

Gerada em 2026-12-02T17:44:49Z (UTC) a partir de `02_derivados/metadados/manifesto.csv`.

- Fonte(s): DOJ
- URL(s): https://www.justice.gov/archives/opa/pr/us-and-uk-disrupt-lockbit-ransomware-variant

| Ficha | Data/hora UTC | Ferramenta | Versão | Parâmetros | Arquivo | SHA-256 | Bytes | Hash hoje | Obs. |
|---|---|---|---|---|---|---|---|---|---|
| F-0007 | 2026-12-01T02:30:35Z | curl | 8.14.1 | -sSL -D | 01_brutos/paginas/J-04.html | 421db85d03f0fa26404f023282cf1a4dddab2de2b08c07028cf325f604101a03 | 2419 | OK |  |
| F-0008 | 2026-12-01T02:30:35Z | curl | 8.14.1 | -sSL -D (cabecalhos) | 01_brutos/paginas/J-04_headers.txt | 06d08f336bb63ca62a03fe39fda208c53b9f148afd2167daabb585cc3d65fad2 | 3234 | OK |  |
| F-0009 | 2026-12-01T02:30:35Z | chromium | Chromium 156.0.8078.114 built on Debian GNU/Linux 13 (trixie) | --headless --print-to-pdf --no-pdf-header-footer | 01_brutos/paginas/J-04.pdf | 520cc56e5f67cf629cf3d233d8e23c513e1a96ae328927f6f0147cc017be23df | 297186 | OK |  |
| F-0029 | 2026-12-01T03:06:13Z | pdftotext | 25.03.0 | -layout | 03_extracao/texto/J-04.txt | 005394db09f50446c92f63e0f002110ee916a99539fa191782aebad752f04cd6 | 13794 | OK | origem=01_brutos/paginas/J-04.pdf sha256=520cc56e5f67cf629cf3d233d8e23c513e1a96ae328927f6f0147cc017be23df |
| F-0056 | 2026-12-02T03:51:24Z | firefox | Mozilla Firefox 153.8.0esr | captura integral manual | 01_brutos/paginas/J-04_captura.png | 0ce84f570ac508869642e5e7a54c7e4084cdf2a70d41d0fefb9e22eb1b1cd04b | 2307160 | OK | coleta manual; data_utc = mtime do arquivo (registro posterior) |
| F-0057 | 2026-12-02T11:19:13Z | firefox | Mozilla Firefox 153.8.0esr | salvamento manual, pagina completa | 01_brutos/paginas/J-04_firefox.html | c3ee2287fbd3b8a92f148555beff1d161b3d706dd3c819d4dbe11804cd4b6968 | 100127 | OK | coleta manual; data_utc = mtime do arquivo (registro posterior) |
| F-0058 | 2026-12-02T11:20:01Z | firefox | Mozilla Firefox 153.8.0esr | recursos da pagina salva (pasta compactada) | 01_brutos/paginas/J-04_firefox_files.tar.gz | a0e8f221cfd6c8d79d2ac04fbd3ed5db7d779dd09103ab61edba7c7104290f27 | 1202561 | OK | recursos da copia Firefox; hash do tar.gz |

Responsável pela coleta: ____________________   Revisor: ____________________   Data: ____________
