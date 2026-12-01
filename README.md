# Cronos Brasil (TD)
Preservação, extração e fusão de fontes abertas sobre o ecossistema LockBit (caso hipotético).

- `02_derivados/metadados/manifesto.csv`: ficha de aquisição (URL, UTC, ferramenta, versão, SHA-256).
- `01_brutos/video/J-01.mp4` NÃO está no repositório (tamanho e direitos). Para conferir,
  compare seu SHA-256 com o manifesto: `python scripts/registrar.py verificar` (reportará AUSENTE se o arquivo não existir localmente).
- Indicadores do caso são SINTÉTICOS (origem_do_dado=SINTETICO). Nenhum dado real de vítima.
- Ambiente: `python3 -m venv .venv && pip install -r logs/requirements.txt`
