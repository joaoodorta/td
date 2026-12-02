# Ficha de aquisição e preservação: J-04

Gerada em 2026-12-02T02:43:41Z (UTC) a partir de `02_derivados/metadados/manifesto.csv`.

- Fonte(s): DOJ
- URL(s): https://www.justice.gov/archives/opa/pr/us-and-uk-disrupt-lockbit-ransomware-variant

| Ficha | Data/hora UTC | Ferramenta | Versão | Parâmetros | Arquivo | SHA-256 | Bytes | Hash hoje | Obs. |
|---|---|---|---|---|---|---|---|---|---|
| F-0007 | 2026-12-01T02:30:35Z | curl | 8.14.1 | -sSL -D | 01_brutos/paginas/J-04.html | 421db85d03f0fa26404f023282cf1a4dddab2de2b08c07028cf325f604101a03 | 2419 | OK |  |
| F-0008 | 2026-12-01T02:30:35Z | curl | 8.14.1 | -sSL -D (cabecalhos) | 01_brutos/paginas/J-04_headers.txt | 06d08f336bb63ca62a03fe39fda208c53b9f148afd2167daabb585cc3d65fad2 | 3234 | OK |  |
| F-0009 | 2026-12-01T02:30:35Z | chromium | Chromium 156.0.8078.114 built on Debian GNU/Linux 13 (trixie) | --headless --print-to-pdf --no-pdf-header-footer | 01_brutos/paginas/J-04.pdf | 520cc56e5f67cf629cf3d233d8e23c513e1a96ae328927f6f0147cc017be23df | 297186 | OK |  |
| F-0029 | 2026-12-01T03:06:13Z | pdftotext | 25.03.0 | -layout | 03_extracao/texto/J-04.txt | 005394db09f50446c92f63e0f002110ee916a99539fa191782aebad752f04cd6 | 13794 | OK | origem=01_brutos/paginas/J-04.pdf sha256=520cc56e5f67cf629cf3d233d8e23c513e1a96ae328927f6f0147cc017be23df |

Responsável pela coleta: ____________________   Revisor: ____________________   Data: ____________
