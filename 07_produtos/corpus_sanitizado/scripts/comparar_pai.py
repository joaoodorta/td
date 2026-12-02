#!/usr/bin/env python3
import pandas as pd
t = pd.read_csv("04_enriquecimento/tecnicas_j06_j07.csv", dtype=str)
t["pai"] = t.tecnica.str.split(".").str[0]
j6 = set(t[t.em_J06 == "True"].pai); j7 = set(t[t.em_J07 == "True"].pai)
linhas = [{"tecnica_pai": p, "em_J06": p in j6, "em_J07": p in j7} for p in sorted(j6 | j7)]
pd.DataFrame(linhas).to_csv("04_enriquecimento/tecnicas_nivel_pai.csv", index=False)
print("ambas:", len(j6 & j7), "| so J-06:", len(j6 - j7), "| so J-07:", len(j7 - j6), "| total:", len(j6 | j7))
print("so J-06:", sorted(j6 - j7))
print("so J-07:", sorted(j7 - j6))
