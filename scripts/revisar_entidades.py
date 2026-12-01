#!/usr/bin/env python3
"""Revisao humana assistida de entidades (retomavel). Nada e aceito sem decisao explicita."""
import argparse
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd

TIPOS = ["GRUPO_MALWARE", "VARIANTE_MALWARE", "PERSONA_ONLINE", "PESSOA",
         "ORGANIZACAO", "LOCAL", "CVE", "TECNICA"]
ap = argparse.ArgumentParser()
ap.add_argument("--revisor", required=True)
ap.add_argument("--tipo", choices=TIPOS)
a = ap.parse_args()

SRC, DST = Path("03_extracao/entidades_auto.csv"), Path("03_extracao/entidades.csv")
df = pd.read_csv(DST if DST.exists() else SRC, dtype=str).fillna("")
for c in ("revisor", "revisado_utc"):
    if c not in df.columns:
        df[c] = ""
agora = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def decidir(i, ok, motivo):
    if ok:
        df.loc[i, ["revisado", "nivel_confianca", "tipo_informacao"]] = ["sim", "Confirmado", "informacao_externa"]
        df.at[i, "justificativa"] = (f"mencionado em {df.at[i, 'objeto_origem']}; contexto conferido por {a.revisor}"
                                     + (f"; {motivo}" if motivo else ""))
    else:
        df.loc[i, ["revisado", "nivel_confianca"]] = ["descartado_humano", "Inconclusivo"]
        df.at[i, "justificativa"] = f"descartado por {a.revisor}: {motivo or 'sem papel claro na fonte'}"
    df.at[i, "revisor"], df.at[i, "revisado_utc"] = a.revisor, agora()
    df.to_csv(DST, index=False)

fila = list(df[df.tipo.isin([a.tipo] if a.tipo else TIPOS) & (df.revisado == "nao")].index)
print(f"{len(fila)} pendente(s). Opcoes: [a]ceitar [d]escartar [p]ular [t]odos do tipo [q]uit")
k = 0
while k < len(fila):
    i = fila[k]; r = df.loc[i]
    print(f"\n[{k + 1}/{len(fila)}] {r.id_entidade} {r.tipo}: {r.valor}  (x{r.n_ocorrencias}; {r.objeto_origem})")
    print("   contexto:", r.contexto_exemplo[:300])
    op = input("> ").strip().lower()
    if op == "q":
        break
    if op == "p":
        k += 1; continue
    if op in ("a", "d"):
        decidir(i, op == "a", input("   motivo (opcional)> ").strip()); k += 1; continue
    if op == "t":
        resto = [j for j in fila[k:] if df.at[j, "tipo"] == r.tipo and df.at[j, "revisado"] == "nao"]
        if input(f"   aceitar {len(resto)} restantes de {r.tipo}? digite CONFIRMO > ") == "CONFIRMO":
            for j in resto:
                decidir(j, True, "aceite em lote apos revisao de amostra")
            fila = [j for j in fila if df.at[j, "revisado"] == "nao"]; k = 0
        continue
    print("   opcao invalida")
print("\n" + df[df.tipo.isin(TIPOS)].groupby(["tipo", "revisado"]).size().to_string())
