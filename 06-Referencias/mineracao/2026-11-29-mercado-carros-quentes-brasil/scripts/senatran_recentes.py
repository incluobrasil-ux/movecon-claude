"""Lê a frota da Senatran por UF, município, marca/modelo e ano de fabricação (zip oficial, outubro/2026) e grava só
os veículos fabricados a partir de um ano, somados por UF, marca/modelo e ano.
Uso: py -3 -I senatran_recentes.py <zip> <saida.csv> [ano_minimo=2025]"""
import collections, csv, io, sys, zipfile
sys.stdout.reconfigure(encoding="utf-8")
zp, saida = sys.argv[1], sys.argv[2]
desde = int(sys.argv[3]) if len(sys.argv) > 3 else 2025
UF = {"ACRE": "AC", "ALAGOAS": "AL", "AMAPA": "AP", "AMAZONAS": "AM", "BAHIA": "BA", "CEARA": "CE", "DISTRITO FEDERAL": "DF",
      "ESPIRITO SANTO": "ES", "GOIAS": "GO", "MARANHAO": "MA", "MATO GROSSO": "MT", "MATO GROSSO DO SUL": "MS",
      "MINAS GERAIS": "MG", "PARA": "PA", "PARAIBA": "PB", "PARANA": "PR", "PERNAMBUCO": "PE", "PIAUI": "PI",
      "RIO DE JANEIRO": "RJ", "RIO GRANDE DO NORTE": "RN", "RIO GRANDE DO SUL": "RS", "RONDONIA": "RO", "RORAIMA": "RR",
      "SANTA CATARINA": "SC", "SAO PAULO": "SP", "SERGIPE": "SE", "TOCANTINS": "TO"}
soma = collections.Counter()
lidas = sem_uf = 0
z = zipfile.ZipFile(zp)
with z.open(z.infolist()[0]) as f:
    txt = io.TextIOWrapper(f, encoding="utf-8", errors="replace", newline="")
    next(txt)
    for ln in txt:
        lidas += 1
        p = ln.rstrip("\r\n").split(";")
        if len(p) < 5:
            continue
        try:
            ano = int(p[3])
        except ValueError:
            continue
        if ano < desde:
            continue
        uf = UF.get(p[0].strip().upper())
        if not uf:
            sem_uf += 1
            continue
        try:
            q = float(p[4].strip() or 0)
        except ValueError:
            continue
        soma[(uf, p[2].strip(), ano)] += q
with open(saida, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["uf", "marca_modelo", "ano_fabricacao", "qtd"])
    for (uf, mm, ano), q in sorted(soma.items()):
        w.writerow([uf, mm, ano, int(round(q))])
print(f"linhas lidas: {lidas:,} | grupos gravados: {len(soma):,} | linhas sem UF reconhecida: {sem_uf:,}")
print(f"total de veículos fabricados desde {desde}: {int(sum(soma.values())):,}")
