#!/usr/bin/env python3
import pandas as pd
df = pd.read_csv("03_extracao/entidades_auto.csv", dtype=str).fillna("")
P = {  # (id, objeto): (natureza, na_linha_do_tempo, observacao)
 ("E-0015","J-07"): ("metadado_fonte","sim","S1202 Created"),
 ("E-0016","J-03"): ("metadado_fonte","sim","publicacao NCA (rodape)"),
 ("E-0017","J-02"): ("metadado_fonte","sim","publicacao NCA (rodape)"),
 ("E-0018","J-07"): ("metadado_fonte","sim","S1202 Last Modified"),
 ("E-0019","J-06"): ("evento_citado","sim","inicio de periodo estatistico, segundo CISA"),
 ("E-0020","J-06"): ("evento_citado","sim","atividade mais recente (AU), segundo CISA"),
 ("E-0021","J-04"): ("metadado_fonte","sim","publicacao DOJ"),
 ("E-0021","J-05"): ("evento_citado","sim","anuncio do Dept. de Estado em 20/02/2024, segundo o Tesouro"),
 ("E-0022","J-07"): ("referencia_citada","nao","data de acesso de referencia do MITRE"),
 ("E-0023","J-04"): ("metadado_fonte","sim","revisao da pagina DOJ (Updated)"),
 ("E-0024","J-06"): ("evento_citado","sim","primeira atividade nos EUA, segundo CISA"),
 ("E-0025","J-06"): ("metadado_fonte","sim","Release Date CISA"),
 ("E-0026","J-06"): ("evento_citado","sim","fim de periodo estatistico, segundo CISA"),
 ("E-0027","J-06"): ("evento_citado","sim","atividade mais recente (EUA), segundo CISA"),
 ("E-0028","J-05"): ("metadado_fonte","sim","publicacao Tesouro"),
}
linhas = []
for _, r in df[df.tipo == "DATA"].iterrows():
    for obj in r.objeto_origem.split(";"):
        nat, tl, obs = P.get((r.id_entidade, obj), ("a_conferir", "", ""))
        linhas.append({"id_entidade": r.id_entidade, "objeto": obj, "data_iso": r.valor_normalizado,
                       "natureza": nat, "na_linha_do_tempo": tl, "observacao": obs,
                       "url_origem": r.fonte.split(";")[0] if ";" not in r.fonte else r.fonte})
out = pd.DataFrame(linhas)
out.to_csv("03_extracao/datas_classificadas.csv", index=False)
print(out[["id_entidade","objeto","data_iso","natureza"]].to_string(index=False))
