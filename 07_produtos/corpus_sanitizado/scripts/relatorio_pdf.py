#!/usr/bin/env python3
"""Gera o PDF do relatorio (Markdown -> HTML com estilo de impressao A4 -> Chromium headless).

Formato: o dos documentos institucionais do TD (PUC Minas / CyberOne), como
casoHipoteticoEstrategiasInvestigacaoJoaoVictor.pdf: capa, Arial Narrow 12 pt
(Liberation Sans Narrow, metricamente igual), espacamento 1,5, margens laterais de 25 mm,
titulos numerados em negrito, tabelas com cabecalho cinza e celulas centralizadas.

Uso: python scripts/relatorio_pdf.py [07_produtos/relatorio_pericial_v1.md]
Saida: mesmo nome com .pdf (e o .html intermediario, removido ao final).
"""
import subprocess, sys
from pathlib import Path
import markdown

src = Path(sys.argv[1] if len(sys.argv) > 1 else "07_produtos/relatorio_pericial_v1.md")
html_p, pdf_p = src.with_suffix(".html"), src.with_suffix(".pdf")
corpo = markdown.markdown(src.read_text(encoding="utf-8"), extensions=["tables", "fenced_code", "sane_lists"])
logo = (src.parent / "figuras" / "logo_pucminas.png").resolve().as_uri()

CAPA = f"""
<section class="capa">
  <img class="logo" src="{logo}" alt="PUC Minas">
  <p class="inst">Pontifícia Universidade Católica de Minas Gerais<br><i>Campus</i> Poços de Caldas<br>Curso de Ciência da Computação</p>
  <p class="lab"><b>CyberOne | cyberonelab.org</b><br>Laboratório de Computação Forense, Perícia Computacional e Inteligência Cibernética</p>
  <p class="titulo">RELATÓRIO TÉCNICO-PERICIAL</p>
  <p class="sub">OPERAÇÃO “<i>CRONOS BRASIL</i>”</p>
  <p class="pessoa"><b>Aluno</b><br>João Victor Machado Dorta Silva</p>
  <p class="pessoa"><b>Orientador</b><br>Prof. Dr. João Benedito dos Santos Junior<br>Professor Adjunto IV | Perito Forense Computacional</p>
  <p class="data">Dezembro de 2026</p>
</section>
"""

CSS = """
@page { size: A4; margin: 20mm 25mm 22mm 25mm; }
body { font-family: "Liberation Sans Narrow", "Arial Narrow", sans-serif; font-size: 12pt; line-height: 1.5; color: #000; margin: 0; }
p, li { text-align: justify; hyphens: auto; margin: 0 0 10pt; }
h1 { font-size: 18pt; text-align: center; margin: 0 0 18pt; }
h2 { font-size: 14pt; margin: 16pt 0 6pt; line-height: 1.2; }
h3 { font-size: 12pt; margin: 12pt 0 4pt; line-height: 1.2; }
h2, h3 { page-break-after: avoid; }
ul, ol { margin: 0 0 10pt; padding-left: 18pt; } li { margin: 0 0 2pt; }
blockquote { margin: 0 0 10pt; padding: 0; } blockquote p { font-style: italic; }
table { border-collapse: collapse; width: 100%; margin: 4pt 0 12pt; line-height: 1.15; page-break-inside: auto; }
th, td { border: 1px solid #7f7f7f; padding: 2pt 4pt; text-align: center; vertical-align: middle; word-break: break-word; }
th { background: #bfbfbf; font-weight: bold; word-break: normal; } tr { page-break-inside: avoid; }
td:first-child { font-weight: bold; white-space: nowrap; word-break: normal; }
code { font-family: inherit; font-size: inherit; word-break: break-all; }
img { max-width: 100%; max-height: 72mm; display: block; margin: 6pt auto 2pt; page-break-inside: avoid; }
p:has(> img) { page-break-inside: avoid; page-break-after: avoid; margin: 0; }
p:has(> img) + p > em:only-child { font-size: 10pt; }
p:has(> img) + p { text-align: center; line-height: 1.2; }
.capa { height: 240mm; position: relative; text-align: center; page-break-after: always; line-height: 1.5; }
.capa p { text-align: center; margin: 0; }
.capa .logo { width: 33mm; max-height: none; margin: 8mm auto 4mm; }
.capa .inst { font-size: 16pt; font-weight: bold; line-height: 1.7; }
.capa .lab { font-size: 11pt; margin-top: 14pt; } .capa .lab b { font-size: 13pt; }
.capa .titulo { font-size: 21pt; font-weight: bold; margin-top: 70pt; }
.capa .sub { font-size: 16pt; font-weight: bold; margin: 50pt 0 40pt; }
.capa .pessoa { margin-bottom: 16pt; }
.capa .data { position: absolute; bottom: 0; width: 100%; }
"""
html_p.write_text(f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<title>{src.stem}</title><style>{CSS}</style></head><body>{CAPA}{corpo}</body></html>""", encoding="utf-8")
subprocess.run(["chromium", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                "--allow-file-access-from-files",
                f"--print-to-pdf={pdf_p.resolve()}", html_p.resolve().as_uri()],
               check=True, capture_output=True)
html_p.unlink()
print(pdf_p, pdf_p.stat().st_size, "bytes")
