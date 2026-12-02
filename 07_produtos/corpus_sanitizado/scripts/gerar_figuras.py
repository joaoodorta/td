#!/usr/bin/env python3
"""Figuras estaticas do relatorio (07_produtos/figuras/). Le apenas tabelas do projeto.

fig1_grafo_relacoes.png   recorte do grafo: fontes, entidades de ameaca, indicadores do caso e hipoteses,
                          com classe da relacao codificada por estilo de linha (nao so por cor)
fig2_linha_do_tempo.png   datas de publicacao/revisao (metadado da fonte) e eventos relatados pelas fontes
fig3_tecnicas_fontes.png  sobreposicao de tecnicas entre J-06, J-07 e J-08 apos mapear revogacoes (ATT&CK v20.1)

A pessoa nominada pelas fontes aparece so pelo ID (E-0073), sem nome nem imagem (LGPD; lacuna L-10).
"""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

OUT = Path("07_produtos/figuras"); OUT.mkdir(parents=True, exist_ok=True)
# paleta de referencia (modo claro): 3 primeiros slots categoricos, validos para todos os pares
AZUL, LARANJA, AQUA = "#257de0", "#f47230", "#00b894"
TXT, TXT2, CINZA, GRADE = "#191919", "#666666", "#9c9c9c", "#e5e5e5"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": TXT,
                     "axes.edgecolor": CINZA, "axes.labelcolor": TXT2, "xtick.color": TXT2, "ytick.color": TXT2})

nos = pd.read_csv("05_grafo/nos.csv", dtype=str).fillna("").set_index("id_no")
ar = pd.read_csv("05_grafo/arestas.csv", dtype=str).fillna("")

# ---------- Figura 1: recorte do grafo ----------
docs = [f"J-0{i}" for i in range(1, 9)]
ameaca = ["E-0001", "E-0002", "E-0003", "E-0004", "E-0005", "E-0006", "E-0007", "E-0073"]
corr = ar[ar.classe == "correlacao_tecnica"]
tecs = list(dict.fromkeys(corr.destino))
caso = [f"S-0{i}" for i in range(1, 6)]
pos = {d: (0, 7 - i) for i, d in enumerate(docs)}
pos.update({e: (2.2, 7.2 - i * 0.95) for i, e in enumerate(ameaca)})
pos.update({t: (4.4, 6 - i * 1.2) for i, t in enumerate(tecs)})
pos.update({s: (6.4, 6 - i * 1.2) for i, s in enumerate(caso)})
ROT = {"E-0073": "Pessoa nomeada pelas fontes (E-0073)", "S-05": "SHA-256 fictício (zeros)"}
rot = lambda n: ROT.get(n) or (nos.at[n, "valor"].split(": ")[-1] if n in nos.index else n)

fig, ax = plt.subplots(figsize=(11, 7.2))
for _, r in ar[(ar.classe == "mencao") & ar.origem.isin(ameaca + tecs) & ar.destino.isin(docs)].iterrows():
    (x0, y0), (x1, y1) = pos[r.origem], pos[r.destino]
    ax.plot([x0, x1], [y0, y1], color=GRADE, lw=1, zorder=1)
for _, r in ar[ar.classe == "fonte_primaria"].drop_duplicates(["origem", "destino"]).iterrows():
    (x0, y0), (x1, y1) = pos[r.origem], pos[r.destino]
    ax.annotate("", (x1 - 0.12, y1 - 0.12), (x0 - 0.12, y0 + 0.12), zorder=3,
                arrowprops=dict(arrowstyle="-|>", color=TXT, lw=2, connectionstyle="arc3,rad=0.6"))
    ax.text(3.9, (y0 + y1) / 2, "operaria_persona\nJ-03 (NCA) e J-05 (OFAC):\na fonte afirma (Confirmado)",
            fontsize=7.5, color=TXT, va="center")
for _, r in corr.iterrows():
    (x0, y0), (x1, y1) = pos[r.origem], pos[r.destino]
    ax.plot([x0, x1], [y0, y1], color=TXT2, lw=1.6, ls=(0, (5, 3)), zorder=2)
    ax.text((x0 + x1) / 2, y0 + 0.15, "Possível", fontsize=7.5, color=TXT2, ha="center")
for n in docs:
    ax.scatter(*pos[n], marker="s", s=260, color=AZUL, edgecolor="white", lw=2, zorder=4)
    ax.text(pos[n][0] - 0.25, pos[n][1], n, ha="right", va="center", fontsize=9)
for n in ameaca:
    ax.scatter(*pos[n], marker="o", s=200, color=LARANJA, edgecolor="white", lw=2, zorder=4)
    ax.text(pos[n][0] + 0.22, pos[n][1], rot(n), va="center", fontsize=8.5)
for n in tecs:
    ax.scatter(*pos[n], marker="o", s=200, color="white", edgecolor=TXT2, lw=1.6, zorder=4)
    ax.text(pos[n][0], pos[n][1] - 0.35, nos.at[n, "valor"], ha="center", va="top", fontsize=8.5)
for n in caso:
    ax.scatter(*pos[n], marker="D", s=170, color=AQUA, edgecolor="white", lw=2, zorder=4)
    ax.text(pos[n][0] + 0.22, pos[n][1], f"{n}  {rot(n)}" + ("" if n in set(corr.origem) else "\n(sem correspondência: Inconclusivo)"),
            va="center", fontsize=8)
ax.text(-0.85, -0.25, "J-01 (vídeo) e J-08 ficaram fora da extração de entidades: sem linhas de menção.", fontsize=7.5, color=TXT2)
ax.text(6.3, 0.2, "Hipóteses H1 (converge com o LockBit real), H2 (imitação\nou reuso de marca) e H3 (falsa atribuição): Inconclusivo,\nsem aresta, pois nenhuma evidência as sustenta ou exclui",
        fontsize=8, color=TXT2, va="top", bbox=dict(boxstyle="round,pad=0.5", fc="#f5f5f5", ec=GRADE))
leg = [Line2D([], [], marker="s", ls="", color=AZUL, ms=9, label="Fonte preservada (J-01 a J-08)"),
       Line2D([], [], marker="o", ls="", color=LARANJA, ms=9, label="Grupo, variante, persona ou pessoa"),
       Line2D([], [], marker="o", ls="", mfc="white", mec=TXT2, ms=9, label="Técnica ATT&CK"),
       Line2D([], [], marker="D", ls="", color=AQUA, ms=8, label="Indicador do caso (sintético)"),
       Line2D([], [], color=TXT, lw=2, label="Relação declarada por fonte primária"),
       Line2D([], [], color=TXT2, lw=1.6, ls=(0, (5, 3)), label="Correlação técnica"),
       Line2D([], [], color=GRADE, lw=2, label="Menção na fonte (não é relação)")]
ax.legend(handles=leg, loc="upper left", bbox_to_anchor=(0, 0.0), ncol=4, frameon=False, fontsize=8)
ax.set_xlim(-0.9, 9.6); ax.set_ylim(-0.6, 7.6); ax.axis("off")
ax.set_title("Recorte do grafo de relacionamentos: o estilo da linha indica a classe da relação",
             loc="left", fontsize=11, color=TXT)
fig.tight_layout(); fig.savefig(OUT / "fig1_grafo_relacoes.png", dpi=200, facecolor="white"); plt.close(fig)

# ---------- Figura 2: linha do tempo ----------
lt = pd.read_csv("05_grafo/linha_do_tempo.csv", dtype=str)
lt["data"] = pd.to_datetime(lt.data_iso)
lanes = docs; y = {o: len(lanes) - 1 - i for i, o in enumerate(lanes)}
fig, ax = plt.subplots(figsize=(11, 5.2))
for yy in y.values():
    ax.axhline(yy, color=GRADE, lw=0.8, zorder=0)
for nat, mk, cor, nome in (("metadado_fonte", "o", AZUL, "Data da própria fonte (publicação ou revisão)"),
                           ("evento_citado", "^", LARANJA, "Evento relatado pela fonte")):
    s = lt[lt.natureza == nat]
    ax.scatter(s.data, s.objeto.map(y), marker=mk, s=70, color=cor, edgecolor="white", lw=1.5, zorder=3, label=nome)
for o, g in lt.groupby("objeto"):
    g = g.sort_values("data").reset_index(drop=True); grupos = [[g.loc[0]]]
    for i in range(1, len(g)):   # datas a menos de 120 dias na mesma faixa viram um rotulo so
        (grupos[-1].append if (g.loc[i, "data"] - grupos[-1][-1].data).days < 120 else lambda r: grupos.append([r]))(g.loc[i])
    for k, gr in enumerate(grupos):
        txt = gr[0].data_iso if len(gr) == 1 else f"{gr[0].data_iso} a {gr[-1].data_iso} ({len(gr)} datas)"
        meio = gr[0].data + (gr[-1].data - gr[0].data) / 2
        ax.annotate(txt, (meio, y[o]), textcoords="offset points", xytext=(0, 9 if k % 2 == 0 else -15),
                    ha="center", fontsize=7, color=TXT2)
ax.annotate("D-01: vídeo publicado 9 dias\ndepois do comunicado", (pd.Timestamp("2024-02-29"), y["J-01"]),
            xytext=(pd.Timestamp("2022-06-01"), y["J-01"] + 0.1), fontsize=8, color=TXT, va="center",
            arrowprops=dict(arrowstyle="-", color=TXT2, lw=0.8))
ax.set_yticks(list(y.values())); ax.set_yticklabels(list(y.keys()))
ax.spines[["top", "right", "left"]].set_visible(False); ax.tick_params(axis="y", length=0)
ax.set_ylim(-0.7, len(lanes) - 0.3)
ax.legend(loc="lower left", bbox_to_anchor=(0, -0.22), ncol=2, frameon=False, fontsize=8.5)
ax.set_title("Linha do tempo das fontes", loc="left", fontsize=11, color=TXT)
fig.tight_layout(); fig.savefig(OUT / "fig2_linha_do_tempo.png", dpi=200, facecolor="white"); plt.close(fig)

# ---------- Figura 3: tecnicas por fonte ----------
v = pd.read_csv("04_enriquecimento/tecnicas_versoes_attack.csv", dtype=str).fillna("")
mapa = {r.tecnica: (r["status_20.1"].split("-> ")[1] if "->" in r["status_20.1"] else r.tecnica) for _, r in v.iterrows()}
fontes = {j: {mapa[t] for t in v[v.citada_em.str.contains(j)].tecnica} for j in ("J-06", "J-07", "J-08")}
caso_t = {mapa[t] for t in v[v.citada_em.str.contains("caso")].tecnica}
todas = set().union(*fontes.values())
combo = {}
for t in todas:
    k = " + ".join(j for j in fontes if t in fontes[j])
    combo.setdefault(k, set()).add(t)
ordem = sorted(combo, key=lambda k: (-k.count("+"), -len(combo[k])))
fig, ax = plt.subplots(figsize=(9, 4.2))
ys = range(len(ordem))[::-1]
ax.barh(list(ys), [len(combo[k]) for k in ordem], height=0.62, color=AZUL, edgecolor="white", lw=2, zorder=2)
for yy, k in zip(ys, ordem):
    c = sorted(combo[k] & caso_t)
    ax.text(len(combo[k]) + 0.3, yy, f"{len(combo[k])}" + (f"   inclui as técnicas do caso: {', '.join(c)}" if c else ""),
            va="center", fontsize=8.5, color=TXT)
ax.set_yticks(list(ys)); ax.set_yticklabels(["só " + k if "+" not in k else k for k in ordem])
ax.xaxis.grid(True, color=GRADE, lw=0.8); ax.set_axisbelow(True)
ax.spines[["top", "right", "left"]].set_visible(False); ax.tick_params(axis="y", length=0)
ax.set_xlabel("Técnicas ATT&CK (IDs da v20.1 após mapear revogações)")
ax.set_xlim(0, max(len(s) for s in combo.values()) + 16)
ax.set_title(f"Em que fontes aparece cada técnica ({len(todas)} técnicas distintas)", loc="left", fontsize=11, color=TXT)
fig.tight_layout(); fig.savefig(OUT / "fig3_tecnicas_fontes.png", dpi=200, facecolor="white"); plt.close(fig)

for k in ordem:
    print(f"{k:22s} {len(combo[k]):3d}  caso: {sorted(combo[k] & caso_t)}")
print("figuras em", OUT)
