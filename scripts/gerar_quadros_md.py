#!/usr/bin/env python3
"""Gera 03_extracao/quadros_relevantes.md com a ficha de cada quadro (lida do manifesto)."""
import sys
import pandas as pd

if len(sys.argv) != 2:
    sys.exit('uso: python scripts/gerar_quadros_md.py "2,000"   (numero exatamente como aparece no quadro de 15 s)')
NUM = sys.argv[1]
man = pd.read_csv("02_derivados/metadados/manifesto.csv", dtype=str).fillna("")
q = man[man.arquivo.str.contains("quadros/J-01_t")]
ficha = {r.arquivo.split("/")[-1]: r.id_ficha for _, r in q.iterrows()}

LINHAS = [
    (0, "Logotipo da NCA", "logotipo", "não prova a oficialidade do canal"),
    (15, f"\"LockBit attacks have targeted over {NUM} global victims, causing billions of pounds-worth of damage.\"",
     "afirmação do vídeo", "comparar com J-02 e J-04"),
    (30, "\"Today, after infiltrating the group's network, the NCA has taken control of the infrastructure that allows the LockBit service to operate, compromising their entire criminal enterprise.\"",
     "afirmação do vídeo", "\"Today\" x publicação do vídeo em 2024-02-29 (D-01; causa não determinada)"),
    (45, "\"We have obtained a vast amount of intelligence from their systems and will continue to target LockBit and their associates.\"",
     "afirmação do vídeo", ""),
    (60, "\"this activity forms part of an ongoing, concerted campaign by the international operation cronos taskforce to target and disrupt LockBit ransomware.\"",
     "afirmação do vídeo", ""),
    (75, "\"LockBit will likely attempt to regroup and rebuild their criminal enterprise\"",
     "afirmação do vídeo", "previsão da NCA"),
    (90, "Logotipo da NCA", "logotipo", "idem 0 s"),
]
faltam = [f"J-01_t{t:05d}s.png" for t, *_ in LINHAS if f"J-01_t{t:05d}s.png" not in ficha]
if faltam:
    sys.exit(f"quadros sem ficha no manifesto: {faltam}")

L = ["# Quadros relevantes de J-01 (vídeo do canal \"National Crime Agency\")", "",
     "Amostragem: um quadro a cada 15 s (pode haver texto entre os quadros). Texto transcrito da tela, conferido por OCR (`ocr_J-01.txt`).",
     "Tudo é o que o vídeo da NCA afirma; este trabalho não verificou os fatos. Identificação de pessoas: nenhuma.", "",
     "| t | Quadro | Ficha | Conteúdo | Tipo | Observação |", "|---|---|---|---|---|---|"]
for t, cont, tipo, obs in LINHAS:
    nome = f"J-01_t{t:05d}s.png"
    L.append(f"| {t} s | {nome} | {ficha[nome]} | {cont} | {tipo} | {obs} |")
open("03_extracao/quadros_relevantes.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
print("gerado: 03_extracao/quadros_relevantes.md")
