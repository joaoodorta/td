#!/usr/bin/env python3
"""Gera o corpus sanitizado: tabelas derivadas sem dado pessoal, sem copias de conteudo de terceiros."""
import hashlib, re, sys
from pathlib import Path
import pandas as pd

OUT = Path("07_produtos/corpus_sanitizado")
MAP = [("Dmitry Yuryevich Khoroshev", "[PESSOA-01]"), ("Dmitry Khoroshev", "[PESSOA-01]"),
       ("Khoroshev", "[PESSOA-01]"), ("Yuryevich", "[PESSOA-01]"), ("LockBitSupp", "[PERSONA-01]"), ("Dmitry", "[PESSOA-01]")]
LOOK = {k.lower(): v for k, v in MAP}
PAT = re.compile("|".join(re.escape(k) for k, _ in MAP), re.I)
sub = lambda s: PAT.sub(lambda m: LOOK[m.group(0).lower()], s)

ENT = "03_extracao/entidades.csv" if Path("03_extracao/entidades.csv").exists() else "03_extracao/entidades_auto.csv"
ARQ = [
    "02_derivados/metadados/manifesto.csv", ENT, "03_extracao/datas_classificadas.csv",
    "04_enriquecimento/tecnicas_j06_j07.csv", "04_enriquecimento/tecnicas_nivel_pai.csv",
    "04_enriquecimento/ioc_j08.csv", "04_enriquecimento/caso_indicadores.csv", "04_enriquecimento/camada_lockbit.json",
    "05_grafo/nos.csv", "05_grafo/arestas.csv", "05_grafo/relacoes_declaradas.csv",
    "05_grafo/divergencias.csv", "05_grafo/linha_do_tempo.csv",
    "06_validacao/matriz_evidencias.csv", "06_validacao/lacunas_diligencias.csv",
    "06_validacao/convergencia_indicadores.csv",
    "07_produtos/POP_01_preservacao_correlacao.md", "07_produtos/POP_02_validacao_perfis_imagens_videos.md",
] + sorted(str(p) for p in Path("scripts").glob("*.py") if p.name != "sanitizar_corpus.py") \
  + sorted(str(p) for p in Path("scripts").glob("*.sh"))
DROP = {"contexto", "contexto_exemplo", "frase", "trecho_fonte"}

if OUT.exists():
    for f in OUT.rglob("*"):
        if f.is_file():
            f.unlink()
OUT.mkdir(parents=True, exist_ok=True)
copiados = []
for rel in ARQ:
    src = Path(rel)
    if not src.exists():
        print("ausente (ignorado):", rel); continue
    dst = OUT / rel; dst.parent.mkdir(parents=True, exist_ok=True)
    if src.suffix == ".csv":
        df = pd.read_csv(src, dtype=str).fillna("")
        df = df.drop(columns=[c for c in df.columns if c in DROP])
        df = df.apply(lambda c: c.map(sub))
        df.to_csv(dst, index=False)
    else:
        dst.write_text(sub(src.read_text(encoding="utf-8", errors="replace")), encoding="utf-8")
    copiados.append(dst)

(OUT / "LEIA-ME.md").write_text(f"""# Corpus sanitizado (Cronos Brasil)

Contém tabelas derivadas, scripts e POPs. NÃO contém: páginas, PDFs, vídeo, quadros, imagens, textos extraídos de terceiros,
nem a coluna de contexto das entidades.
Nomes de pessoa e pseudônimo foram substituídos por [PESSOA-01] e [PERSONA-01]; a chave fica no repositório privado.
Os scripts aqui são cópias para leitura: constantes que continham nomes foram mascaradas e podem não executar igual ao original. A coluna `trecho_fonte` (citações das fontes) também foi removida.
Entidades de origem: `{ENT}`{' (RASCUNHO, sem curadoria humana)' if 'auto' in ENT else ''}.
Os indicadores do caso são sintéticos. Os hashes de cada arquivo estão em MANIFESTO_CORPUS.csv.
Decisão final sobre o que publicar: orientador (LGPD, lacuna L-10).
""", encoding="utf-8")
copiados.append(OUT / "LEIA-ME.md")

linhas = ["arquivo,sha256"]
for f in sorted(OUT.rglob("*")):
    if f.is_file() and f.name != "MANIFESTO_CORPUS.csv":
        linhas.append(f"{f.relative_to(OUT)},{hashlib.sha256(f.read_bytes()).hexdigest()}")
(OUT / "MANIFESTO_CORPUS.csv").write_text("\n".join(linhas) + "\n", encoding="utf-8")

vaza = []
for f in OUT.rglob("*"):
    if f.is_file():
        t = f.read_text(encoding="utf-8", errors="replace").lower()
        vaza += [(str(f.relative_to(OUT)), n) for n in ("khoroshev", "lockbitsupp", "dmitry", "yuryevich") if n in t]
print(f"{len(copiados)} arquivos em {OUT}")
if vaza:
    print("VAZAMENTO DETECTADO:")
    for f, n in vaza: print("  ", f, "->", n)
    sys.exit(1)
print("verificacao de vazamento: nenhum nome encontrado")
