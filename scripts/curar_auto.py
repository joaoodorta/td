#!/usr/bin/env python3
"""Regras mecanicas sobre o rascunho de entidades. Revisao humana continua obrigatoria."""
import pandas as pd

df = pd.read_csv("03_extracao/entidades_rascunho.csv", dtype=str).fillna("")
df["nota_auto"] = ""

def marca(mask, **campos):
    for k, v in campos.items():
        df.loc[mask, k] = v

# 1) Aliases: separar tipos, sem fundir entidades
def tipo_alias(v):
    if v == "LockBitSupp": return "PERSONA_ONLINE"
    if v == "LockBit": return "GRUPO_MALWARE"
    return "VARIANTE_MALWARE"
a = df.tipo == "ALIAS"
df.loc[a, "tipo"] = df.loc[a, "valor"].map(tipo_alias)
marca(a, nota_auto="tipo ajustado; entidades NAO fundidas")

# 2) Dominios
d = df.tipo == "DOMINIO"
for col in ("valor", "valor_normalizado"):
    df.loc[d, col] = df.loc[d, col].str.replace(r"(\[\.\])+$", "", regex=True)
ruido = {"www", "twitter[.]com", "www[.]twitter[.]com", "www[.]facebook[.]com",
         "www[.]instagram[.]com", "www[.]linkedin[.]com"}
rm = d & df.valor.isin(ruido)
marca(rm, revisado="descartado_auto",
      nota_auto="botao de compartilhamento/menu do site ou truncamento; nao e indicador")
tr = d & (df.valor == "www[.]cert[.]govt")
marca(tr, revisado="pendente",
      nota_auto="possivel truncamento por quebra de linha; conferir no texto de J-06")
ci = d & ~rm & ~tr
df.loc[ci, "tipo"] = "DOMINIO_CITADO"
marca(ci, nota_auto="dominio citado na fonte (institucional); NAO e indicador de comprometimento")

# 3) Pessoa: variantes do mesmo nome
p = df.tipo == "PESSOA"
canon = "Dmitry Yuryevich Khoroshev"
df.loc[p, "valor_normalizado"] = canon
ic = df.index[p & (df.valor == canon)][0]
cid = df.at[ic, "id_entidade"]
# a linha canonica herda as fontes de todas as variantes (antes so ficavam as dela)
for col in ("objeto_origem", "fonte", "hash_origem"):
    df.at[ic, col] = ";".join(sorted({x for v in df.loc[p, col] for x in v.split(";") if x}))
var = p & (df.valor != canon)
marca(var, revisado="mesclado_auto",
      nota_auto=f"variante de nome de {cid}; contagens sobrepostas")
df.at[ic, "nota_auto"] = ("recebe as fontes das variantes " + ", ".join(df.loc[var, "id_entidade"])
                          + "; n_ocorrencias e da grafia completa")

# 4) Datas: ISO e papel a classificar
dt = df.tipo == "DATA"
df.loc[dt, "valor_normalizado"] = df.loc[dt, "valor"].map(
    lambda s: pd.to_datetime(s).strftime("%Y-%m-%d"))
df["papel_data"] = ""
df.loc[dt, "papel_data"] = "a_classificar"   # publicacao | revisao | evento_citado

df.to_csv("03_extracao/entidades_auto.csv", index=False)
print(df.groupby(["tipo", "revisado"]).size().to_string())
