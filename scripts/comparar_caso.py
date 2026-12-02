#!/usr/bin/env python3
from pathlib import Path
import pandas as pd
CUR = Path("03_extracao/entidades.csv")
caso = pd.read_csv("04_enriquecimento/caso_indicadores.csv", dtype=str).fillna("")
ent = pd.read_csv(CUR if CUR.exists() else "03_extracao/entidades_auto.csv", dtype=str).fillna("")
if not CUR.exists():
    print("AVISO: entidades.csv nao existe; usando entidades_auto.csv (sem curadoria humana)")
pub = ent[ent.tipo.isin(["TECNICA","HASH_SHA256","HASH_SHA1","HASH_MD5","IPV4","CVE"])
          & ~ent.revisado.str.startswith("descartado")].copy()
pub["chave"] = pub.valor_normalizado.str.lower()

res = []
for _, r in caso.iterrows():
    m = pub[pub.chave == r.valor_neutralizado.strip().lower()]
    if len(m):
        objs = ";".join(sorted(set(";".join(m.objeto_origem).split(";"))))
        conf, just = "Possivel", f"valor consta em fonte publica ({objs}); compativel, sem prova de autoria"
    else:
        conf, just = "Inconclusivo", "valor nao consta nas fontes preservadas; ausencia nao exclui nem sustenta atribuicao"
    res.append({**r.to_dict(), "nivel_confianca": conf, "justificativa": just})
pd.DataFrame(res).to_csv("06_validacao/convergencia_indicadores.csv", index=False)
print(pd.DataFrame(res)[["id_caso","valor_neutralizado","nivel_confianca"]].to_string(index=False))
