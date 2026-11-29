"""Frota recente (fabricados em 2025 e 2026, Senatran out/2026) por UF e por região, juntando as versões de cada modelo
com os nomes da Fenabrave. Só entram os modelos da lista abaixo (automóveis e comerciais leves mais vendidos):
moto, caminhão e reboque ficam de fora.
Uso: py -3 -I frota_uf.py <senatran-frota-2025-2026-por-uf.csv> <saida.csv>"""
import collections, csv, re, sys
sys.stdout.reconfigure(encoding="utf-8")

MARCAS = {"VW": "VW", "VOLKSWAGEN": "VW", "CHEV": "GM", "CHEVROLET": "GM", "GM": "GM", "FIAT": "FIAT", "HYUNDAI": "HYUNDAI",
          "BYD": "BYD", "RENAULT": "RENAULT", "TOYOTA": "TOYOTA", "GWM": "GWM", "HAVAL": "GWM", "HONDA": "HONDA", "JEEP": "JEEP",
          "NISSAN": "NISSAN", "CAOACHERY": "CAOA CHERY", "CAOA CHERY": "CAOA CHERY", "CHERY": "CAOA CHERY",
          "OMODA": "OMODA JAECOO", "JAECOO": "OMODA JAECOO", "OMODA JAECOO": "OMODA JAECOO", "GEELY": "GEELY",
          "CITROEN": "CITROEN", "PEUGEOT": "PEUGEOT", "RAM": "RAM", "FORD": "FORD", "MITSUBISHI": "MITSUBISHI", "MMC": "MITSUBISHI",
          "LEAPMOTOR": "LEAPMOTOR", "LPM": "LEAPMOTOR"}
A, C = "automovel", "comercial_leve"
# (marca canônica, regex no resto do nome, nome Fenabrave, categoria). A ordem importa: o primeiro que casar vence.
MODELOS = [
    ("HYUNDAI", r"HB20S", "HYUNDAI/HB20S", A), ("HYUNDAI", r"HB20", "HYUNDAI/HB20", A), ("HYUNDAI", r"CRETA", "HYUNDAI/CRETA", A),
    ("HYUNDAI", r"I20", "HYUNDAI/I20", A),
    ("BYD", r"DOLPHIN ?MINI", "BYD/DOLPHIN MINI", A), ("BYD", r"DOLPHIN", "BYD/DOLPHIN", A), ("BYD", r"SONG ?PRO", "BYD/SONG PRO", A),
    ("BYD", r"SONG ?PLUS", "BYD/SONG PLUS", A), ("BYD", r"KING", "BYD/KING", A), ("BYD", r"ATTO ?2", "BYD/ATTO 2", A),
    ("FIAT", r"ARGO", "FIAT/ARGO", A), ("FIAT", r"MOBI", "FIAT/MOBI", A), ("FIAT", r"PULSE", "FIAT/PULSE", A),
    ("FIAT", r"FASTBACK", "FIAT/FASTBACK", A), ("FIAT", r"CRONOS", "FIAT/CRONOS", A), ("FIAT", r"STRADA", "FIAT/STRADA", C),
    ("FIAT", r"TORO", "FIAT/TORO", C), ("FIAT", r"FIORINO", "FIAT/FIORINO", C), ("FIAT", r"TITANO", "FIAT/TITANO", C),
    ("VW", r"POLO", "VW/POLO", A), ("VW", r"T[ -]?CROSS", "VW/T CROSS", A), ("VW", r"TERA", "VW/TERA", A), ("VW", r"NIVUS", "VW/NIVUS", A),
    ("VW", r"VIRTUS", "VW/VIRTUS", A), ("VW", r"TAOS", "VW/TAOS", A), ("VW", r"SAVEIRO", "VW/SAVEIRO", C), ("VW", r"AMAROK", "VW/AMAROK", C),
    ("GM", r"ONIX ?PLUS", "GM/ONIX PLUS", A), ("GM", r"ONIX", "GM/ONIX", A), ("GM", r"TRACKER", "GM/TRACKER", A), ("GM", r"SPIN", "GM/SPIN", A),
    ("GM", r"SONIC", "GM/SONIC", A), ("GM", r"S10", "GM/S10", C), ("GM", r"MONTANA", "GM/MONTANA", C),
    ("RENAULT", r"E-?KWID|KWID E", "RENAULT/E-KWID", A), ("RENAULT", r"KWID", "RENAULT/KWID", A), ("RENAULT", r"KARDIAN", "RENAULT/KARDIAN", A),
    ("RENAULT", r"DUSTER", "RENAULT/DUSTER", A), ("RENAULT", r"MASTER", "RENAULT/MASTER", C), ("RENAULT", r"OROCH", "RENAULT/OROCH", C),
    ("TOYOTA", r"YCROSS|YARIS ?CROSS", "TOYOTA/YARIS CROSS", A), ("TOYOTA", r"CCROSS|COROLLA ?CROSS", "TOYOTA/COROLLA CROSS", A),
    ("TOYOTA", r"COROLLA", "TOYOTA/COROLLA", A), ("TOYOTA", r"HILUX ?SW|SW4", "TOYOTA/HILUX SW4", A), ("TOYOTA", r"HILUX", "TOYOTA/HILUX", C),
    ("GWM", r"(HAVAL ?)?H6", "GWM/HAVAL H6", A), ("GWM", r"ORA", "GWM/ORA 05", A), ("GWM", r"POER", "GWM/POER", C),
    ("HONDA", r"HR-?V", "HONDA/HR-V", A), ("HONDA", r"WR-?V", "HONDA/WR-V", A), ("HONDA", r"CITY", "HONDA/CITY (sedã e hatch)", A),
    ("JEEP", r"COMPASS", "JEEP/COMPASS", A), ("JEEP", r"RENEGADE", "JEEP/RENEGADE", A), ("JEEP", r"COMMANDER", "JEEP/COMMANDER", A),
    ("JEEP", r"AVENGER", "JEEP/AVENGER", A),
    ("NISSAN", r"KAIT", "NISSAN/KAIT", A), ("NISSAN", r"KICKS", "NISSAN/KICKS", A),
    ("CAOA CHERY", r"TIGGO ?7", "CAOA CHERY/TIGGO 7", A), ("CAOA CHERY", r"TIGGO ?5X", "CAOA CHERY/TIGGO 5X", A),
    ("CAOA CHERY", r"TIGGO ?8", "CAOA CHERY/TIGGO 8", A),
    ("OMODA JAECOO", r"(OMODA ?)?5\b", "OMODA JAECOO/OMODA 5 ou JAECOO 5", A), ("OMODA JAECOO", r"(JAECOO ?)?7\b", "OMODA JAECOO/JAECOO 7", A),
    ("GEELY", r"EX2", "GEELY/EX2", A), ("GEELY", r"EX5", "GEELY/EX5 EM-I", A),
    ("CITROEN", r"C3", "CITROEN/C3", A), ("CITROEN", r"BASALT", "CITROEN/BASALT", A),
    ("RAM", r"RAMPAGE", "RAM/RAMPAGE", C), ("RAM", r"DAKOTA", "RAM/DAKOTA", C),
    ("FORD", r"RANGER", "FORD/RANGER", C), ("FORD", r"TERRITORY", "FORD/TERRITORY", A), ("FORD", r"MAVERICK", "FORD/MAVERICK", C),
    ("MITSUBISHI", r".*TRITON", "MITSUBISHI/TRITON", C), ("LEAPMOTOR", r"C10", "LEAPMOTOR/C10", A),
]
MODELOS = [(m, re.compile(r"^(?:" + rx + r")"), f, c) for m, rx, f, c in MODELOS]
REGIAO = {**{u: "Norte" for u in "AC AP AM PA RO RR TO".split()}, **{u: "Nordeste" for u in "AL BA CE MA PB PE PI RN SE".split()},
          **{u: "Centro-Oeste" for u in "DF GO MT MS".split()}, **{u: "Sudeste" for u in "ES MG RJ SP".split()},
          **{u: "Sul" for u in "PR RS SC".split()}}
MULTI = sorted([k for k in MARCAS if " " in k], key=len, reverse=True)


def familia(mm):
    s = mm.upper().strip()
    if s.startswith("I/"):
        s = s[2:]
    if "/" in s:
        marca, resto = s.split("/", 1)
    else:
        marca = next((k for k in MULTI if s.startswith(k + " ")), s.split(" ")[0])
        resto = s[len(marca):]
    marca = MARCAS.get(marca.strip())
    resto = resto.strip()
    if not marca:
        return None
    for m, rx, f, c in MODELOS:
        if m == marca and rx.match(resto):
            return f, c
    return None


soma, fora = collections.Counter(), collections.Counter()
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8"), delimiter=";"):
    q = int(r["qtd"])
    fc = familia(r["marca_modelo"])
    if fc:
        soma[(r["uf"], fc[0], fc[1])] += q
    else:
        fora[r["marca_modelo"]] += q

linhas = []
for recorte_tipo in ("uf", "regiao", "Brasil"):
    agg = collections.Counter()
    for (uf, f, c), q in soma.items():
        chave = uf if recorte_tipo == "uf" else (REGIAO[uf] if recorte_tipo == "regiao" else "Brasil")
        agg[(chave, c, f)] += q
    grupos = collections.defaultdict(list)
    for (chave, c, f), q in agg.items():
        grupos[(chave, c)].append((q, f))
    for (chave, c), lst in sorted(grupos.items()):
        lst.sort(reverse=True)
        for pos, (q, f) in enumerate(lst, 1):
            linhas.append([recorte_tipo, chave, REGIAO.get(chave, ""), c, pos, f, q])
with open(sys.argv[2], "w", encoding="utf-8-sig", newline="") as fo:
    w = csv.writer(fo, delimiter=";")
    w.writerow(["tipo_recorte", "recorte", "regiao", "categoria", "posicao", "modelo_fenabrave", "frota_fabricados_2025_2026"])
    w.writerows(linhas)

tot = sum(soma.values())
print(f"veículos casados com os modelos da lista: {tot:,}")
for tipo in ("Brasil", "regiao"):
    for l in [x for x in linhas if x[0] == tipo and x[4] <= (8 if x[3] == A else 4)]:
        pass
for tipo in ("Brasil", "regiao", "uf"):
    chaves = sorted({x[1] for x in linhas if x[0] == tipo})
    for k in chaves:
        au = [f"{x[5].split('/')[1]} {x[6]:,}" for x in linhas if x[0] == tipo and x[1] == k and x[3] == A and x[4] <= 5]
        cl = [f"{x[5].split('/')[1]} {x[6]:,}" for x in linhas if x[0] == tipo and x[1] == k and x[3] == C and x[4] <= 3]
        print(f"{k}: " + ", ".join(au) + " || " + ", ".join(cl))
print("--- maiores nomes fora da lista (conferir se algum carro ficou de fora):")
motos = re.compile(r"^(HONDA/(POP|CG|BIZ|NXR|PCX|XRE|CB|ELITE|ADV|XR|SH|NC|CRF)|YAMAHA|MOTTU|SHINERAY|BAJAJ|RE/|I/JINCHENG|I/HAOJIAN|R/|SR/|TRIUMPH|KAWASAKI|BMW/[FGRS]\s?\d|HAOJUE|DAFRA|KTM|SUZUKI/|AVELLOZ|I/AVELLOZ|IVECO|MBENZ|M.BENZ|VW/\d|VOLVO/FH|SCANIA|DAF|MARCOPOLO|AGRALE)")
print(" | ".join(f"{k} {v:,}" for k, v in fora.most_common(400) if not motos.match(k))[:3500])
