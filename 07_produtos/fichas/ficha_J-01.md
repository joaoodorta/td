# Ficha de aquisição e preservação: J-01

Gerada em 2026-12-02T20:07:28Z (UTC) a partir de `02_derivados/metadados/manifesto.csv`.

- Fonte(s): NCA (YouTube), derivado do projeto
- URL(s): , https://www.youtube.com/watch?v=qxsQ73uFFZc

| Ficha | Data/hora UTC | Ferramenta | Versão | Parâmetros | Arquivo | SHA-256 | Bytes | Hash hoje | Obs. |
|---|---|---|---|---|---|---|---|---|---|
| F-0019 | 2026-12-01T02:45:49Z | ffprobe | 7.1.5-0+deb13u1 | -show_format -show_streams -print_format json | 02_derivados/metadados/J-01_ffprobe.json | 767c6b1381d5b02efe262e42fd82424c82e3cea7243c2ce4d65383375c98c932 | 4537 | OK | origem=J-01.mp4 sha256=dd26d13c4b9a554974bd82295a83cdf793544af5ee158fa8a208191317fb6cb2 |
| F-0020 | 2026-12-01T02:45:50Z | ffmpeg | 7.1.5-0+deb13u1 | -ss 0 -frames:v 1 | 02_derivados/quadros/J-01_t00000s.png | 870b8d58018f2bd89c6a2d13b4dab672b0d2b350cd8d1be2c7a43524009d9344 | 12821 | OK | timestamp do video=0s; origem=J-01.mp4 sha256=dd26d13c4b9a554974bd82295a83cdf793544af5ee158fa8a208191317fb6cb2 |
| F-0021 | 2026-12-01T02:45:50Z | ffmpeg | 7.1.5-0+deb13u1 | -ss 15 -frames:v 1 | 02_derivados/quadros/J-01_t00015s.png | 7fa229b3c9516a6f8857a2079b03de65377463443d1dfe38cb9b9aeda5028d1a | 299083 | OK | timestamp do video=15s; origem=J-01.mp4 sha256=dd26d13c4b9a554974bd82295a83cdf793544af5ee158fa8a208191317fb6cb2 |
| F-0022 | 2026-12-01T02:45:50Z | ffmpeg | 7.1.5-0+deb13u1 | -ss 30 -frames:v 1 | 02_derivados/quadros/J-01_t00030s.png | d6727d4bfd5fe396884f3fc77079b1eb205e234138982d8ac2dc0500e7446fc9 | 698172 | OK | timestamp do video=30s; origem=J-01.mp4 sha256=dd26d13c4b9a554974bd82295a83cdf793544af5ee158fa8a208191317fb6cb2 |
| F-0023 | 2026-12-01T02:45:50Z | ffmpeg | 7.1.5-0+deb13u1 | -ss 45 -frames:v 1 | 02_derivados/quadros/J-01_t00045s.png | 2fe163b444aabf2fd07432c7bf7a8b80b246caa8c2129387b1843d5f249c4640 | 284608 | OK | timestamp do video=45s; origem=J-01.mp4 sha256=dd26d13c4b9a554974bd82295a83cdf793544af5ee158fa8a208191317fb6cb2 |
| F-0024 | 2026-12-01T02:45:50Z | ffmpeg | 7.1.5-0+deb13u1 | -ss 60 -frames:v 1 | 02_derivados/quadros/J-01_t00060s.png | 7830a84c66e81294ab0dd3451a65d7480e416915b52d4521f9e09eca0b8f3d9d | 190243 | OK | timestamp do video=60s; origem=J-01.mp4 sha256=dd26d13c4b9a554974bd82295a83cdf793544af5ee158fa8a208191317fb6cb2 |
| F-0025 | 2026-12-01T02:45:51Z | ffmpeg | 7.1.5-0+deb13u1 | -ss 75 -frames:v 1 | 02_derivados/quadros/J-01_t00075s.png | 5a7e31def31b7fc3dc57ba8deb305376c792d3c0e11814e6de98adbed9206ff2 | 592581 | OK | timestamp do video=75s; origem=J-01.mp4 sha256=dd26d13c4b9a554974bd82295a83cdf793544af5ee158fa8a208191317fb6cb2 |
| F-0026 | 2026-12-01T02:45:51Z | ffmpeg | 7.1.5-0+deb13u1 | -ss 90 -frames:v 1 | 02_derivados/quadros/J-01_t00090s.png | 42c2bbeee8847c21147e5c44611e6afa95bacbfe43f85b175240b869bdb1f684 | 49426 | OK | timestamp do video=90s; origem=J-01.mp4 sha256=dd26d13c4b9a554974bd82295a83cdf793544af5ee158fa8a208191317fb6cb2 |
| F-0042 | 2026-12-01T02:42:31Z | yt-dlp | 2026.11.23 | --skip-download --write-info-json | 01_brutos/video/J-01.info.json | a11bdd120c9dbf32fb945c4e79f49871f2d716ba8807aade936577b7f1c5dfee | 514336 | OK | registro posterior a coleta; data_utc = mtime do arquivo; metricas volateis nesta data; IP do coletor (22 ocorrencias nas URLs de formatos) substituido por IP-REMOVIDO antes da publicacao por ser dado pessoal; hash e tamanho sao do arquivo editado |
| F-0043 | 2026-12-01T02:42:31Z | yt-dlp | 2026.11.23 | -f bv*[height<=720]+ba/b[height<=720] --merge-output-format mp4 | 01_brutos/video/J-01.mp4 | dd26d13c4b9a554974bd82295a83cdf793544af5ee158fa8a208191317fb6cb2 | 8871552 | OK | registro posterior a coleta; data_utc = mtime do .info.json |
| F-0044 | 2026-12-01T11:57:58Z | exiftool | 13.25 | -json | 02_derivados/metadados/J-01_exif.json | 39081172b128ee670f6f8d19184957c58140974d8fa38c87b243d3758a822e08 | 2317 | OK | metadados do arquivo baixado |
| F-0063 | 2026-12-02T11:33:26Z | tesseract | 5.5.0 | padrao (sem opcoes) | 02_derivados/metadados/ocr_J-01.txt | f333b5dbb71e91db105bfd2b74373121c5bd136dd7d263a83cacd0ed97408e98 | 973 | OK | OCR dos 7 quadros; verificacao cruzada da transcricao manual; erros de OCR esperados; a leitura humana prevalece |

Responsável pela coleta: ____________________   Revisor: ____________________   Data: ____________
