#!/usr/bin/env python3
"""Registra arquivos preservados no manifesto (SHA-256, UTC, ferramenta)."""
import argparse, csv, hashlib, sys
from datetime import datetime, timezone
from pathlib import Path

MAN = Path("02_derivados/metadados/manifesto.csv")
CAMPOS = ["id_ficha", "objeto", "fonte", "url", "data_utc", "ferramenta",
          "versao", "parametros", "arquivo", "sha256", "tamanho_bytes", "observacao"]

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()

def agora():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def ler():
    if not MAN.exists():
        return []
    with open(MAN, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def registrar(a):
    p = Path(a.arquivo)
    if not p.is_file():
        sys.exit(f"Arquivo não encontrado: {p}")
    linhas = ler()
    if any(r["arquivo"] == str(p) for r in linhas):
        sys.exit(f"Já registrado: {p}")
    novo = not MAN.exists()
    MAN.parent.mkdir(parents=True, exist_ok=True)
    reg = {
        "id_ficha": f"F-{len(linhas) + 1:04d}",
        "objeto": a.objeto, "fonte": a.fonte, "url": a.url,
        "data_utc": a.data_utc or agora(),
        "ferramenta": a.ferramenta, "versao": a.versao,
        "parametros": a.parametros, "arquivo": str(p),
        "sha256": sha256(p), "tamanho_bytes": p.stat().st_size,
        "observacao": a.obs,
    }
    with open(MAN, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS)
        if novo:
            w.writeheader()
        w.writerow(reg)
    p.chmod(0o444)
    print(f"{reg['id_ficha']}  {reg['sha256']}  {p}")

def verificar(_):
    ok = True
    for r in ler():
        p = Path(r["arquivo"])
        if not p.is_file():
            print(f"AUSENTE  {r['id_ficha']}  {p}"); ok = False
        elif sha256(p) != r["sha256"]:
            print(f"ALTERADO {r['id_ficha']}  {p}"); ok = False
        else:
            print(f"OK       {r['id_ficha']}  {p}")
    sys.exit(0 if ok else 1)

ap = argparse.ArgumentParser()
sub = ap.add_subparsers(required=True)
r = sub.add_parser("registrar")
for campo in ["objeto", "fonte", "url", "ferramenta", "versao", "parametros", "arquivo"]:
    r.add_argument(f"--{campo}", required=True)
r.add_argument("--data-utc", default="")
r.add_argument("--obs", default="")
r.set_defaults(f=registrar)
v = sub.add_parser("verificar")
v.set_defaults(f=verificar)
a = ap.parse_args()
a.f(a)
