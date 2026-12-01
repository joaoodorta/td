#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
source .venv/bin/activate

V=01_brutos/video/J-01.mp4
Q=02_derivados/quadros
M=02_derivados/metadados
INTERVALO=${1:-15}
URL="https://www.youtube.com/watch?v=qxsQ73uFFZc"

[ -f "$V" ] || { echo "Vídeo não encontrado: $V"; exit 1; }
mkdir -p "$Q" "$M"

FFV=$(ffmpeg -version | head -1 | awk '{print $3}')
HV=$(sha256sum "$V" | awk '{print $1}')

# Informações do contêiner
if [ ! -e "$M/J-01_ffprobe.json" ]; then
  ffprobe -v quiet -print_format json -show_format -show_streams "$V" > "$M/J-01_ffprobe.json"
  python scripts/registrar.py registrar --objeto J-01 --fonte "NCA (YouTube)" --url "$URL" \
    --ferramenta ffprobe --versao "$FFV" --parametros "-show_format -show_streams -print_format json" \
    --arquivo "$M/J-01_ffprobe.json" --obs "origem=J-01.mp4 sha256=$HV"
fi

DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V" | cut -d. -f1)
echo "Duração: ${DUR}s | intervalo: ${INTERVALO}s"

for ((t=0; t<=DUR; t+=INTERVALO)); do
  out=$(printf "%s/J-01_t%05ds.png" "$Q" "$t")
  [ -e "$out" ] && continue
  ffmpeg -v error -ss "$t" -i "$V" -frames:v 1 "$out"
  python scripts/registrar.py registrar --objeto J-01 --fonte "NCA (YouTube)" --url "$URL" \
    --ferramenta ffmpeg --versao "$FFV" --parametros "-ss $t -frames:v 1" \
    --arquivo "$out" --obs "timestamp do video=${t}s; origem=J-01.mp4 sha256=$HV"
done
echo "Pronto."
