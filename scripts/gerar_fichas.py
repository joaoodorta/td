#!/usr/bin/env python3
"""Fichas de aquisicao por objeto, geradas do manifesto; hash reconferido no momento da geracao."""
import hashlib, re, sys
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd

man = pd.read_csv("02_derivados/metadados/manifesto.csv", dtype=str).fillna("")
OUT = Path("07_produtos/fichas"); OUT.mkdir(parents=True, exist_ok=True)
agora = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

def estado(r):
    p = Path(r.arquivo)
    if not p.is_file():
        return "AUSENTE"
    return "OK" if sha(p) == r.sha256 else "ALTERADO"

man["estado"] = man.apply(estado, axis=1)
man["posterior"] = man.observacao.str.contains("posterior|mtime", case=False)
esc = lambda s: str(s).replace("|", "\\|").replace("\n", " ")

indice = []
for obj, g in man.groupby("objeto", sort=True):
    nome = re.sub(r"[^A-Za-z0-9_-]+", "_", obj).strip("_")
    L = [f"# Ficha de aquisição e preservação: {obj}", "",
         f"Gerada em {agora} (UTC) a partir de `02_derivados/metadados/manifesto.csv`.", "",
         f"- Fonte(s): {', '.join(sorted(set(g.fonte)))}",
         f"- URL(s): {', '.join(sorted(set(g.url)))}", "",
         "| Ficha | Data/hora UTC | Ferramenta | Versão | Parâmetros | Arquivo | SHA-256 | Bytes | Hash hoje | Obs. |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for _, r in g.iterrows():
        L.append("| " + " | ".join(esc(x) for x in [r.id_ficha, r.data_utc, r.ferramenta, r.versao, r.parametros,
                 r.arquivo, r.sha256, r.tamanho_bytes, r.estado, r.observacao]) + " |")
    L += ["", "Responsável pela coleta: ____________________   Revisor: ____________________   Data: ____________", ""]
    (OUT / f"ficha_{nome}.md").write_text("\n".join(L), encoding="utf-8")
    indice.append((obj, len(g), int((g.estado != "OK").sum()), int(g.posterior.sum())))

I = ["# Índice das fichas de aquisição", "", f"Gerado em {agora} UTC.", "",
     "| Objeto | Arquivos | Fora de OK | Registro posterior à coleta |", "|---|---|---|---|"]
I += [f"| {o} | {n} | {b} | {p} |" for o, n, b, p in indice]
(OUT / "INDEX.md").write_text("\n".join(I) + "\n", encoding="utf-8")

for o, n, b, p in indice:
    print(f"{o:<14} arquivos={n:<3} fora_de_OK={b} registro_posterior={p}")
sys.exit(1 if (man.estado != "OK").any() else 0)
