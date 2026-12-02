#!/usr/bin/env python3
"""Converte fontes validadas em texto puro e registra no manifesto."""
import csv, subprocess, sys
from pathlib import Path
import bs4
from bs4 import BeautifulSoup

FONTES = {  # AJUSTE conforme a validação do Passo 2
    "J-02": "01_brutos/paginas/J-02.pdf",
    "J-03": "01_brutos/paginas/J-03.pdf",
    "J-04": "01_brutos/paginas/J-04.pdf",
    "J-05": "01_brutos/paginas/J-05.html",
    "J-06": "01_brutos/paginas/J-06.html",
    "J-07": "01_brutos/paginas/J-07.html",
    "J-08": "01_brutos/paginas/J-08.html",
}
MAN = Path("02_derivados/metadados/manifesto.csv")
OUT = Path("03_extracao/texto"); OUT.mkdir(parents=True, exist_ok=True)

with open(MAN, newline="", encoding="utf-8") as f:
    man = {r["arquivo"]: r for r in csv.DictReader(f)}

def html_txt(p):
    soup = BeautifulSoup(Path(p).read_text(encoding="utf-8", errors="replace"), "html.parser")
    for t in soup(["script", "style", "noscript"]):
        t.decompose()
    return "\n".join(l.strip() for l in soup.get_text("\n").splitlines() if l.strip())

def pdf_txt(p):
    return subprocess.run(["pdftotext", "-layout", p, "-"],
                          capture_output=True, text=True, check=True).stdout

mapa = []
for obj, arq in FONTES.items():
    if arq not in man:
        print(f"{obj}: {arq} NÃO está no manifesto. Registre antes."); continue
    o = man[arq]
    if arq.endswith(".pdf"):
        txt = pdf_txt(arq); ferr = "pdftotext"; par = "-layout"
        ver = subprocess.run(["pdftotext", "-v"], capture_output=True, text=True
                             ).stderr.splitlines()[0].split()[-1]
    else:
        txt = html_txt(arq); ferr = "beautifulsoup4"; par = "html.parser; get_text"
        ver = bs4.__version__
    dest = OUT / f"{obj}.txt"
    if not dest.exists():
        dest.write_text(txt, encoding="utf-8")
        subprocess.run([sys.executable, "scripts/registrar.py", "registrar",
            "--objeto", obj, "--fonte", o["fonte"], "--url", o["url"],
            "--ferramenta", ferr, "--versao", ver, f"--parametros={par}",
            "--arquivo", str(dest), "--obs", f"origem={arq} sha256={o['sha256']}"], check=True)
    txt = dest.read_text(encoding="utf-8")
    print(f"{obj}: {len(txt)} caracteres | {txt[:80]!r}")
    mapa.append({"objeto": obj, "txt": str(dest), "origem": arq,
                 "sha256_origem": o["sha256"], "url_origem": o["url"]})

with open("03_extracao/mapa_texto.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(mapa[0])); w.writeheader(); w.writerows(mapa)
