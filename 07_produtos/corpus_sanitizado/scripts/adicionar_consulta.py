#!/usr/bin/env python3
"""Acrescenta uma consulta de busca reversa ao CSV, com as regras do validador."""
import argparse, csv, re, sys
from pathlib import Path

P = Path("02_derivados/metadados/busca_reversa.csv")
CAB = ["imagem", "servico", "data_utc", "resultados_relevantes", "primeira_data_indexada", "observacao"]
PROIBIDO = re.compile(r"parece (ser|corresponder)|semelhan|similar|looks like|resembles|mesma pessoa", re.I)
ap = argparse.ArgumentParser()
ap.add_argument("--imagem", required=True)
ap.add_argument("--servico", required=True, choices=["TinEye", "Google Lens"])
ap.add_argument("--data-utc", required=True)
ap.add_argument("--resultados", required=True)
ap.add_argument("--primeira", default="nao_informada")
ap.add_argument("--obs", default="")
ap.add_argument("--remover-linha-md", action="store_true", help="remove a linha antiga que aponta para o resumo de IA")
a = ap.parse_args()

erros = []
if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", a.data_utc):
    erros.append("data-utc deve ser AAAA-MM-DDTHH:MM:SSZ")
if re.search(r"\.(md|png|jpg|txt|csv)$", a.resultados.strip()):
    erros.append("resultados deve descrever o que foi observado, nao apontar para um arquivo")
for nome, v in (("resultados", a.resultados), ("obs", a.obs)):
    if PROIBIDO.search(v):
        erros.append(f"'{nome}' sugere identificacao por semelhanca; registre so o observado")
if erros:
    sys.exit("RECUSADO:\n - " + "\n - ".join(erros))

linhas = list(csv.reader(open(P, encoding="utf-8"))) if P.exists() else [CAB]
if linhas[0] != CAB:
    sys.exit(f"cabecalho inesperado (separador diferente?): {linhas[0]}")
if a.remover_linha_md:
    linhas = [linhas[0]] + [r for r in linhas[1:] if not r[3].strip().endswith(".md")]
if any(r[0] == a.imagem and r[1].lower() == a.servico.lower() for r in linhas[1:]):
    sys.exit("RECUSADO: ja existe consulta desta imagem neste servico")
linhas.append([a.imagem, a.servico, a.data_utc, a.resultados, a.primeira, a.obs])
csv.writer(open(P, "w", newline="", encoding="utf-8")).writerows(linhas)
print(f"registrada. {len(linhas) - 1} consulta(s) no CSV.")
