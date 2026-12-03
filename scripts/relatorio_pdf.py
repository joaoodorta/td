#!/usr/bin/env python3
"""Gera o PDF do relatorio (Markdown -> HTML com estilo de impressao A4 -> Chromium headless).

Uso: python scripts/relatorio_pdf.py [07_produtos/relatorio_pericial_v1.md]
Saida: mesmo nome com .pdf (e o .html intermediario, removido ao final).
"""
import subprocess, sys
from pathlib import Path
import markdown

src = Path(sys.argv[1] if len(sys.argv) > 1 else "07_produtos/relatorio_pericial_v1.md")
html_p, pdf_p = src.with_suffix(".html"), src.with_suffix(".pdf")
corpo = markdown.markdown(src.read_text(encoding="utf-8"), extensions=["tables", "fenced_code", "sane_lists"])

CSS = """
@page { size: A4; margin: 16mm 16mm 16mm 16mm;
        @bottom-right { content: counter(page) " / " counter(pages); } }
body { font-family: "DejaVu Serif", Georgia, serif; font-size: 10.5pt; line-height: 1.45; color: #191919; }
h1 { font-size: 18pt; margin: 0 0 6pt; } h2 { font-size: 13.5pt; margin: 18pt 0 6pt; border-bottom: 1px solid #ccc; padding-bottom: 2pt; }
h3 { font-size: 11.5pt; margin: 12pt 0 4pt; } h2, h3 { page-break-after: avoid; }
p, li { text-align: justify; hyphens: auto; } blockquote { margin: 8pt 0; padding: 4pt 10pt; border-left: 3px solid #999; background: #f5f5f5; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-family: "DejaVu Sans", Arial, sans-serif; font-size: 8pt; page-break-inside: auto; }
th, td { border: 1px solid #ccc; padding: 3pt 4pt; vertical-align: top; text-align: left; word-break: break-word; }
th { background: #eee; } tr { page-break-inside: avoid; }
td:first-child, th:first-child { white-space: nowrap; word-break: normal; }
th { word-break: normal; hyphens: auto; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 8pt; background: #f2f2f2; padding: 0 2px; word-break: break-all; }
img { max-width: 100%; max-height: 92mm; display: block; margin: 8pt auto 2pt; page-break-inside: avoid; }
p:has(> img) { page-break-inside: avoid; page-break-after: avoid; }
em { color: #444; }
"""
html_p.write_text(f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<title>{src.stem}</title><style>{CSS}</style></head><body>{corpo}</body></html>""", encoding="utf-8")
subprocess.run(["chromium", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={pdf_p.resolve()}", html_p.resolve().as_uri()],
               check=True, capture_output=True)
html_p.unlink()
print(pdf_p, pdf_p.stat().st_size, "bytes")
