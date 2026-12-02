#!/usr/bin/env python3
"""Pacote STIX 2.1 a partir de tabelas publicas preservadas. Sem dado pessoal, sem indicadores sinteticos."""
import argparse, re, sys, uuid
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd
import stix2

ap = argparse.ArgumentParser()
ap.add_argument("--rascunho", action="store_true")
a = ap.parse_args()
CUR = Path("03_extracao/entidades.csv").exists()
if not CUR and not a.rascunho:
    sys.exit("entidades.csv (curadoria humana) nao existe. Use --rascunho para gerar um pacote marcado como RASCUNHO.")

NS = uuid.UUID("12345678-1234-5678-1234-567812345678")
NOW = datetime.now(timezone.utc)
man = pd.read_csv("02_derivados/metadados/manifesto.csv", dtype=str).fillna("")

def sref(nome, arquivo):
    r = man[man.arquivo == arquivo]
    if r.empty:
        sys.exit(f"arquivo nao esta no manifesto: {arquivo}")
    r = r.iloc[0]
    return {"source_name": nome, "url": r.url, "hashes": {"SHA-256": r.sha256},
            "description": f"pagina preservada em {arquivo} (ficha {r.id_ficha}; coleta {r.data_utc})"}

S06 = sref("CISA AA23-165A (J-06)", "01_brutos/paginas/J-06.html")
S07 = sref("MITRE ATT&CK S1202 (J-07)", "01_brutos/paginas/J-07.html")
S08 = sref("CISA AA23-075A (J-08)", "01_brutos/paginas/J-08.html")
S03 = sref("NCA, LockBit leader unmasked and sanctioned (J-03)", "01_brutos/paginas/J-03.pdf")
S05 = sref("US Treasury, press release jy2326 (J-05)", "01_brutos/paginas/J-05.html")
TLP = stix2.TLP_WHITE
com = dict(created=NOW, modified=NOW, object_marking_refs=[TLP])

ident = stix2.Identity(id=f"identity--{uuid.uuid5(NS, 'projeto')}",
                       name="Cronos Brasil (Trabalho de Diplomacao, PUC Minas)",
                       identity_class="organization", created=NOW, modified=NOW)
com["created_by_ref"] = ident.id

mal3 = stix2.Malware(id=f"malware--{uuid.uuid5(NS, 'LockBit 3.0')}", name="LockBit 3.0", is_family=True,
                     aliases=["LockBit Black"], malware_types=["ransomware"],
                     description="Familia descrita em J-08 (CISA/FBI/MS-ISAC) e J-07 (MITRE S1202). Alias 'LockBit Black' conforme J-08.",
                     external_references=[S08, S07], **com)
mal = stix2.Malware(id=f"malware--{uuid.uuid5(NS, 'LockBit')}", name="LockBit", is_family=True,
                    malware_types=["ransomware"],
                    description="Familia/grupo descrito em J-06 (CISA AA23-165A). Tecnicas ligadas a este objeto sao as dos afiliados, conforme J-06.",
                    external_references=[S06], **com)
var = stix2.Relationship(id=f"relationship--{uuid.uuid5(NS, 'v3-var-l')}", relationship_type="variant-of",
                         source_ref=mal3.id, target_ref=mal.id,
                         description="J-08 descreve o LockBit 3.0 como continuacao de versoes anteriores (afirmacao da fonte).",
                         external_references=[S08], **com)

# Persona online (pseudonimo), sem o nome real: a ligacao persona -> pessoa fica so no grafo
# (05_grafo/relacoes_declaradas.csv), fora deste pacote TLP:WHITE.
ta = stix2.ThreatActor(id=f"threat-actor--{uuid.uuid5(NS, '[PERSONA-01]')}", name="[PERSONA-01]",
                       threat_actor_types=["crime-syndicate"], roles=["director"],
                       description="Persona online descrita em J-06 como lider do LockBit ('LockBit's lead who goes by the persona'). "
                                   "J-03 (NCA) e J-05 (OFAC) atribuem a persona a uma pessoa nomeada; essa atribuicao e afirmacao das fontes, "
                                   "nao verificacao propria, e o nome nao consta deste pacote.",
                       external_references=[S06, S03, S05], **com)
ta_rel = stix2.Relationship(id=f"relationship--{uuid.uuid5(NS, '[PERSONA-01]-uses-LockBit')}", relationship_type="uses",
                            source_ref=ta.id, target_ref=mal.id,
                            description="J-06 descreve [PERSONA-01] como a persona do lider do LockBit (afirmacao da fonte).",
                            external_references=[S06], **com)

ID = re.compile(r"T\d{4}(\.\d{3})?$")
t = pd.read_csv("04_enriquecimento/tecnicas_j06_j07.csv", dtype=str).fillna("")
t = t[t.tecnica.map(lambda x: bool(ID.match(x)))]
url_t = lambda tid: "https://attack.mitre.org/techniques/" + tid.replace(".", "/") + "/"
aps, rels = {}, []
for _, r in t.iterrows():
    tid = r.tecnica
    if tid not in aps:
        aps[tid] = stix2.AttackPattern(
            id=f"attack-pattern--{uuid.uuid5(NS, tid)}", name=tid,
            description="Nome da tecnica nao resolvido neste pacote; consulte o ATT&CK (versoes das fontes: 13.1 em J-06, 20.1 em J-07).",
            external_references=[{"source_name": "mitre-attack", "external_id": tid, "url": url_t(tid)}], **com)
    if r.em_J07 == "True":
        rels.append(stix2.Relationship(id=f"relationship--{uuid.uuid5(NS, 'S1202-' + tid)}", relationship_type="uses",
                    source_ref=mal3.id, target_ref=aps[tid].id,
                    description="Tecnica citada na pagina S1202 do MITRE (ATT&CK v20.1). Mapeamento do MITRE, nao observacao propria.",
                    external_references=[S07], **com))
    if r.em_J06 == "True":
        rels.append(stix2.Relationship(id=f"relationship--{uuid.uuid5(NS, 'J06-' + tid)}", relationship_type="uses",
                    source_ref=mal.id, target_ref=aps[tid].id,
                    description="Tecnica citada em J-06 como usada por afiliados (ATT&CK v13.1). Mapeamento da fonte, nao observacao propria.",
                    external_references=[S06], **com))

obs = [ident, mal3, mal, var, ta, ta_rel] + list(aps.values()) + rels
nome_rel = "Cronos Brasil: LockBit em fontes publicas" + ("" if CUR else " (RASCUNHO, SEM CURADORIA HUMANA)")
rep = stix2.Report(id=f"report--{uuid.uuid5(NS, 'relatorio')}", name=nome_rel, published=NOW, report_types=["threat-report"],
                   description="Pacote derivado de tabelas publicas preservadas. Nao contem indicadores de comprometimento, dados do caso hipotetico nem dados pessoais. Tecnicas = mapeamento das fontes, nao observacao propria.",
                   object_refs=[o.id for o in obs if o.id != ident.id], **com)
bundle = stix2.Bundle(objects=[TLP, ident] + obs[1:] + [rep])
txt = bundle.serialize(pretty=True)
stix2.parse(txt, allow_custom=False, version="2.1")          # confere que o pacote e valido

prob = [n for n in ("[PESSOA-01]", "[PESSOA-01]", "[PESSOA-01]") if n in txt.lower()]
if prob:
    sys.exit(f"VAZAMENTO de dado pessoal no pacote: {prob}")
if re.search(r"SINTETICO|\bS-0\d\b", txt):
    sys.exit("indicador sintetico do caso apareceu no pacote")

out = Path("07_produtos/stix"); out.mkdir(parents=True, exist_ok=True)
dst = out / ("cronos_lockbit_v1.json" if CUR else "cronos_lockbit_rascunho.json")
dst.write_text(txt, encoding="utf-8")
print(f"{dst}: {len(obs) + 2} objetos | {len(aps)} attack-patterns | 1 threat-actor | {len(rels) + 1} relacoes uses | 0 indicators")

p = Path("04_enriquecimento/ioc_j08.csv")
if p.exists():
    ioc = pd.read_csv(p, dtype=str).fillna("")
    def motivo(r):
        if r.categoria in ("FERRAMENTA_CITADA", "SERVICO_CITADO", "SERVICO_WINDOWS"):
            return "ferramenta, servico ou nome citado (nao e indicador)"
        if re.search(r"[<>*]", r.valor):
            return "modelo com marcador (<...> ou *): nao casavel por maquina"
        if r.discriminante_proposto == "baixo":
            return "artefato generico (discriminante baixo)"
        return "sem padrao STIX automatizavel; avaliar manualmente"
    ioc["motivo_exclusao"] = ioc.apply(motivo, axis=1)
    print("\nIOCs de J-08 fora do pacote, por motivo:")
    print(ioc.groupby("motivo_exclusao").size().to_string())
