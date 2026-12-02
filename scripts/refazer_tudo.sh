#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
source .venv/bin/activate
python scripts/registrar.py verificar | grep -v '^OK' && { echo "manifesto com problema"; exit 1; } || true
python scripts/construir_grafo.py
python scripts/validar_grafo.py
python scripts/render_grafo.py
python scripts/linha_tempo.py
python scripts/gerar_matriz.py
python scripts/gerar_fichas.py
python scripts/gerar_relatorio.py
if [ -f 03_extracao/entidades.csv ]; then python scripts/gerar_stix.py; else python scripts/gerar_stix.py --rascunho; fi
python scripts/sanitizar_corpus.py
python scripts/preflight.py || true
