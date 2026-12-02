#!/usr/bin/env python3
import json, sys
import pandas as pd

ATTACK_V = sys.argv[1] if len(sys.argv) > 1 else "COLOQUE_A_VERSAO"
c = pd.read_csv("03_extracao/candidatos.csv", dtype=str).fillna("")
t = c[c.tipo == "TECNICA"]
def ctx(obj, tec):
    x = t[(t.objeto == obj) & (t.valor == tec)]
    return x.contexto.iloc[0] if len(x) else ""
j6, j7 = set(t[t.objeto == "J-06"].valor), set(t[t.objeto == "J-07"].valor)

linhas, tecnicas = [], []
cor = {"ambas": "#31a354", "so_J06": "#fdae6b", "so_J07": "#9ecae1"}
for tec in sorted(j6 | j7):
    sit = "ambas" if tec in j6 and tec in j7 else ("so_J06" if tec in j6 else "so_J07")
    linhas.append({"tecnica": tec, "em_J06": tec in j6, "em_J07": tec in j7, "situacao": sit,
                   "contexto_J06": ctx("J-06", tec), "contexto_J07": ctx("J-07", tec)})
    tecnicas.append({"techniqueID": tec, "color": cor[sit],
                     "comment": f"Fontes preservadas: {sit}. Mapeamento de comportamento documentado pelas fontes, não do caso."})

pd.DataFrame(linhas).to_csv("04_enriquecimento/tecnicas_j06_j07.csv", index=False)
layer = {"name": "LockBit - J-06 x J-07 (fontes públicas)",
         "versions": {"attack": ATTACK_V, "navigator": "5.1.0", "layer": "4.5"},
         "domain": "enterprise-attack",
         "description": "Técnicas citadas nas fontes públicas preservadas. Verde: ambas; laranja: só CISA; azul: só MITRE.",
         "techniques": tecnicas}
json.dump(layer, open("04_enriquecimento/camada_lockbit.json", "w"), indent=2)
print(pd.DataFrame(linhas).situacao.value_counts())
