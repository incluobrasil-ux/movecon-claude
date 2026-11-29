"""Lê o texto do Informativo de Emplacamentos da Fenabrave (ed. 286, outubro/2026) e grava dados-0km-oficial.csv.
Uso: py -3 -I fenabrave_csv.py <fenabrave-2026-10.txt> <saida.csv>
Páginas usadas: 6 (mês), 7 (acumulado), 30 e 32 (venda direta), 31 e 33 (varejo), 11 a 16, 18 e 19 (segmentos),
17 e 19 (participação dos subsegmentos)."""
import csv, re, sys
sys.stdout.reconfigure(encoding="utf-8")
URL = "https://www.fenabrave.org.br/portal/files/2026_10_02%202.pdf"
FONTE = "Fenabrave, Informativo Emplacamentos ed. 286 (out/2026), p. {}"
DATA = "nov/2026 (baixado em 29/11/2026)"

t = open(sys.argv[1], encoding="utf-8").read()
pg = re.split(r"\n##### PAGINA (\d+)\n", t)
pages = {int(pg[i]): [l.strip() for l in pg[i + 1].splitlines() if l.strip()] for i in range(1, len(pg), 2)}
num = lambda s: int(s.replace(".", "")) if s not in ("0,00", "=") else 0
pct = lambda s: s.replace("%", "").strip()
linhas = []


def add(medida, recorte, periodo, pos, marca_modelo, cat, unid, part, p, obs=""):
    marca, _, modelo = marca_modelo.partition("/")
    linhas.append([medida, recorte, periodo, pos, marca, modelo, cat, unid, part, "", "", FONTE.format(p), URL, DATA, obs])


# rankings simples: "1º | MARCA/MODELO | 9.037"
RANK = {6: ("emplacamento_0km", "out/2026"), 7: ("emplacamento_0km", "jan-out/2026"),
        30: ("venda_direta", "out/2026"), 31: ("varejo", "out/2026"),
        32: ("venda_direta", "jan-out/2026"), 33: ("varejo", "jan-out/2026")}
for p, (medida, periodo) in RANK.items():
    toks, cat, n = pages[p], None, 0
    for i, tk in enumerate(toks):
        if tk == "AUTOMÓVEIS":
            cat = "automovel"
        elif tk == "COMERCIAIS LEVES":
            cat = "comercial_leve"
        m = re.fullmatch(r"(\d+)º", tk)
        if m and cat and i + 2 < len(toks) and "/" in toks[i + 1] and re.fullmatch(r"[\d.]+", toks[i + 2]):
            add(medida, "Brasil", periodo, int(m.group(1)), toks[i + 1], cat, num(toks[i + 2]), "", p)
            n += 1
    print(f"p{p} {medida} {periodo}: {n} linhas")

# segmentos: cabeçalho com os nomes, depois tabelas "Modelo | 2026 | Set | 2026 | Out | 2026 | Acumulado | Part."
SEG = {11: "automovel", 12: "automovel", 13: "automovel", 14: "automovel", 15: "automovel", 16: "automovel",
       18: "comercial_leve", 19: "comercial_leve"}
for p, cat in SEG.items():
    toks = pages[p]
    fim_cab = toks.index("www.fenabrave.org.br")
    nomes = [x for x in toks[3:fim_cab] if not x.startswith("Modelos mais emplacados")]
    tabela, n = -1, 0
    i = fim_cab
    while i < len(toks):
        if toks[i] == "Modelo" and toks[i + 1] == "2026":
            tabela += 1
        m = re.fullmatch(r"(\d+)º", toks[i])
        if m and tabela >= 0 and "/" in toks[i + 1]:
            resto = [x for x in toks[i + 2:i + 8] if x != "="]
            if len(resto) >= 4 and resto[3].endswith("%"):
                seg = nomes[tabela] if tabela < len(nomes) else f"segmento {tabela + 1} da p. {p}"
                obs = f"set/2026 = {num(resto[0])}"
                add("segmento", seg, "out/2026", int(m.group(1)), toks[i + 1], cat, num(resto[1]), "", p, obs)
                add("segmento", seg, "jan-out/2026", int(m.group(1)), toks[i + 1], cat, num(resto[2]), pct(resto[3]), p,
                    "participação dentro do segmento no acumulado")
                n += 1
        i += 1
    print(f"p{p} segmentos {nomes}: {n} modelos")

# participação dos subsegmentos: "AU - SUVs | 60,12% | 59,44% | 58,49% | 54,48%" (out/26, set/26, acum/26, acum/25)
for p in (17, 19):
    toks = pages[p]
    for i, tk in enumerate(toks):
        if re.match(r"^(AU|CL) - ", tk) and i + 4 < len(toks) and all(x.endswith("%") for x in toks[i + 1:i + 5]):
            cat = "automovel" if tk.startswith("AU") else "comercial_leve"
            linhas.append(["subsegmento", tk, "out/2026", "", "", "", cat, "", pct(toks[i + 1]), "", "", FONTE.format(p), URL, DATA,
                           f"set/2026 {toks[i + 2]}; jan-out/2026 {toks[i + 3]}; jan-out/2025 {toks[i + 4]}"])

with open(sys.argv[2], "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow("medida;recorte;periodo;posicao;marca;modelo;categoria;unidades;participacao_pct;preco_de;preco_ate;fonte;url;data_publicacao;obs".split(";"))
    w.writerows(linhas)
print("total:", len(linhas), "linhas ->", sys.argv[2])
