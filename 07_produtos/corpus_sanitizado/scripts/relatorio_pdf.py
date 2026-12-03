#!/usr/bin/env python3
"""Gera o PDF do relatorio (Markdown -> HTML com estilo de impressao A4 -> Chromium headless).

Formato: o do artigo (shortPaperPreliminar_v3, modelo SBC): A4, margens de 3,5 cm (superior),
2,5 cm (inferior) e 3 cm (laterais); Times 12 pt (Nimbus Roman) com espacamento simples e 6 pt
entre paragrafos; titulo 16 pt; secoes "1." em 13 pt e subsecoes "1.1." em 12 pt, negrito;
Abstract/Resumo recuados 0,8 cm; tabelas em Times 10 pt com legenda acima e "Fonte" abaixo, e
figuras com legenda e "Fonte" abaixo, ambas em Helvetica negrito 10 pt (Nimbus Sans).

Marcacao propria no Markdown (blocos HTML): <p class="leg"> legenda, <p class="fonte"> fonte,
<p class="autores">, <p class="afil">, <p class="email">, <p class="abs">. Tabelas ficam inteiras numa
pagina; uma tabela longa envolvida em <div class="longa" markdown="1"> pode continuar na seguinte.

Uso: python scripts/relatorio_pdf.py [07_produtos/relatorio_pericial_v1.md]
Saida: mesmo nome com .pdf (e o .html intermediario, removido ao final).
"""
import subprocess, sys
from pathlib import Path
import markdown

src = Path(sys.argv[1] if len(sys.argv) > 1 else "07_produtos/relatorio_pericial_v1.md")
html_p, pdf_p = src.with_suffix(".html"), src.with_suffix(".pdf")
corpo = markdown.markdown(src.read_text(encoding="utf-8"), extensions=["tables", "fenced_code", "sane_lists", "md_in_html"])

CSS = """
@page { size: A4; margin: 35mm 30mm 25mm 30mm; }
body { font-family: "Nimbus Roman", "Times New Roman", "Liberation Serif", serif; font-size: 12pt; line-height: 1.2; color: #000; margin: 0; }
p, li { text-align: justify; hyphens: auto; margin: 6pt 0 0; }
h1 { font-size: 16pt; text-align: center; margin: 0 0 12pt; line-height: 1.2; }
h2 { font-size: 13pt; margin: 18pt 0 0; } h3 { font-size: 12pt; margin: 12pt 0 0; }
h2, h3 { page-break-after: avoid; line-height: 1.2; }
.autores { text-align: center; font-weight: bold; margin: 0 0 12pt; }
.afil { text-align: center; margin: 0; } .email { text-align: center; font-family: "Liberation Mono", "Courier New", monospace; font-size: 10pt; margin: 6pt 0 0; }
.abs { font-style: italic; margin: 12pt 0.8cm 0; } .abs b { font-style: italic; }
sup { font-size: 7pt; line-height: 0; }
ul, ol { margin: 6pt 0 0; padding-left: 24pt; } li { margin: 3pt 0 0; }
code { font-family: "Liberation Mono", "Courier New", monospace; font-size: 10pt; word-break: break-all; }
.leg, .fonte { font-family: "Nimbus Sans", Helvetica, Arial, sans-serif; font-weight: bold; font-size: 10pt; text-align: center; line-height: 1.2; }
.leg { margin: 12pt 0 6pt; page-break-after: avoid; } .fonte { margin: 6pt 0 6pt; }
table { border-collapse: collapse; width: 100%; font-size: 10pt; line-height: 1.15; page-break-inside: avoid; }
th, td { border: 0.5pt solid #000; padding: 1pt 3pt; text-align: left; vertical-align: top; word-break: break-word; }
th { font-weight: bold; word-break: normal; } tr { page-break-inside: avoid; }
td:first-child { white-space: nowrap; word-break: normal; }
.longa table { page-break-inside: auto; }
img { max-width: 100%; max-height: 80mm; display: block; margin: 12pt auto 0; page-break-inside: avoid; }
p:has(> img) { margin: 0; page-break-after: avoid; }
p:has(> img) + .leg { margin-top: 6pt; }
"""
html_p.write_text(f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<title>{src.stem}</title><style>{CSS}</style></head><body>{corpo}</body></html>""", encoding="utf-8")
subprocess.run(["chromium", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={pdf_p.resolve()}", html_p.resolve().as_uri()],
               check=True, capture_output=True)
html_p.unlink()
print(pdf_p, pdf_p.stat().st_size, "bytes")
