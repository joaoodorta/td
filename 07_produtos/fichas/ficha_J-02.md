# Ficha de aquisição e preservação: J-02

Gerada em 2026-12-02T19:20:13Z (UTC) a partir de `02_derivados/metadados/manifesto.csv`.

- Fonte(s): NCA
- URL(s): https://www.nationalcrimeagency.gov.uk/news/nca-leads-international-investigation-targeting-worlds-most-harmful-ransomware-group

| Ficha | Data/hora UTC | Ferramenta | Versão | Parâmetros | Arquivo | SHA-256 | Bytes | Hash hoje | Obs. |
|---|---|---|---|---|---|---|---|---|---|
| F-0001 | 2026-12-01T02:30:26Z | curl | 8.14.1 | -sSL -D | 01_brutos/paginas/J-02.html | 3c2a2b3d779e25c77b2b62a6f0b2e2436e017d5ab6ac8f1ba0cce55761eb03d3 | 195 | OK |  |
| F-0002 | 2026-12-01T02:30:26Z | curl | 8.14.1 | -sSL -D (cabecalhos) | 01_brutos/paginas/J-02_headers.txt | 1a1cb391d8266ec79539e3d3981b77dda26f44aa1775ba3ffe46d12c22e0b255 | 203 | OK |  |
| F-0003 | 2026-12-01T02:30:26Z | chromium | Chromium 156.0.8078.114 built on Debian GNU/Linux 13 (trixie) | --headless --print-to-pdf --no-pdf-header-footer | 01_brutos/paginas/J-02.pdf | 41074b6d92503bf4640f1d60ad47feec23f1b287845d7652a964807a8ab700c3 | 2456935 | OK |  |
| F-0027 | 2026-12-01T03:06:12Z | pdftotext | 25.03.0 | -layout | 03_extracao/texto/J-02.txt | 5c022600f397dbe06f13cf0682b23277595e436cf31b145dbb13bce9b130f863 | 10469 | OK | origem=01_brutos/paginas/J-02.pdf sha256=41074b6d92503bf4640f1d60ad47feec23f1b287845d7652a964807a8ab700c3 |
| F-0050 | 2026-12-02T03:49:50Z | firefox | Mozilla Firefox 153.8.0esr | captura integral manual | 01_brutos/paginas/J-02_captura.png | 7ef26c2ed32295ecd772b4bc0c3e94ca77b06c13549abe0d309317519916d454 | 1458610 | OK | coleta manual; data_utc = mtime do arquivo (registro posterior) |
| F-0051 | 2026-12-02T11:18:46Z | firefox | Mozilla Firefox 153.8.0esr | salvamento manual, pagina completa | 01_brutos/paginas/J-02_firefox.html | 22909c594b661874e8140afab9c92fb827931c6649dbbb41d2ec6f25995c9fa6 | 63391 | OK | coleta manual; data_utc = mtime do arquivo (registro posterior) |
| F-0052 | 2026-12-02T11:20:00Z | firefox | Mozilla Firefox 153.8.0esr | recursos da pagina salva (pasta compactada) | 01_brutos/paginas/J-02_firefox_files.tar.gz | 5f1ad97f772b2b6daab25fc5c73dc57f78107ba420da64bd4e5aedd376b61855 | 3127277 | OK | recursos da copia Firefox; hash do tar.gz |

Responsável pela coleta: ____________________   Revisor: ____________________   Data: ____________
