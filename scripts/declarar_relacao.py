#!/usr/bin/env python3
"""Acrescenta relacao declarada (classe fonte_primaria), verificando o trecho no texto preservado."""
import argparse, re, sys, unicodedata
import pandas as pd

MODAL = {"afirmacao", "alegacao", "acusacao", "sancao", "designacao"}
NIV = {"Confirmado", "Provavel", "Possivel", "Inconclusivo", "Refutado"}
REL = "05_grafo/relacoes_declaradas.csv"

def norm(s):
    s = unicodedata.normalize("NFKC", s)
    for a, b in {"\u2019": "'", "\u2018": "'", "\u201c": '"', "\u201d": '"'}.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip().casefold()

ap = argparse.ArgumentParser()
for c in ["origem", "destino", "relacao", "objeto", "modalidade", "trecho", "atribuicao", "nivel", "just"]:
    ap.add_argument(f"--{c}", required=True)
a = ap.parse_args()

nos = set(pd.read_csv("05_grafo/nos.csv", dtype=str).id_no)
mapa = pd.read_csv("03_extracao/mapa_texto.csv", dtype=str).set_index("objeto")
erros = []
if a.origem not in nos or a.destino not in nos: erros.append("origem/destino nao existem em nos.csv")
if a.objeto not in mapa.index: erros.append("objeto sem texto em mapa_texto.csv")
if a.modalidade not in MODAL: erros.append(f"modalidade deve ser uma de {sorted(MODAL)}")
if a.nivel not in NIV: erros.append(f"nivel deve ser um de {sorted(NIV)}")
if not erros and norm(a.trecho) not in norm(open(mapa.loc[a.objeto, "txt"], encoding="utf-8").read()):
    erros.append("trecho NAO encontrado literalmente no texto preservado (copie um trecho continuo e curto)")
if len(a.trecho.split()) > 30: erros.append("trecho longo demais (use ate ~30 palavras)")
if erros:
    sys.exit("RECUSADO:\n - " + "\n - ".join(erros))

df = pd.read_csv(REL, dtype=str).fillna("")
df = df[df.origem != "EXEMPLO-APAGAR"]
nova = dict(origem=a.origem, destino=a.destino, relacao=a.relacao, classe="fonte_primaria", objeto=a.objeto,
            modalidade=a.modalidade, trecho_fonte=a.trecho, atribuicao=a.atribuicao,
            nivel_confianca=a.nivel, justificativa=a.just)
if ((df.origem == a.origem) & (df.destino == a.destino) & (df.objeto == a.objeto) & (df.relacao == a.relacao)).any():
    sys.exit("RECUSADO: relacao ja registrada")
pd.concat([df, pd.DataFrame([nova])], ignore_index=True).to_csv(REL, index=False)
print("registrada.")
