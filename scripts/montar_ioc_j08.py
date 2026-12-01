#!/usr/bin/env python3
"""Monta e verifica os IOCs de J-08 (AA23-075A). IDs I-xxxx; nao toca nos E-xxxx."""
import csv, re
from datetime import datetime, timezone
import pandas as pd

TXT = open("03_extracao/texto/J-08.txt", encoding="utf-8").read()
URL = "https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-075a"
sem_esp = lambda s: re.sub(r"\s+", "", s)
ALVO = sem_esp(TXT)

man = {r["arquivo"]: r for r in csv.DictReader(open("02_derivados/metadados/manifesto.csv", encoding="utf-8"))}
HASH_ORIGEM = man["01_brutos/paginas/J-08.html"]["sha256"]

GEN = "artefato/comando nativo do Windows, comum a outros ataques e a administracao legitima (proposta; justificar com a fonte)"
ESP = "padrao associado pela fonte a esta familia; exclusividade NAO verificada (proposta)"

L = []
def add(cat, valor, detalhe="", tec="", disc="baixo", just=GEN):
    L.append(dict(categoria=cat, valor=valor, detalhe=detalhe, tecnica_na_fonte=tec,
                  discriminante_proposto=disc, justificativa_disc=just))

# Parametros de linha de comando (tabela da fonte)
for v, d in [("-del", "Self-delete."), ("-gdel", "Remove LockBit 3.0 group policy changes."),
             ("-gspd", "Spread laterally via group policy."),
             ("-pass (32 character value)", "(Required) Password used to launch LockBit 3.0."),
             ("-path (File or path)", "Only encrypts provided file or folder."),
             ("-psex", "Spread laterally via admin shares."), ("-safe", "Reboot host into Safe Mode."),
             ("-wall", "Sets LockBit 3.0 Wallpaper and prints out LockBit 3.0 ransom note.")]:
    add("PARAMETRO_CLI", v, d, disc="medio", just=ESP)

add("MUTEX", r"Global\<MD4 hash of machine GUID>", "mutex criado para evitar mais de uma instancia", disc="medio", just=ESP)
add("PROCESSO", r"C:\Windows\System32\dllhost.exe", "criado com alta integridade na elevacao de UAC via interface COM",
    just="processo legitimo do Windows")
add("COM_GUID", "3E5FC7F9-9A51-4367-9063-A120244FBEC7",
    "GUID da interface COM de elevacao; a fonte o escreve com 11 caracteres no ultimo grupo em um trecho e com 12 no exemplo",
    disc="a_avaliar", just="a avaliar com fonte independente")
add("WMI", "select * from Win32_ShadowCopy", "consulta de copias de sombra", "T1485;T1490 (frase conjunta da fonte: logs, lixeira e shadow copies)")
add("WMI", "Win32_ShadowCopy.ID", "obtem o ID da copia de sombra")
add("WMI", "DeleteInstance", "exclui as copias de sombra")

# Artefatos de registro (valor = chave; detalhe = valor/dado conforme a fonte)
add("REGISTRO", r"HKCR\.<Malware Extension>", "(Default) = <Malware Extension>", disc="medio", just=ESP)
add("REGISTRO", r"HKCR\<Malware Extension>\DefaultIcon", r"(Default) = C:\ProgramData\<Malware Extension>.ico", disc="medio", just=ESP)
add("ARQUIVO", r"C:\ProgramData\<Malware Extension>.ico", "icone da marca", disc="medio", just=ESP)
add("REGISTRO", r"HKCU\Control Panel\Desktop\WallPaper", r"(Default) = C:\ProgramData\<Malware Extension>.bmp", disc="medio", just=ESP)
add("ARQUIVO", r"C:\ProgramData\<Malware Extension>.bmp", "papel de parede da marca", disc="medio", just=ESP)
add("REGISTRO", r"SOFTWARE\Policies\Microsoft\Windows\OOBE", "DisablePrivacyExperience = 0")
add("REGISTRO", r"SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon",
    "AutoAdminLogon=1; DefaultUserName; DefaultDomainName; DefaultPassword", "T1547 (corpo do texto da fonte)")
add("REGISTRO", r"HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\WINEVT\Channels\*", "Enabled = 0")
add("REGISTRO", "AO:BAG:SYD:(A;;0x1;;;SY)(A;;0x5;;;BA)(A;;0x1;;;LA)", "ChannelAccess (desativa/limpa logs de eventos)")

# Locais de gravacao
add("CAMINHO", r"ADMIN$\Temp\<LockBit3.0 Filename>.exe", "", disc="medio", just=ESP)
add("CAMINHO", r"%SystemRoot%\Temp\<LockBit3.0 Filename>.exe", "", disc="medio", just=ESP)
add("CAMINHO", r"\<Domain Name>\sysvol\<Domain Name>\scripts\<Lockbit 3.0 Filename>.exe", "controlador de dominio", disc="medio", just=ESP)

# Safe Mode
add("COMANDO", "bcdedit /set {current} safeboot network", "Vista e posteriores")
add("COMANDO", "bootcfg /raw /a /safeboot:network /id 1", "pre-Vista")
add("COMANDO", "bcdedit /deletevalue {current} safeboot", "desfaz o Safe Mode (Vista e posteriores)")
add("COMANDO", "bootcfg /raw /fastdetect /id 1", "desfaz o Safe Mode (pre-Vista)")

# Nota de resgate
add("NOTA_RESGATE", "<Ransomware ID>.README.txt", "nome do arquivo da nota, segundo a fonte", disc="medio", just=ESP)

# Ferramentas e servicos citados (nao sao indicadores de bloqueio)
add("FERRAMENTA_CITADA", "Stealbit", "ferramenta propria de exfiltracao, usada antes com LockBit 2.0, segundo a fonte",
    disc="medio", just=ESP)
for v in ["rclone", "MEGA"]:
    add("FERRAMENTA_CITADA", v, "exfiltracao antes da criptografia, segundo a fonte",
        just="a fonte diz que rclone e muitos servicos publicos de compartilhamento tem uso primariamente legitimo")
for v in ["premiumize[.]com", "anonfiles[.]com", "sendspace[.]com", "fex[.]net", "transfer[.]sh", "send.exploit[.]in"]:
    add("SERVICO_CITADO", v, "compartilhamento anonimo de arquivos usado para exfiltracao (Tabela 1)",
        just="citado pela fonte; natureza (legitima ou nao) nao avaliada aqui; nao acessar")
# Group Policy Artifacts (J-08)
for v in ["NetworkShares.xml", "Services.xml"]:
    add("ARQUIVO", v, "XML de Group Policy identificado apos infeccao, segundo a fonte",
        just="parecem nomes padrao de preferencias de Group Policy; conferir na documentacao da Microsoft (proposta)")
for sv in sorted(set(re.findall(r'serviceName="([^"]+)"', TXT))):
    add("SERVICO_WINDOWS", sv, "parado e desabilitado via Services.xml em hosts AD, segundo a fonte",
        just="nome de servico legitimo; a fonte lista a acao sobre o conjunto, nao o nome isolado (proposta)")


# Tabela 2 (J-08): ferramentas freeware/open source reutilizadas por afiliados; ID conforme a propria tabela
T2 = [("Chocolatey", "T1072"), ("FileZilla", "T1071.002"), ("Impacket", "S0357"),
      ("MEGA Ltd MegaSync", "T1567.002"), ("Microsoft Sysinternals ProcDump", "T1003.001"),
      ("Microsoft Sysinternals PsExec", "S0029"), ("Mimikatz", "S0002"), ("Ngrok", "S0508"),
      ("PuTTY Link (Plink)", "T1572"), ("Rclone", "S1040"), ("SoftPerfect Network Scanner", "T1046"),
      ("Splashtop", "T1021.001"), ("WinSCP", "T1048")]
for nome, idt in T2:
    add("FERRAMENTA_CITADA", nome, "Tabela 2 da fonte: ferramenta legitima reutilizada por afiliados",
        tec=idt, disc="baixo",
        just="a fonte a classifica como ferramenta legitima (freeware/open source) reutilizada por afiliados")

df = pd.DataFrame(L)
df.insert(0, "id_ioc", [f"I-{i + 1:04d}" for i in range(len(df))])
df["confere_na_fonte"] = df.valor.map(lambda v: "sim" if sem_esp(v) in ALVO else "NAO")
df["verif_fraca"] = df.valor.map(lambda v: "sim" if len(sem_esp(v)) < 8 else "")
df["objeto"] = "J-08"
df["url_origem"] = URL
df["sha256_origem"] = HASH_ORIGEM
df["tipo_informacao"] = "informacao_externa"
df["nivel_confianca"] = "Confirmado"
df["justificativa"] = "a fonte primaria lista este artefato; nao implica presenca em qualquer caso"
df["extraido_utc"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
df["revisado"] = "nao"
df.to_csv("04_enriquecimento/ioc_j08.csv", index=False)

print(df.groupby(["categoria", "confere_na_fonte"]).size().to_string())
print("\nNAO encontrados:", df[df.confere_na_fonte == "NAO"].valor.tolist() or "nenhum")
print("Verificacao fraca (valor curto, confira a olho):", df[df.verif_fraca == "sim"].valor.tolist())
