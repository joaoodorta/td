#!/usr/bin/env python3
import json
from pathlib import Path
import pandas as pd

man = pd.read_csv("02_derivados/metadados/manifesto.csv", dtype=str)
nos = pd.read_csv("05_grafo/nos.csv", dtype=str).fillna("")
val = dict(zip(nos.id_no, nos.valor))
fichas = lambda objs: ";".join(sorted(set(man[man.objeto.isin(objs)].id_ficha)))
rows = []
def add(pi, afirmacao, tinfo, objs, niv, indep, lim):
    rows.append(dict(pi=pi, afirmacao=afirmacao, tipo_informacao=tinfo, objetos=";".join(objs),
                     fichas_manifesto=fichas(objs), nivel_confianca=niv, independencia=indep,
                     limitacoes=lim, status_revisao="proposta (revisar)"))

# PI-01: preservacao
alvo = [f"J-0{i}" for i in range(1, 9)]; pres = [o for o in alvo if o in set(man.objeto)]
falt = [o for o in alvo if o not in pres]
add("PI-01", f"{len(pres)} de 8 objetos preservados e verificaveis por hash SHA-256; ausentes: {', '.join(falt) or 'nenhum'}",
    "fato_observado", pres, "Confirmado", "n/a",
    "HTML do curl de J-02/J-03 (HTTP 403) e J-04 (pagina-casca) sao invalidos; o texto desses objetos veio do PDF")

# PI-02: papeis das fontes
add("PI-02", "Fontes classificadas por papel (primaria, republicacao, interpretacao); J-07 e interpretacao do MITRE sobre relatos de terceiros",
    "inferencia", ["J-01", "J-02", "J-03", "J-04", "J-05", "J-06", "J-07", "J-08"], "Provavel",
    "J-04, J-05, J-06 e J-08 sao do governo dos EUA e nao sao independentes entre si; J-02 e J-03 sao da NCA (Reino Unido)",
    "classificacao do analista, a confirmar por releitura de cada fonte (ver 00_plano/classificacao_fontes.md)")

# PI-04: video
inf = json.load(open("01_brutos/video/J-01.info.json")); up = inf.get("upload_date", "")
ver = inf.get("channel_is_verified")
add("PI-04", f"Video J-01 publicado em {up[:4]}-{up[4:6]}-{up[6:]} no canal '{inf.get('channel')}' (id {inf.get('id')}); "
    f"a publicacao de J-02 e J-04 e de 2024-02-20 (divergencia D-01, causa nao determinada); canal verificado segundo o YouTube: {ver if ver is not None else 'nao informado'}",
    "fato_observado", ["J-01"], "Confirmado", "n/a",
    "a data e metadado da plataforma; a oficialidade do canal ainda depende do vinculo com o site da NCA (ate la: Provavel)")
BR = Path("02_derivados/metadados/busca_reversa.csv").exists() and len(Path("02_derivados/metadados/busca_reversa.csv").read_text().strip().splitlines()) > 1
imgs = list(Path("01_brutos/imagens").glob("*")) if Path("01_brutos/imagens").exists() else []
add("PI-04", f"Proveniencia das imagens oficiais: {'coletadas, analise a revisar' if imgs else 'nao coletadas; nenhuma imagem analisada'}",
    "fato_observado", ["J-03", "J-05"], "Confirmado" if (imgs and BR) else "Inconclusivo", "n/a",
    "busca reversa e ExifTool: ausencia de metadados e achado; resultado de busca reversa nao prova autoria")

# PI-03: J-06 x J-07 (nivel tecnica-mae)
p = pd.read_csv("04_enriquecimento/tecnicas_nivel_pai.csv", dtype=str)
a, b = (p.em_J06 == "True"), (p.em_J07 == "True")
add("PI-03", f"No nivel de tecnica-mae, J-06 e J-07 listam {int((a & b).sum())} IDs em comum; {int((a & ~b).sum())} so em J-06; {int((~a & b).sum())} so em J-07",
    "fato_observado", ["J-06", "J-07"], "Confirmado", "J-06 e J-07 sao fontes distintas (CISA e MITRE)",
    "versoes do ATT&CK diferentes (13.1 e 20.1) e escopos diferentes (afiliados x software); mede convergencia de IDs, nao de comportamento")

# PI-03: indicadores do caso
c = pd.read_csv("06_validacao/convergencia_indicadores.csv", dtype=str)
n_pos, n_inc = int((c.nivel_confianca == "Possivel").sum()), int((c.nivel_confianca == "Inconclusivo").sum())
add("PI-03", f"Dos {len(c)} indicadores do caso, {n_pos} coincidem com valores das fontes publicas (Possivel) e {n_inc} nao constam nelas (Inconclusivo)",
    "correlacao", ["J-06", "J-07", "J-08"], "Possivel", "n/a",
    "indicadores do caso sao SINTETICOS; tecnicas genericas (ex.: criptografia para impacto) sao comuns a quase todo ransomware; a coincidencia nao prova autoria")

# PI-05: hipoteses
add("PI-05", "H1 (converge com o LockBit real), H2 (imitacao/reuso de marca) e H3 (falsa atribuicao) permanecem sem evidencia independente suficiente para sustentar ou excluir qualquer uma",
    "hipotese", ["J-02", "J-03", "J-04", "J-05", "J-06", "J-07", "J-08"], "Inconclusivo", "n/a",
    "nao atribuir por logotipo, nota de resgate, extensao de arquivo ou pseudonimo (secao 4 do documento)")

# Relacoes declaradas (fonte primaria)
R = Path("05_grafo/relacoes_declaradas.csv")
if R.exists():
    for _, r in pd.read_csv(R, dtype=str).fillna("").iterrows():
        if r.origem == "EXEMPLO-APAGAR":
            continue
        add("PI-05", f"{r.atribuicao}: '{val.get(r.origem, r.origem)}' {r.relacao} '{val.get(r.destino, r.destino)}' (modalidade: {r.modalidade})",
            "informacao_externa", [r.objeto], r.nivel_confianca, "uma fonte por linha; nao fundir fontes",
            "a fonte afirma; nao e conclusao propria; acusacao e sancao nao sao prova de culpa. Trecho: " + r.trecho_fonte)

# Divergencias
D = Path("05_grafo/divergencias.csv")
if D.exists():
    for _, r in pd.read_csv(D, dtype=str).fillna("").iterrows():
        add("PI-04" if r.id == "D-01" else "PI-03",
            f"{r.id}: {r.tema}: {r.fonte_a} = {r.valor_a} x {r.fonte_b} = {r.valor_b}",
            "fato_observado", [], "Confirmado", "n/a", f"a divergencia e observada; a causa e inconclusiva. Tratamento: {r.tratamento}")

df = pd.DataFrame(rows); df.insert(0, "id_achado", [f"M-{i + 1:04d}" for i in range(len(df))])
df.to_csv("06_validacao/matriz_evidencias.csv", index=False)
print(df.groupby(["nivel_confianca", "tipo_informacao"]).size().to_string())
print(f"\n{len(df)} achados (todos 'proposta (revisar)')")
