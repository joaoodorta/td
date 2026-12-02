#!/usr/bin/env python3
"""Rascunho do relatorio tecnico-pericial gerado dos arquivos do projeto. Tudo e proposta ate revisao humana."""
import subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd

R = lambda p: pd.read_csv(p, dtype=str).fillna("")
man = R("02_derivados/metadados/manifesto.csv")
mat = R("06_validacao/matriz_evidencias.csv")
lac = R("06_validacao/lacunas_diligencias.csv")
div = R("05_grafo/divergencias.csv") if Path("05_grafo/divergencias.csv").exists() else pd.DataFrame()
agora = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
sh = lambda *c: subprocess.run(list(c), capture_output=True, text=True)
commit = sh("git", "rev-parse", "--short", "HEAD").stdout.strip() or "n/d"
pend = [l[len("PENDENTE "):].strip() for l in sh(sys.executable, "scripts/preflight.py").stdout.splitlines() if l.startswith("PENDENTE")]
ver = sh(sys.executable, "scripts/registrar.py", "verificar").stdout.splitlines()
n_ok, n_mal = sum(l.startswith("OK") for l in ver), sum(not l.startswith("OK") for l in ver if l.strip())

def tab(cab, linhas):
    e = lambda s: str(s).replace("|", "\\|").replace("\n", " ")
    return "\n".join(["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)] +
                     ["| " + " | ".join(e(x) for x in l) + " |" for l in linhas])

L = []; A = L.append
A("# Relatório técnico-pericial: Operação “Cronos Brasil” (RASCUNHO)")
A(f"\nGerado em {agora} UTC; repositório no commit `{commit}`. **Rascunho: todo conteúdo é proposta até revisão humana.**")
A("\nO caso brasileiro é **hipotético** e os indicadores do caso são **sintéticos**. Os objetos institucionais são reais e públicos.")
A("\n## 1. Finalidade")
A("Verificar se os objetos do caso convergem com informações públicas sobre o LockBit ou representam imitação, reutilização de marca ou falsa atribuição, mantendo separadas informação pública, correlação técnica e conclusão pericial.")
A("\n## 2. Questões de inteligência")
for k, t in enumerate(["Objetos, entidades, pseudônimos, organizações, localidades, técnicas e eventos presentes nas fontes",
                       "Papel de cada fonte: primária, republicação ou interpretação",
                       "Convergência dos indicadores com os advisories e com o MITRE ATT&CK",
                       "Proveniência e contexto temporal das imagens e do vídeo",
                       "Conclusões inconclusivas e diligências formais necessárias",
                       "Representação de relações e confiança sem sugerir autoria por proximidade"], 1):
    A(f"- PI-0{k}. {t}")
A("\n## 3. Material examinado")
obj = man[man.objeto.isin([f"J-0{i}" for i in range(1, 9)])]
A(tab(["Objeto", "Fonte", "URL", "Arquivos", "Primeira coleta (UTC)"],
      [[o, g.fonte.iloc[0], g.url.iloc[0], len(g), g.data_utc.min()] for o, g in obj.groupby("objeto")]))
A(f"\nIntegridade na geração: {n_ok} arquivo(s) OK; {n_mal} fora de OK. Fichas de aquisição em `07_produtos/fichas/`.")
A("\n## 4. Metodologia e ferramentas")
A(tab(["Ferramenta", "Versão"], sorted(set(zip(man.ferramenta, man.versao)))))
A("\nProcedimentos: POP-01 e POP-02 (`07_produtos/`). Escala de confiança: Confirmado, Provável, Possível, Inconclusivo e Refutado.")
A("\n## 5. Achados")
for pi, g in mat.groupby("pi"):
    A(f"\n### {pi}")
    A(tab(["ID", "Afirmação", "Tipo", "Nível", "Independência", "Limitações", "Revisão"],
          g[["id_achado", "afirmacao", "tipo_informacao", "nivel_confianca", "independencia", "limitacoes", "status_revisao"]].values.tolist()))
A("\n## 6. Divergências observadas")
A(tab(["ID", "Tema", "Fonte A", "Valor A", "Fonte B", "Valor B", "Tratamento"],
      div[["id", "tema", "fonte_a", "valor_a", "fonte_b", "valor_b", "tratamento"]].values.tolist()) if len(div) else "Nenhuma registrada.")
A("\n## 7. Limitações e pendências")
for p in pend:
    A(f"- Pendente: {p}")
A("- Indicadores do caso sintéticos; técnicas genéricas são comuns a quase todo ransomware.")
A("- Versões do ATT&CK diferentes entre as fontes (12, 13.1 e 20.1) e escopos diferentes.")
A("- J-04, J-05, J-06 e J-08 vêm do governo dos EUA e não são independentes entre si.")
A("\n## 8. Lacunas e diligências formais")
A(tab(["ID", "PI", "Lacuna", "Diligência proposta", "Base", "Responsável"],
      lac[["id", "pi", "lacuna", "diligencia_proposta", "base_metodologica_ou_normativa", "responsavel_sugerido"]].values.tolist()))
A("\n## 9. Conclusão (modelo)")
H = mat[mat.afirmacao.str.startswith("H1")]
if len(H) and (H.nivel_confianca == "Inconclusivo").all():
    A("Com base exclusivamente nos elementos preservados, **não é possível afirmar nem excluir** que o caso converge com o LockBit real (H1), é imitação ou reutilização de marca (H2) ou é falsa atribuição (H3). Nenhum indicador isolado, logotipo, nota de resgate, extensão de arquivo ou pseudônimo sustenta atribuição. A correlação técnica registrada alcança no máximo o nível Possível.")
else:
    A("[REDIGIR: o nível das hipóteses mudou na matriz; a conclusão exige texto próprio e fundamentado.]")
A("\n## 10. Ressalvas")
A("- Acusações, alegações e sanções não são declaração de culpa; as ressalvas das fontes foram preservadas.")
A("- Identidades vêm de fonte oficial, sem comparação facial.")
A("- Metadados podem ser removidos ou alterados; a ausência não prova adulteração.")
A("- Resultado de busca reversa não prova autoria nem autenticidade.")
A("- Este rascunho cita pessoa nomeada pelas fontes: mantê-lo privado até a decisão sobre dados pessoais (LGPD; L-10).")
A("\n## 11. Anexos")
A("`02_derivados/metadados/manifesto.csv`; `07_produtos/fichas/`; `05_grafo/` (nós, arestas, grafo, linha do tempo); `06_validacao/`; `scripts/`.")
Path("07_produtos/relatorio_pericial_rascunho.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print(f"relatório gerado; {len(pend)} pendência(s) listada(s) como limitação; integridade: {n_ok} OK, {n_mal} fora de OK")
