## Registro de coleta (30/11/2026)
- F-0001, F-0002 (J-02 html/headers): HTTP 403 do curl. Invalidos como fonte.
- F-0004, F-0005 (J-03 html/headers): HTTP 403 do curl. Invalidos como fonte.
- F-0007 (J-04 html): pagina-casca (titulo vazio, 2,4 KB). Avaliar apos conferir PDF.
- Cópias validas: PDFs (se confirmados) e recoleta via Firefox.

(.venv) vboxuser@TD:~/cronos_brasil$ python3 - <<'EOF'
import json
from datetime import datetime, timezone
d = json.load(open("01_brutos/video/J-01.info.json"))
for k in ["id","title","channel","uploader","upload_date","duration","view_count","like_count"]:
    print(k, "=", d.get(k))
print("coleta_utc =", datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")) 
EOF
id = qxsQ73uFFZc
title = The NCA announces the disruption of LockBit
channel = National Crime Agency
uploader = National Crime Agency
upload_date = 20240229
duration = 90
view_count = 895
like_count = 2
coleta_utc = 2026-12-01T02:42:43Z

## Imagem J-03_img01.jpg
- Identidade da pessoa na foto: segundo a legenda da NCA em J-03 ("Khoroshev (pictured)").
  Não verificada de forma independente. Nenhuma comparação facial foi feita.
- Descrição visual (analista, a confirmar olhando o arquivo): [o que você vê, sem identificar ninguém].
- Metadados (ExifTool):
ExifTool Version Number         : 13.25
File Name                       : J-03_img01.jpg
Directory                       : .
File Size                       : 78 kB
File Modification Date/Time     : 2026:12:01 09:28:06-03:00
File Access Date/Time           : 2026:12:01 09:30:25-03:00
File Inode Change Date/Time     : 2026:12:01 09:28:06-03:00
File Permissions                : -r--r--r--
File Type                       : JPEG
File Type Extension             : jpg
MIME Type                       : image/jpeg
JFIF Version                    : 1.01
Resolution Unit                 : inches
X Resolution                    : 96
Y Resolution                    : 96
Image Width                     : 843
Image Height                    : 1156
Encoding Process                : Baseline DCT, Huffman coding
Bits Per Sample                 : 8
Color Components                : 3
Y Cb Cr Sub Sampling            : YCbCr4:2:0 (2 2)
Image Size                      : 843x1156
Megapixels                      : 0.975

