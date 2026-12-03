# Cronos Brasil (TD)
Preservação, extração e fusão de fontes abertas sobre o ecossistema LockBit (caso hipotético).

- `02_derivados/metadados/manifesto.csv`: ficha de aquisição (URL, UTC, ferramenta, versão, SHA-256).
- `01_brutos/video/J-01.mp4` NÃO está no repositório (tamanho e direitos). Para conferir,
  compare seu SHA-256 com o manifesto: `python scripts/registrar.py verificar` (reportará AUSENTE se o arquivo não existir localmente).
- Indicadores do caso são SINTÉTICOS (origem_do_dado=SINTETICO). Nenhum dado real de vítima.
- Ambiente: `python3 -m venv .venv && pip install -r logs/requirements.txt`

## Pacote de entrega (banca)
Versão de entrega: tag `td-entrega-v1`. Localização dos artefatos (Tabela 6.2 do artigo):
- POPs: `07_produtos/POP_01_preservacao_correlacao.md`, `07_produtos/POP_02_validacao_perfis_imagens_videos.md`; guia: `07_produtos/GUIA_OPERACIONAL_FUSAO.md`
- Scripts: `scripts/` (fluxo completo: `bash scripts/refazer_tudo.sh`, cerca de 9 s de reprocessamento automatizado; não inclui coleta nem revisão humana)
- Custódia: `02_derivados/metadados/manifesto.csv` e `errata_manifesto.md`; fichas em `07_produtos/fichas/`
- Entidades revisadas: `03_extracao/entidades.csv`; grafo e linha do tempo: `05_grafo/`; matriz e lacunas: `06_validacao/`
- Rascunho do relatório (gerado pelos scripts): `07_produtos/relatorio_pericial_rascunho.md`; STIX 2.1: `07_produtos/stix/cronos_lockbit_v1.json`; corpus sanitizado: `07_produtos/corpus_sanitizado/`
- Artigo: `shortPaperPreliminar_v4.docx` / `.pdf` (10 páginas; versão completa anterior: `shortPaperPreliminar_v3`); roteiro de rastreamento de aresta para a defesa: `07_produtos/roteiro_defesa_aresta.md`
- Fora do repositório (tamanho): `01_brutos/video/J-01.mp4` e `01_brutos/attack/*.json`; conferir nova cópia pelo hash no manifesto.
