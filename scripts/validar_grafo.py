#!/usr/bin/env python3
import re, sys
import pandas as pd

nos = pd.read_csv("05_grafo/nos.csv", dtype=str).fillna("")
ar = pd.read_csv("05_grafo/arestas.csv", dtype=str).fillna("")
NIV = {"Confirmado", "Provavel", "Possivel", "Inconclusivo", "Refutado"}
TINFO = {"fato_observado", "informacao_externa", "correlacao", "inferencia", "hipotese"}
CLASSES = {"mencao", "fonte_primaria", "correlacao_tecnica", "hipotese"}
OBR_A = ["origem", "destino", "relacao", "classe", "fonte", "data_utc", "ferramenta", "versao",
         "objeto_origem", "hash", "nivel_confianca", "tipo_informacao", "justificativa"]
OBR_N = ["id_no", "tipo", "valor", "fonte", "data_utc", "ferramenta", "versao", "objeto_origem",
         "hash", "nivel_confianca", "tipo_informacao", "justificativa"]
erros, avisos = [], []
hash_ok = lambda h: all(re.fullmatch(r"[0-9a-f]{64}", x) for x in h.split(";"))

if nos.id_no.duplicated().any(): erros.append("ids de no duplicados")
if ar.id_aresta.duplicated().any(): erros.append("ids de aresta duplicados")
for _, n in nos.iterrows():
    for c in OBR_N:
        if not n[c]: erros.append(f"no {n.id_no}: campo vazio '{c}'")
    if n.nivel_confianca not in NIV: erros.append(f"no {n.id_no}: nivel invalido")
    if n.hash and not hash_ok(n.hash): erros.append(f"no {n.id_no}: hash invalido")

ids = set(nos.id_no); tipo = dict(zip(nos.id_no, nos.tipo)); niv = dict(zip(nos.id_no, nos.nivel_confianca))
IDENT = {"PESSOA", "PERSONA_ONLINE", "GRUPO_MALWARE", "VARIANTE_MALWARE"}
for _, r in ar.iterrows():
    for c in OBR_A:
        if not r[c]: erros.append(f"{r.id_aresta}: campo vazio '{c}'")
    if r.origem not in ids or r.destino not in ids: erros.append(f"{r.id_aresta}: no inexistente")
    if r.nivel_confianca not in NIV: erros.append(f"{r.id_aresta}: nivel invalido")
    if r.tipo_informacao not in TINFO: erros.append(f"{r.id_aresta}: tipo_informacao invalido")
    if r.classe not in CLASSES: erros.append(f"{r.id_aresta}: classe invalida")
    if r.hash and not hash_ok(r.hash): erros.append(f"{r.id_aresta}: hash invalido")
    if r.classe in ("correlacao_tecnica", "hipotese") and r.nivel_confianca == "Confirmado":
        erros.append(f"{r.id_aresta}: correlacao/hipotese nao pode ser Confirmado")
    if r.classe == "fonte_primaria" and not (r.trecho_fonte and r.atribuicao):
        erros.append(f"{r.id_aresta}: relacao declarada exige trecho_fonte e atribuicao")
    par = {tipo.get(r.origem), tipo.get(r.destino)}
    if "CASO_INDICADOR" in par and par & IDENT and r.nivel_confianca in ("Confirmado", "Provavel"):
        erros.append(f"{r.id_aresta}: caso ligado a grupo/identidade acima de Possivel exige evidencia independente documentada")
    if r.nivel_confianca == "Confirmado" and "Inconclusivo" in (niv.get(r.origem), niv.get(r.destino)):
        avisos.append(f"{r.id_aresta}: aresta Confirmado com no extremo ainda Inconclusivo (revisar a entidade)")

# trecho_fonte deve existir literalmente no texto preservado do objeto
import unicodedata
def _norm(t):
    t = unicodedata.normalize("NFKC", t)
    for x, y in {"\u2019": "'", "\u2018": "'", "\u201c": '"', "\u201d": '"'}.items():
        t = t.replace(x, y)
    return re.sub(r"\s+", " ", t).strip().casefold()
_mapa = pd.read_csv("03_extracao/mapa_texto.csv", dtype=str)
_TXT = {r.objeto: _norm(open(r.txt, encoding="utf-8").read()) for _, r in _mapa.iterrows()}
for _, r in ar[ar.classe == "fonte_primaria"].iterrows():
    if r.trecho_fonte and _norm(r.trecho_fonte) not in _TXT.get(r.objeto_origem, ""):
        erros.append(f"{r.id_aresta}: trecho_fonte nao encontrado no texto preservado de {r.objeto_origem}")

print(ar.groupby(["classe", "nivel_confianca"]).size().to_string())
print(f"\n{len(erros)} erro(s), {len(avisos)} aviso(s)")
for m in erros: print("ERRO ", m)
for m in avisos[:30]: print("AVISO", m)
sys.exit(1 if erros else 0)
