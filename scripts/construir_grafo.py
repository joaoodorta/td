#!/usr/bin/env python3
"""Constroi nos e arestas (secao 10 do documento). Nada vira 'Confirmado' sem revisao humana."""
import csv, hashlib, platform, re
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd

AGORA = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
FERR, VERS = "construir_grafo.py", f"python {platform.python_version()}; pandas {pd.__version__}"
OUT = Path("05_grafo"); OUT.mkdir(exist_ok=True)
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

man = {r["arquivo"]: r for r in csv.DictReader(open("02_derivados/metadados/manifesto.csv", encoding="utf-8"))}
docs = pd.read_csv("03_extracao/mapa_texto.csv", dtype=str)
HASH_DOC = dict(zip(docs.objeto, docs.sha256_origem)); URL_DOC = dict(zip(docs.objeto, docs.url_origem))
if "01_brutos/video/J-01.mp4" in man:
    HASH_DOC["J-01"] = man["01_brutos/video/J-01.mp4"]["sha256"]
    URL_DOC["J-01"] = man["01_brutos/video/J-01.mp4"]["url"]

nos, arestas = [], []
def no(id_, tipo, valor, fonte, objeto, h, conf, tinfo, just):
    nos.append(dict(id_no=id_, tipo=tipo, valor=valor, fonte=fonte, data_utc=AGORA, ferramenta=FERR,
                    versao=VERS, objeto_origem=objeto, hash=h, nivel_confianca=conf,
                    tipo_informacao=tinfo, justificativa=just))
def ar(rel, classe, o, d, fonte, objeto, h, conf, tinfo, just, trecho="", atrib="", modal=""):
    arestas.append(dict(id_aresta=f"A-{len(arestas) + 1:04d}", origem=o, destino=d, relacao=rel,
                        classe=classe, fonte=fonte, data_utc=AGORA, ferramenta=FERR, versao=VERS,
                        objeto_origem=objeto, hash=h, nivel_confianca=conf, tipo_informacao=tinfo,
                        justificativa=just, trecho_fonte=trecho, atribuicao=atrib, modalidade=modal))

# Documentos
for o in sorted(HASH_DOC):
    no(o, "DOCUMENTO", o, URL_DOC[o], o, HASH_DOC[o], "Confirmado", "fato_observado",
       "objeto preservado no manifesto; o nivel vale para existencia e integridade do arquivo, nao para o conteudo")

# Entidades
CURADO = Path("03_extracao/entidades.csv").exists()
ent = pd.read_csv("03_extracao/entidades.csv" if CURADO else "03_extracao/entidades_auto.csv", dtype=str).fillna("")
if not CURADO:
    print("AVISO: entidades.csv nao existe. Usando entidades_auto.csv; nenhuma entidade sera 'Confirmado'.")
TIPOS = {"GRUPO_MALWARE", "VARIANTE_MALWARE", "PERSONA_ONLINE", "PESSOA", "ORGANIZACAO", "LOCAL", "TECNICA", "CVE"}
ent = ent[ent.tipo.isin(TIPOS) & ~ent.revisado.str.startswith(("descartado", "mesclado"))]
for _, r in ent.iterrows():
    revisada = CURADO and r.revisado == "sim"
    conf = r.nivel_confianca if revisada else "Inconclusivo"
    no(r.id_entidade, r.tipo, r.valor_normalizado or r.valor, r.fonte, r.objeto_origem, r.hash_origem,
       conf, r.tipo_informacao or "informacao_externa",
       r.justificativa or "entidade extraida automaticamente; sem revisao humana")
    for o in r.objeto_origem.split(";"):
        if o in HASH_DOC:
            ar("mencionado_em", "mencao", r.id_entidade, o, URL_DOC[o], o, HASH_DOC[o],
               "Confirmado" if revisada else "Inconclusivo", "fato_observado",
               "a fonte preservada contem a mencao; nao implica relacao entre entidades")

# Caso hipotetico (indicadores SINTETICOS) e hipoteses
CASO = "04_enriquecimento/caso_indicadores.csv"
caso = pd.read_csv(CASO, dtype=str).fillna(""); H_CASO = sha(CASO)
for _, r in caso.iterrows():
    no(r.id_caso, "CASO_INDICADOR", f"{r.tipo}: {r.valor_neutralizado}", CASO, "caso_hipotetico", H_CASO,
       "Inconclusivo", "hipotese", f"origem_do_dado={r.origem_do_dado}; discriminante={r.discriminante}")
PLANO = "00_plano/plano_de_coleta.md"
H_PLANO = sha(PLANO) if Path(PLANO).exists() else ""
for h, txt in [("H1", "O caso converge com o LockBit real"),
               ("H2", "O caso e imitacao ou reutilizacao de marca"),
               ("H3", "O caso e falsa atribuicao")]:
    no(h, "HIPOTESE", txt, PLANO, "plano", H_PLANO, "Inconclusivo", "hipotese",
       "hipotese concorrente; permanece Inconclusivo ate haver evidencia independente")

# Correlacao tecnica: caso x valores publicos
CONV = "06_validacao/convergencia_indicadores.csv"
conv = pd.read_csv(CONV, dtype=str).fillna(""); H_CONV = sha(CONV)
tec_no = {n["valor"]: n["id_no"] for n in nos if n["tipo"] in ("TECNICA", "CVE")}
for _, r in conv.iterrows():
    alvo = tec_no.get(r.valor_neutralizado)
    if r.nivel_confianca in ("Possivel", "Provavel") and alvo:
        ar("compativel_com", "correlacao_tecnica", r.id_caso, alvo, CONV, "caso_hipotetico", H_CONV,
           r.nivel_confianca, "correlacao", f"{r.justificativa}; discriminante={r.discriminante}")
    elif r.nivel_confianca in ("Possivel", "Provavel"):
        print(f"AVISO: {r.id_caso} ({r.valor_neutralizado}) nao tem no correspondente nas entidades revisadas")

# Relacoes declaradas (manual)
REL = OUT / "relacoes_declaradas.csv"
if not REL.exists():
    REL.write_text('origem,destino,relacao,classe,objeto,modalidade,trecho_fonte,atribuicao,nivel_confianca,justificativa\n'
                   'EXEMPLO-APAGAR,EXEMPLO-APAGAR,exemplo,fonte_primaria,J-03,afirmacao,"trecho curto da fonte",'
                   '"segundo a NCA",Confirmado,"a fonte afirma isto; nao e conclusao propria"\n', encoding="utf-8")
rel = pd.read_csv(REL, dtype=str).fillna("")
for _, r in rel[rel.origem != "EXEMPLO-APAGAR"].iterrows():
    cl = r.classe or "fonte_primaria"
    ar(r.relacao, cl, r.origem, r.destino, URL_DOC.get(r.objeto, ""), r.objeto, HASH_DOC.get(r.objeto, ""),
       r.nivel_confianca, "informacao_externa" if cl == "fonte_primaria" else "hipotese",
       r.justificativa, r.trecho_fonte, r.atribuicao, r.modalidade)

# Candidatas a relacao (coocorrencia na mesma frase). NAO entram no grafo.
IDT = ("PESSOA", "PERSONA_ONLINE", "GRUPO_MALWARE")
cand = [n for n in nos if n["tipo"] in IDT]
def termos(n):
    t = [n["valor"]]
    if n["tipo"] == "PESSOA": t.append(n["valor"].split()[-1])
    return t
casa = lambda f, n: any(re.search(rf"(?<!\w){re.escape(t)}(?!\w)", f) for t in termos(n))
linhas = []
for _, d in docs.iterrows():
    frases = re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", open(d.txt, encoding="utf-8").read()))
    for i, a in enumerate(cand):
        for b in cand[i + 1:]:
            if a["tipo"] == b["tipo"]:
                continue
            for f in frases:
                if casa(f, a) and casa(f, b):
                    linhas.append(dict(objeto=d.objeto, a_id=a["id_no"], a_valor=a["valor"],
                                       b_id=b["id_no"], b_valor=b["valor"], frase=f[:400]))
pd.DataFrame(linhas).to_csv(OUT / "candidatos_relacao.csv", index=False)

pd.DataFrame(nos).to_csv(OUT / "nos.csv", index=False)
pd.DataFrame(arestas).to_csv(OUT / "arestas.csv", index=False)
print(pd.DataFrame(nos).groupby("tipo").size().to_string())
print(pd.DataFrame(arestas).groupby(["classe", "nivel_confianca"]).size().to_string())
print(f"\ncandidatas a relacao (nao entram no grafo): {len(linhas)}")
