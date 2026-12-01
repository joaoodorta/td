#!/usr/bin/env python3
import platform
from datetime import datetime, timezone
import pandas as pd

c = pd.read_csv("03_extracao/candidatos.csv", dtype=str).fillna("")
# Normaliza SÓ siglas de organização/país. Aliases e pessoas NÃO são fundidos.
NORM = {"U.S.": "United States", "U.K.": "United Kingdom",
        "NCA": "National Crime Agency", "OFAC": "Office of Foreign Assets Control"}
agora = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

g = (c.groupby(["tipo", "valor_neutralizado"])
       .agg(n_ocorrencias=("objeto", "size"),
            objeto_origem=("objeto", lambda s: ";".join(sorted(set(s)))),
            fonte=("url_origem", lambda s: ";".join(sorted(set(s)))),
            hash_origem=("sha256_origem", lambda s: ";".join(sorted(set(s)))),
            contexto_exemplo=("contexto", "first"))
       .reset_index().rename(columns={"valor_neutralizado": "valor"}))
g.insert(0, "id_entidade", [f"E-{i + 1:04d}" for i in range(len(g))])
g["valor_normalizado"] = g["valor"].map(lambda v: NORM.get(v, v))
g["data_utc"] = agora
g["ferramenta"] = "regex+pandas"
g["versao"] = f"python {platform.python_version()}; pandas {pd.__version__}"
g["tipo_informacao"] = "informacao_externa"
g["nivel_confianca"] = "Inconclusivo"
g["justificativa"] = ""
g["revisado"] = "nao"
g.to_csv("03_extracao/entidades_rascunho.csv", index=False)
print(len(g), "entidades candidatas")
