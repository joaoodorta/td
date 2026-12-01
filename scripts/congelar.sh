#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
source .venv/bin/activate
PV="python $(python --version | awk '{print $2}'); pandas $(python -c 'import pandas; print(pandas.__version__)')"

congelar() {   # origem | objeto | script gerador
  src="$1"; obj="$2"; scr="$3"
  dst="${src%.*}_v1.${src##*.}"
  [ -e "$dst" ] && { echo "ja existe: $dst"; return; }
  cp "$src" "$dst"
  python scripts/registrar.py registrar --objeto "$obj" --fonte "derivado do projeto" --url "n/a" \
    --ferramenta "$scr" --versao "$PV" --parametros "copia congelada v1" --arquivo "$dst" \
    --obs "origem=$src; gerado por $scr"
}

congelar 04_enriquecimento/ioc_j08.csv            J-08        montar_ioc_j08.py
congelar 03_extracao/datas_classificadas.csv      "J-02..J-07" classificar_datas.py
congelar 04_enriquecimento/tecnicas_j06_j07.csv   "J-06;J-07" mitre_comparar.py
congelar 04_enriquecimento/tecnicas_nivel_pai.csv "J-06;J-07" comparar_pai.py
congelar 04_enriquecimento/camada_lockbit.json    "J-06;J-07" mitre_comparar.py
