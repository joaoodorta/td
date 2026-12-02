#!/usr/bin/env python3
import subprocess, sys, glob
from pathlib import Path
import pandas as pd

man = pd.read_csv("02_derivados/metadados/manifesto.csv", dtype=str)
arqs = set(man.arquivo)
rel = pd.read_csv("05_grafo/relacoes_declaradas.csv", dtype=str).fillna("") if Path("05_grafo/relacoes_declaradas.csv").exists() else pd.DataFrame(columns=["origem"])
run = lambda *c: subprocess.run(c, capture_output=True, text=True).returncode

itens = [(f"{o} no manifesto", o in set(man.objeto)) for o in [f"J-0{i}" for i in range(1, 9)]]
itens += [
    ("J-01.mp4 registrado (hash do video de origem)", "01_brutos/video/J-01.mp4" in arqs),
    ("J-01.info.json registrado", "01_brutos/video/J-01.info.json" in arqs),
    ("manifesto integro (verificar)", run(sys.executable, "scripts/registrar.py", "verificar") == 0),
    ("entidades.csv curado existe", Path("03_extracao/entidades.csv").exists()),
    ("ao menos 1 relacao declarada real", (rel.origem != "EXEMPLO-APAGAR").sum() > 0),
    ("validar_grafo sem erros", run(sys.executable, "scripts/validar_grafo.py") == 0),
    ("imagens oficiais coletadas (3.4)", any(Path("01_brutos/imagens").glob("*")) if Path("01_brutos/imagens").exists() else False),
    ("busca reversa registrada e valida (3.5)", run(sys.executable, "scripts/validar_busca_reversa.py") == 0),
    ("segunda copia pelo Firefox de J-02, J-03 e J-04", all(Path(f"01_brutos/paginas/{o}_firefox.html").exists() for o in ("J-02", "J-03", "J-04"))),
    ("capturas PNG das paginas (6 ou mais)", len(glob.glob("01_brutos/paginas/J-0*_captura.png")) >= 6),
]
for t, ok in itens:
    print(("OK       " if ok else "PENDENTE ") + t)
print(f"\n{sum(not ok for _, ok in itens)} pendencia(s)")
