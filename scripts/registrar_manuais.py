#!/usr/bin/env python3
"""Registra no manifesto as coletas manuais (Firefox) existentes e ainda nao registradas."""
import subprocess, sys, tarfile
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd

man = pd.read_csv("02_derivados/metadados/manifesto.csv", dtype=str)
reg = set(man.arquivo)
D = Path("01_brutos/paginas")
FF = subprocess.run(["firefox", "--version"], capture_output=True, text=True).stdout.strip() or "firefox (versao nao obtida)"

def registrar(obj, p, par, obs):
    base = man[(man.objeto == obj) & (man.arquivo == f"01_brutos/paginas/{obj}.html")]
    if base.empty:
        print(f"{obj}: sem pagina-base no manifesto"); return
    if str(p) in reg:
        print(f"ja registrado: {p}"); return
    utc = datetime.fromtimestamp(p.stat().st_mtime, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    subprocess.run([sys.executable, "scripts/registrar.py", "registrar", "--objeto", obj,
                    "--fonte", base.iloc[0].fonte, "--url", base.iloc[0].url, "--ferramenta", "firefox",
                    "--versao", FF, f"--parametros={par}", "--arquivo", str(p),
                    "--data-utc", utc, "--obs", obs], check=True)

for n in range(2, 9):
    obj = f"J-0{n}"
    for nome, par in [(f"{obj}_captura.png", "captura integral manual"),
                      (f"{obj}_firefox.html", "salvamento manual, pagina completa")]:
        if (D / nome).exists():
            registrar(obj, D / nome, par, "coleta manual; data_utc = mtime do arquivo (registro posterior)")
    for pasta in D.glob(f"{obj}_firefox_*"):
        if pasta.is_dir():
            tgz = D / f"{pasta.name}.tar.gz"
            if not tgz.exists():
                with tarfile.open(tgz, "w:gz") as t:
                    t.add(pasta, arcname=pasta.name)
            registrar(obj, tgz, "recursos da pagina salva (pasta compactada)", "recursos da copia Firefox; hash do tar.gz")
