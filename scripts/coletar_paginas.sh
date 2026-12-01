#!/usr/bin/env bash
# Coleta J-02..J-07: HTML + cabeçalhos + PDF, e registra tudo no manifesto.
set -euo pipefail
cd "$(dirname "$0")/.."
source .venv/bin/activate

D=01_brutos/paginas
mkdir -p "$D"

# Localiza o Chromium
CHROME=$(command -v chromium || command -v chromium-browser || command -v google-chrome || true)
[ -z "$CHROME" ] && { echo "Chromium não encontrado"; exit 1; }

CURL_V=$(curl --version | head -1 | awk '{print $2}')
CHROME_V=$("$CHROME" --version)

# id|fonte|url
ALVOS=(
"J-02|NCA|https://www.nationalcrimeagency.gov.uk/news/nca-leads-international-investigation-targeting-worlds-most-harmful-ransomware-group"
"J-03|NCA|https://www.nationalcrimeagency.gov.uk/news/lockbit-leader-unmasked-and-sanctioned"
"J-04|DOJ|https://www.justice.gov/opa/pr/us-and-uk-disrupt-lockbit-ransomware-variant"
"J-05|US Treasury|https://home.treasury.gov/news/press-releases/jy2326"
"J-06|CISA|https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-165a"
"J-07|MITRE ATT&CK|https://attack.mitre.org/software/S1202/"
"J-08|CISA|https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-075a"
)

for item in "${ALVOS[@]}"; do
  IFS='|' read -r ID FONTE URL <<< "$item"
  echo "=== $ID  $FONTE"

  if [ -e "$D/${ID}.html" ]; then
    echo "  já coletado, pulando (para recoletar, use novo nome de arquivo)"
    continue
  fi

  # 1) HTML + cabeçalhos; guarda a URL final após redirecionamentos
  FINAL=$(curl -sSL -D "$D/${ID}_headers.txt" -o "$D/${ID}.html" \
          -w '%{url_effective}' "$URL") || { echo "  FALHA no curl: $ID"; continue; }

  # 2) PDF
  "$CHROME" --headless --disable-gpu --no-pdf-header-footer \
     --print-to-pdf="$D/${ID}.pdf" "$FINAL" >/dev/null 2>&1 \
     || echo "  AVISO: PDF não gerado para $ID"

  # 3) Registro no manifesto
  python scripts/registrar.py registrar --objeto "$ID" --fonte "$FONTE" --url "$FINAL" \
    --ferramenta curl --versao "$CURL_V" --parametros "-sSL -D" \
    --arquivo "$D/${ID}.html"
  python scripts/registrar.py registrar --objeto "$ID" --fonte "$FONTE" --url "$FINAL" \
    --ferramenta curl --versao "$CURL_V" --parametros "-sSL -D (cabecalhos)" \
    --arquivo "$D/${ID}_headers.txt"
  if [ -f "$D/${ID}.pdf" ]; then
    python scripts/registrar.py registrar --objeto "$ID" --fonte "$FONTE" --url "$FINAL" \
      --ferramenta chromium --versao "$CHROME_V" \
      --parametros "--headless --print-to-pdf --no-pdf-header-footer" \
      --arquivo "$D/${ID}.pdf"
  fi
done

echo
echo "Capturas integrais (PNG) continuam manuais: Firefox, Ctrl+Shift+S."
echo "Depois: python scripts/registrar.py verificar"
