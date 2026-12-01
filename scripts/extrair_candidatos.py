#!/usr/bin/env python3
import re
from datetime import datetime, timezone
from urllib.parse import urlparse
import pandas as pd

mapa = pd.read_csv("03_extracao/mapa_texto.csv", dtype=str)
M = "January|February|March|April|May|June|July|August|September|October|November|December"
PADROES = {
    "TECNICA": r"\bT\d{4}(?:\s*\.\d{3})?\b",
    "CVE": r"\bCVE-\d{4}-\d{4,7}\b",
    "HASH_SHA256": r"\b[a-fA-F0-9]{64}\b",
    "HASH_SHA1": r"\b[a-fA-F0-9]{40}\b",
    "HASH_MD5": r"\b[a-fA-F0-9]{32}\b",
    "IPV4": r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
    "URL": r"https?://[^\s<>\"')\]]+",
    "ALIAS": r"\bLockBit(?:Supp|\s*(?:\d\.\d|Black|Green|Red))?\b",
    "DATA": rf"\b(?:{M})\s+\d{{1,2}},\s+\d{{4}}\b|\b\d{{1,2}}\s+(?:{M})\s+\d{{4}}\b|\b\d{{4}}-\d{{2}}-\d{{2}}\b",
}
SEEDS = {
    "ORGANIZACAO": ["National Crime Agency", "NCA", "FBI", "Europol", "OFAC", "CISA",
                    "Department of Justice", "Department of the Treasury", "MITRE", "FCDO"],
    "LOCAL": ["United Kingdom", "United States", "U.K.", "U.S.", "Russia", "Australia", "Canada",
              "France", "Germany", "Netherlands", "Japan", "Sweden", "Switzerland", "Finland",
              "Poland", "Ukraine", "Brazil", "China", "Spain", "Italy", "New Zealand"],
    "PESSOA": ["Dmitry Yuryevich Khoroshev", "Dmitry Khoroshev", "Khoroshev"],
    # Acrescente aqui outros nomes que você encontrar LENDO os textos.
}

def neutro(tipo, v):
    if tipo == "URL":
        return v.replace("http", "hxxp", 1).replace(".", "[.]")
    if tipo in ("IPV4", "DOMINIO"):
        return v.replace(".", "[.]")
    return v

agora = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
linhas = []
for _, r in mapa.iterrows():
    txt = re.sub(r"\s+", " ", open(r["txt"], encoding="utf-8").read())

    def add(tipo, v, ini, fim):
        ctx = txt[max(0, ini - 80): fim + 80]
        n = neutro(tipo, v)
        if n != v:
            ctx = ctx.replace(v, n)
        linhas.append({"objeto": r["objeto"], "tipo": tipo, "valor": v, "valor_neutralizado": n,
                       "contexto": ctx, "arquivo_origem": r["origem"],
                       "sha256_origem": r["sha256_origem"], "url_origem": r["url_origem"],
                       "extraido_utc": agora})

    for tipo, pat in PADROES.items():
        for m in re.finditer(pat, txt):
            v = re.sub(r"\s+", "" if tipo == "TECNICA" else " ", m.group(0))
            add(tipo, v, m.start(), m.end())
            if tipo == "URL":
                add("DOMINIO", urlparse(v).netloc, m.start(), m.end())
    for tipo, termos in SEEDS.items():
        for t in termos:
            for m in re.finditer(rf"(?<!\w){re.escape(t)}(?!\w)", txt):
                add(tipo, t, m.start(), m.end())

df = pd.DataFrame(linhas)
df.to_csv("03_extracao/candidatos.csv", index=False)
print(df.pivot_table(index="tipo", columns="objeto", values="valor", aggfunc="count", fill_value=0))
