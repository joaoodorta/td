#!/usr/bin/env python3
import pandas as pd
from pyvis.network import Network

nos = pd.read_csv("05_grafo/nos.csv", dtype=str).fillna("")
ar = pd.read_csv("05_grafo/arestas.csv", dtype=str).fillna("")
COR = {"DOCUMENTO": "#4c78a8", "ORGANIZACAO": "#9d755d", "LOCAL": "#79706e", "PESSOA": "#e45756",
       "PERSONA_ONLINE": "#b279a2", "GRUPO_MALWARE": "#f58518", "VARIANTE_MALWARE": "#ffbf79",
       "TECNICA": "#54a24b", "CVE": "#88d27a", "CASO_INDICADOR": "#bab0ac", "HIPOTESE": "#d4a6c8"}
ESTILO = {"fonte_primaria": dict(color="#1a7f37", width=3, dashes=False),
          "mencao": dict(color="#c9c9c9", width=1, dashes=False),
          "correlacao_tecnica": dict(color="#d97706", width=2, dashes=[8, 6]),
          "hipotese": dict(color="#b42318", width=2, dashes=[2, 6])}
net = Network(height="850px", width="100%", directed=True, cdn_resources="in_line",
              heading="Verde solido: fonte primaria | Laranja tracejado: correlacao tecnica | "
                      "Vermelho pontilhado: hipotese | Cinza: mencao em documento")
for _, n in nos.iterrows():
    tip = f"{n.tipo} | {n.valor} | confianca: {n.nivel_confianca} | objeto: {n.objeto_origem} | hash: {n.hash[:16]}"
    net.add_node(n.id_no, label=n.valor[:40], title=tip, color=COR.get(n.tipo, "#999999"),
                 shape="box" if n.tipo in ("DOCUMENTO", "HIPOTESE") else "dot", size=15)
for _, a in ar.iterrows():
    tip = " | ".join(x for x in [a.relacao, a.classe, a.nivel_confianca, a.atribuicao, a.trecho_fonte, a.justificativa] if x)
    net.add_edge(a.origem, a.destino, title=tip, label="" if a.classe == "mencao" else a.nivel_confianca,
                 **ESTILO[a.classe])
net.write_html("05_grafo/grafo.html")
print("gerado: 05_grafo/grafo.html")
