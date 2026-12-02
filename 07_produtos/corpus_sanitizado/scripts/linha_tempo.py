#!/usr/bin/env python3
import json
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

d = pd.read_csv("03_extracao/datas_classificadas.csv", dtype=str).fillna("")
d = d[d.na_linha_do_tempo == "sim"][["data_iso", "objeto", "natureza", "observacao"]].reset_index(drop=True)
up = json.load(open("01_brutos/video/J-01.info.json")).get("upload_date")
if up:
    novo = pd.DataFrame([[f"{up[:4]}-{up[4:6]}-{up[6:]}", "J-01", "metadado_fonte",
                          "publicacao do video no YouTube (upload_date do yt-dlp)"]], columns=d.columns)
    d = pd.concat([d, novo], ignore_index=True)
d["data"] = pd.to_datetime(d.data_iso)
d = d.drop_duplicates(["data_iso", "objeto", "natureza", "observacao"]).sort_values("data")
d.drop(columns="data").to_csv("05_grafo/linha_do_tempo.csv", index=False)

lanes = sorted(d.objeto.unique()); y = {o: i for i, o in enumerate(lanes)}
fig, ax = plt.subplots(figsize=(12, 5))
for _, r in d.iterrows():
    meta = r.natureza == "metadado_fonte"
    ax.scatter(r.data, y[r.objeto], marker="o" if meta else "^", s=70, color="tab:blue" if meta else "tab:orange")
    ax.annotate(r.data_iso, (r.data, y[r.objeto]), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=7)
ax.set_yticks(range(len(lanes))); ax.set_yticklabels(lanes)
ax.set_title("Linha do tempo (circulo: metadado da fonte; triangulo: evento relatado pela fonte)")
fig.tight_layout(); fig.savefig("05_grafo/linha_do_tempo.png", dpi=150)
print(d.drop(columns="data").to_string(index=False))
