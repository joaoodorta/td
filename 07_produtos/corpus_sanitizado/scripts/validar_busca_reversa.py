#!/usr/bin/env python3
"""Valida busca_reversa.csv: so conta como registrada se houver consulta identificavel e completa."""
import re, sys
from pathlib import Path
import pandas as pd

P = Path("02_derivados/metadados/busca_reversa.csv")
if not P.exists():
    sys.exit("busca_reversa.csv nao existe")
df = pd.read_csv(P, dtype=str).fillna("")
need = ["imagem", "servico", "data_utc", "resultados_relevantes", "primeira_data_indexada", "observacao"]
if list(df.columns) != need:
    sys.exit(f"colunas inesperadas: {list(df.columns)}")
man = set(pd.read_csv("02_derivados/metadados/manifesto.csv", dtype=str).arquivo)
PROIBIDO = re.compile(r"parece (ser|corresponder)|semelhan|similar|looks like|resembles|mesma pessoa", re.I)
# texto de modelo nao preenchido: "(ou: ...)", <...>, [...], PREENCHER/TODO/XXX,
# ou 3+ palavras seguidas em MAIUSCULAS (como no modelo "DOMINIOS DAS CORRESPONDENCIAS VISUAIS")
MODELO = re.compile(r"\(ou:|<[^>]*>|\[[^\]]*\]|\b(preencher|todo|xxx+)\b", re.I)
CAIXA_ALTA = re.compile(r"\b[A-ZÀ-Ý]{3,}(\s+[A-ZÀ-Ý]{2,}){2,}\b")
def e_modelo(v):
    return bool(MODELO.search(v) or CAIXA_ALTA.search(v))
erros = []
for i, r in df.iterrows():
    n = f"linha {i + 2}"
    if r.servico.strip().lower() not in ("tineye", "google lens"):
        erros.append(f"{n}: servico deve ser TinEye ou Google Lens (veio '{r.servico}')")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", r.data_utc):
        erros.append(f"{n}: data_utc vazia ou fora do formato UTC")
    if not r.resultados_relevantes.strip() or re.search(r"\.(md|png|jpg|txt|csv)$", r.resultados_relevantes.strip()):
        erros.append(f"{n}: resultados_relevantes deve descrever o que foi observado, nao apontar para um arquivo")
    elif e_modelo(r.resultados_relevantes):
        erros.append(f"{n}: resultados_relevantes ainda tem texto de modelo; descreva o que foi observado")
    if not r.primeira_data_indexada.strip():
        erros.append(f"{n}: primeira_data_indexada vazia (use nao_informada)")
    if not any(c in man for c in (f"01_brutos/imagens/{r.imagem}", f"02_derivados/quadros/{r.imagem}")):
        erros.append(f"{n}: imagem '{r.imagem}' nao esta registrada no manifesto")
    for campo in ("resultados_relevantes", "observacao"):
        if PROIBIDO.search(r[campo]):
            erros.append(f"{n}: '{campo}' sugere identificacao por semelhanca; registre so o observado")
if not [a for a in man if a.startswith("02_derivados/metadados/busca_reversa_") and a.endswith(".png")]:
    erros.append("nenhuma captura de tela do resultado registrada (busca_reversa_*.png)")
if len(df) == 0:
    erros.append("nenhuma linha de dados")
print(f"{len(df)} consulta(s); {len(erros)} problema(s)")
for e in erros:
    print("PROBLEMA", e)
sys.exit(1 if erros else 0)
