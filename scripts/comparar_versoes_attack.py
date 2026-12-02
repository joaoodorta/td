#!/usr/bin/env python3
"""L-07: confere os IDs de tecnica citados pelas fontes contra os dados oficiais do ATT&CK (v12.1, v13.1, v20.1).

Entrada: 01_brutos/attack/enterprise-attack-<v>.json (registrados no manifesto; fora do git pelo tamanho),
textos de J-06, J-07 e J-08, tecnicas_j06_j07.csv e caso_indicadores.csv.
Saida: 04_enriquecimento/tecnicas_versoes_attack.csv.
"""
import json, re
from pathlib import Path
import pandas as pd

VERS = ["12.1", "13.1", "20.1"]
FONTE_VERSAO = {"J-08": "12.1", "J-06": "13.1", "J-07": "20.1"}   # versao declarada por cada fonte
ID = re.compile(r"\bT1\d{3}(?:\.\d{3})?\b")

def carregar(v):
    objs = json.load(open(f"01_brutos/attack/enterprise-attack-{v}.json", encoding="utf-8"))["objects"]
    ext = lambda o: next((r["external_id"] for r in o.get("external_references", [])
                          if r.get("source_name") == "mitre-attack"), None)
    ap = {o["id"]: o for o in objs if o["type"] == "attack-pattern"}
    revog = {r["source_ref"]: r["target_ref"] for r in objs
             if r["type"] == "relationship" and r.get("relationship_type") == "revoked-by"}
    tab = {}
    for sid, o in ap.items():
        tid = ext(o)
        if not tid:
            continue
        if o.get("revoked"):
            alvo = ap.get(revog.get(sid, ""))
            st = "revogada" + (f" -> {ext(alvo)}" if alvo else "")
        elif o.get("x_mitre_deprecated"):
            st = "descontinuada"
        else:
            st = "ativa"
        # se houver duplicata do ID, prefere a versao ativa
        if tid not in tab or tab[tid][0] != "ativa":
            tab[tid] = (st, o.get("name", ""))
    return tab

dados = {v: carregar(v) for v in VERS}

citados = {}
for j in FONTE_VERSAO:
    for t in sorted(set(ID.findall(re.sub(r"(T1\d{3})\s+\.(\d{3})", r"\1.\2",
                                          open(f"03_extracao/texto/{j}.txt", encoding="utf-8").read())))):
        citados.setdefault(t, set()).add(j)
caso = pd.read_csv("04_enriquecimento/caso_indicadores.csv", dtype=str).fillna("")
for t in caso[caso.tipo == "TECNICA"].valor_neutralizado:
    citados.setdefault(t, set()).add("caso")

ctx = pd.read_csv("04_enriquecimento/tecnicas_j06_j07.csv", dtype=str).fillna("").set_index("tecnica")
norm = lambda s: re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()

linhas = []
for t in sorted(citados):
    r = {"tecnica": t, "citada_em": ";".join(sorted(citados[t]))}
    for v in VERS:
        st, nome = dados[v].get(t, ("inexistente", ""))
        r[f"status_{v}"], r[f"nome_{v}"] = st, nome
    alertas = []
    for j in sorted(citados[t] - {"caso"}):
        v = FONTE_VERSAO[j]
        if r[f"status_{v}"] != "ativa":
            alertas.append(f"{j} cita ID {r[f'status_{v}']} na v{v} que declara")
    nomes = {r[f"nome_{v}"] for v in VERS if r[f"nome_{v}"]}
    if len(nomes) > 1:
        alertas.append("nome mudou entre versoes")
    if r["status_20.1"] != "ativa":
        alertas.append(f"na v20.1: {r['status_20.1']}")
    # o texto da fonte traz o nome oficial da versao que ela declara?
    for j, col in (("J-06", "contexto_J06"), ("J-07", "contexto_J07")):
        if j in citados[t] and t in ctx.index and ctx.at[t, col]:
            nome = r[f"nome_{FONTE_VERSAO[j]}"].split(":")[-1]
            if nome and norm(nome) not in norm(ctx.at[t, col]):
                alertas.append(f"{j}: nome oficial nao encontrado no trecho")
    r["alertas"] = "; ".join(alertas)
    r["nivel_confianca"] = "Confirmado" if not alertas else "Provavel"
    r["justificativa"] = ("ID ativo e com o mesmo nome nas tres versoes" if not alertas
                          else "divergencia entre versoes; comparar por nome/descricao, nao so pelo ID")
    linhas.append(r)

df = pd.DataFrame(linhas)
df.to_csv("04_enriquecimento/tecnicas_versoes_attack.csv", index=False)
print(f"{len(df)} IDs citados; {(df.alertas == '').sum()} sem divergencia; {(df.alertas != '').sum()} com alerta")
print(df[df.alertas != ""][["tecnica", "citada_em", "status_12.1", "status_13.1", "status_20.1", "alertas"]].to_string(index=False))
