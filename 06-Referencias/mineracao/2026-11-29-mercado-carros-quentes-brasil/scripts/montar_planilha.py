"""Junta as fontes da pesquisa "carros mais quentes do Brasil" (29/11/2026) numa planilha só.
Entradas (na pasta da tarefa): dados-0km-oficial.csv (Fenabrave ed. 286), dados-0km.csv (parcial de novembro),
dados-usados-procura.csv (Fenauto, buscas, liquidez, valor), frota-recente-por-uf.csv (Senatran) e
fipe-faixas-nov2026.csv (FIPE). Saída: ranking-carros-quentes-brasil.xlsx e mais-quentes.csv.
Uso: py -3 -I montar_planilha.py <pasta_da_tarefa>"""
import collections, csv, os, re, sys, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

P = sys.argv[1]
ler = lambda n: list(csv.DictReader(open(os.path.join(P, n), encoding="utf-8-sig"), delimiter=";")) if os.path.exists(os.path.join(P, n)) else []
of, ag, us, uf, fp = (ler("dados-0km-oficial.csv"), ler("dados-0km.csv"), ler("dados-usados-procura.csv"),
                      ler("frota-recente-por-uf.csv"), ler("fipe-faixas-nov2026.csv"))
MARCAS = ("gwm", "vw", "volkswagen", "honda", "toyota", "hyundai", "jeep", "chevrolet", "gm", "fiat", "ford", "renault",
          "nissan", "caoa", "chery", "changan", "byd", "geely", "bmw", "citroen", "peugeot", "mitsubishi", "ram", "denza", "porsche")


def chave(nome):
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower().replace("/", " ")
    s = re.sub(r"\(.*?\)", "", s)
    ps = s.split()
    while ps and ps[0] in MARCAS:
        ps = ps[1:]
    if ps[:2] == ["omoda", "jaecoo"]:
        ps = ps[2:]
    s = re.sub(r"[^a-z0-9]", "", "".join(ps))
    return {"hiluxpicape": "hilux", "geelyex2": "ex2", "bmw320i": "320i", "bmwx3": "x3", "porsche911": "911"}.get(s, s)


def nome_bonito(marca_modelo):
    if marca_modelo.split("/")[-1].strip().isdigit():   # modelo só com número (208, 2008, 911): leva a marca
        return marca_modelo.split("/")[0].title() + " " + marca_modelo.split("/")[-1].strip()
    m = marca_modelo.split("/")[-1].title()
    return (m.replace("T Cross", "T-Cross").replace("Hr-V", "HR-V").replace("Wr-V", "WR-V").replace("Hb20", "HB20")
            .replace("Ex2", "EX2").replace("Ex5 Em-I", "EX5 EM-i").replace("Sw4", "SW4"))


# ---------- 0 km oficial ----------
def tab(medida, periodo, cat):
    return {chave(x["modelo"]): (int(x["posicao"]), int(x["unidades"]), x["marca"] + "/" + x["modelo"])
            for x in of if x["medida"] == medida and x["periodo"] == periodo and x["categoria"] == cat}


T = {(m, p, c): tab(m, p, c) for m in ("emplacamento_0km", "varejo", "venda_direta") for p in ("out/2026", "jan-out/2026")
     for c in ("automovel", "comercial_leve")}
nov = {(x["categoria"], chave(x["modelo"])): (int(x["posicao"]), int(x["unidades"]))
       for x in ag if x["periodo"].startswith("nov/2026 parcial até 27") and x["posicao"]}
# ---------- usados, buscas, liquidez, valor ----------
fen = {chave(x["modelo"]): (int(x["posicao"]), int(x["unidades"])) for x in us
       if x["medida"] == "venda_usado" and x["recorte"] == "Brasil" and x["posicao"]}
busca0 = collections.defaultdict(list)
buscau = collections.defaultdict(list)
for x in us:
    if x["medida"] == "busca" and x["posicao"] and x["recorte"] in ("Brasil 0 km", "Brasil usado"):
        alvo = busca0 if x["recorte"] == "Brasil 0 km" else buscau
        mes = {"2026-09": "set", "2026-10": "out"}.get(x["periodo"], x["periodo"])
        alvo[chave(x["modelo"])].append(f"{x['posicao']}º {mes}")
liq = {}
for x in us:
    if x["medida"] == "liquidez" and x["periodo"].startswith("2026-07") and x["posicao"]:
        liq[chave(x["modelo"])] = int(x["unidades"])
desv = {chave(x["modelo"]): x["participacao_pct"].replace(".", ",") for x in us
        if x["medida"] == "valorizacao" and x["recorte"].startswith("Brasil (menor desvalor")}
valor_mais = {chave(x["modelo"]): x["participacao_pct"].replace(".", ",") for x in us
              if x["medida"] == "valorizacao" and x["recorte"].startswith("Brasil (valoriza")}
# ---------- FIPE ----------
fipe = {}
for x in fp:
    if x["preco_min"]:
        fipe.setdefault(chave(x["modelo"]), {})[x["ano_modelo"]] = (int(x["preco_min"]), int(x["preco_max"]), x["versoes"])
FAIXAS = [(0, 119999, "até 120 mil"), (120000, 250000, "120 a 250 mil"), (250001, 500000, "250 a 500 mil"),
          (500001, 1000000, "500 mil a 1 mi"), (1000001, 10 ** 9, "acima de 1 mi")]
brl = lambda v: "R$ " + f"{v:,.0f}".replace(",", ".")


def faixa(lo, hi):
    return "; ".join(n for a, b, n in FAIXAS if lo <= b and hi >= a)


# ---------- universo de modelos ----------
modelos = {}
for (m, p, c), d in T.items():
    lim = 50 if c == "automovel" else 20
    for k, (pos, u, mm) in d.items():
        if pos <= lim:
            modelos.setdefault(k, (nome_bonito(mm), c))
for (c, k) in nov:
    modelos.setdefault(k, (k.title(), c))
NOMES = {"208": "Peugeot 208", "320i": "BMW 320i", "x3": "BMW X3", "c3": "Citroën C3", "unit": "Uni-T", "b5": "Denza B5",
         "omoda7": "Omoda 7", "jaecoo5": "Jaecoo 5", "ex2": "EX2", "hiluxsw4": "Hilux SW4", "ka": "Ka"}
for k in list(busca0) + list(buscau) + list(liq) + list(desv) + list(valor_mais) + list(fen):
    modelos.setdefault(k, (NOMES.get(k, k.title()), "sem dado"))

linhas = []
for k, (nome, cat) in modelos.items():
    c = cat if cat != "sem dado" else ("comercial_leve" if k in T[("emplacamento_0km", "jan-out/2026", "comercial_leve")] else "automovel")
    vo, to, va, ta = (T[("varejo", "out/2026", c)].get(k), T[("emplacamento_0km", "out/2026", c)].get(k),
                      T[("varejo", "jan-out/2026", c)].get(k), T[("emplacamento_0km", "jan-out/2026", c)].get(k))
    do = T[("venda_direta", "out/2026", c)].get(k)
    varejo_calc = (to[1] - do[1]) if (to and do and not vo) else None   # total = varejo + venda direta (Fenabrave)
    nv = nov.get((c, k))
    top = 20 if c == "automovel" else 8
    sinais = []
    if vo and vo[0] <= top:
        sinais.append("varejo out")
    if va and va[0] <= top:
        sinais.append("varejo jan-out")
    if nv and nv[0] <= (20 if c == "automovel" else 10):
        sinais.append("parcial nov")
    if k in busca0:
        sinais.append("buscado 0 km")
    if k in buscau:
        sinais.append("buscado usado")
    if k in liq:
        sinais.append("vende rápido")
    if k in desv or k in valor_mais:
        sinais.append("segura valor")
    if k in fen:
        sinais.append("usado mais vendido")
    pct_var = round(100 * vo[1] / to[1]) if (vo and to) else (round(100 * varejo_calc / to[1]) if varejo_calc is not None else None)
    f0, f23 = fipe.get(k, {}).get("0 km"), fipe.get(k, {}).get("2023")
    linhas.append({
        "Modelo": nome, "Categoria": "picape/utilitário" if c == "comercial_leve" else "carro",
        "Sinais (de 8)": len(sinais), "Em quais listas": ", ".join(sinais),
        "Varejo out/26 (pos.)": vo[0] if vo else ("fora do top 50" if varejo_calc is not None else ""),
        "Varejo out/26 (unid.)": vo[1] if vo else (varejo_calc if varejo_calc is not None else ""),
        "Total out/26 (pos.)": to[0] if to else "", "Total out/26 (unid.)": to[1] if to else "",
        "% varejo out/26": pct_var if pct_var is not None else "",
        "Varejo jan-out (pos.)": va[0] if va else "", "Varejo jan-out (unid.)": va[1] if va else "",
        "Parcial nov até 27/11 (pos.)": nv[0] if nv else "", "Parcial nov (unid.)": nv[1] if nv else "",
        "Mais buscado 0 km (Webmotors)": ", ".join(busca0.get(k, [])), "Mais buscado usado (Webmotors)": ", ".join(buscau.get(k, [])),
        "Dias para vender (seminovo, jul/26)": liq.get(k, ""), "Desvalorização 12 meses (%)": desv.get(k, ""),
        "Valorização 2026 (%) (MegaDealer)": valor_mais.get(k, ""),
        "Usados mais vendidos out/26 (pos.)": fen[k][0] if k in fen else "",
        "FIPE 0 km (menor)": brl(f0[0]) if f0 else "sem dado", "FIPE 0 km (maior)": brl(f0[1]) if f0 else "sem dado",
        "Faixa 0 km": faixa(f0[0], f0[1]) if f0 else "sem dado",
        "FIPE 2023 (menor)": brl(f23[0]) if f23 else "sem dado", "FIPE 2023 (maior)": brl(f23[1]) if f23 else "sem dado",
        "Faixa 2023": faixa(f23[0], f23[1]) if f23 else "sem dado",
        "_ord": (-len(sinais), -(vo[1] if vo else 0), -(to[1] if to else 0)),
    })
linhas.sort(key=lambda r: r["_ord"])
quentes = [r for r in linhas if r["Sinais (de 8)"] >= 2]

# ---------- planilha ----------
wb = Workbook()
AZUL = PatternFill("solid", fgColor="1F3A5F")


def aba(titulo, cab, rows, larg=None, nota=None):
    ws = wb.create_sheet(titulo[:31])
    r0 = 1
    if nota:
        ws.cell(1, 1, nota).font = Font(italic=True, color="555555")
        r0 = 3
    for j, h in enumerate(cab, 1):
        c = ws.cell(r0, j, h)
        c.font, c.fill = Font(bold=True, color="FFFFFF"), AZUL
        c.alignment = Alignment(wrap_text=True, vertical="center")
    for i, row in enumerate(rows, r0 + 1):
        for j, v in enumerate(row, 1):
            c = ws.cell(i, j, v)
            if isinstance(v, int):
                c.number_format = "#,##0"
    ws.freeze_panes = ws.cell(r0 + 1, 2)
    for j, h in enumerate(cab, 1):
        w = (larg or {}).get(h) or min(max(len(str(h)), *(len(str(rw[j - 1])) for rw in rows)) + 2 if rows else len(h) + 2, 45)
        ws.column_dimensions[get_column_letter(j)].width = w
    return ws


wb.remove(wb.active)
cab = [k for k in linhas[0] if not k.startswith("_")]
aba("Mais quentes", cab, [[r[k] for k in cab] for r in quentes], {"Em quais listas": 60},
    "Modelos que aparecem em 2 ou mais das 8 listas (varejo out, varejo jan-out, parcial nov, buscado 0 km, buscado usado, "
    "vende rápido, segura valor, usado mais vendido). Ordem: nº de listas e depois varejo de outubro. Fontes na aba Fontes.")
aba("Todos os modelos", cab, [[r[k] for k in cab] for r in linhas], {"Em quais listas": 60})

for cat, nome in (("automovel", "0 km carros out-26"), ("comercial_leve", "0 km picapes out-26")):
    rows = []
    tot, var, dire = (T[("emplacamento_0km", "out/2026", cat)], T[("varejo", "out/2026", cat)], T[("venda_direta", "out/2026", cat)])
    acu, vacu = T[("emplacamento_0km", "jan-out/2026", cat)], T[("varejo", "jan-out/2026", cat)]
    for k, (pos, u, mm) in sorted(tot.items(), key=lambda x: x[1][0]):
        v, d = var.get(k), dire.get(k)
        rows.append([pos, mm, u, v[1] if v else "fora do top 50", d[1] if d else "fora do top 50",
                     round(100 * v[1] / u) if v else "", acu[k][1] if k in acu else "fora do top 50",
                     vacu[k][1] if k in vacu else "fora do top 50"])
    aba(nome, ["Posição out/26", "Modelo (Fenabrave)", "Total out/26", "Varejo out/26", "Venda direta out/26", "% varejo",
               "Total jan-out/26", "Varejo jan-out/26"], rows, None,
        "Fonte: Fenabrave, Informativo Emplacamentos ed. 286 (p. 6, 7, 30 a 33). Varejo = nota fiscal da concessionária; "
        "venda direta = nota da fábrica (locadora, frotista, PcD, taxista, produtor rural).")

rows = [[x["categoria"], int(x["posicao"]), x["modelo"], int(x["unidades"]), x["fonte"], x["data_publicacao"]]
        for x in ag if x["periodo"].startswith("nov/2026 parcial até 27") and x["posicao"]]
aba("Parcial nov-26", ["Categoria", "Posição", "Modelo", "Emplacados de 01 a 27/11", "Fonte", "Publicado em"], rows, None,
    "Parcial de novembro até 27/11/2026 (fonte secundária com dados da Fenabrave; os números de outubro desta fonte batem com o PDF oficial).")

rows = [[x["recorte"], x["periodo"], int(x["posicao"]), x["marca"] + "/" + x["modelo"], int(x["unidades"]), x["participacao_pct"]]
        for x in of if x["medida"] == "segmento" and x["periodo"] == "jan-out/2026" and int(x["posicao"]) <= 10]
rows += [[x["recorte"], "out/2026", "", "participação no total da categoria", "", x["participacao_pct"] + "% (" + x["obs"] + ")"]
         for x in of if x["medida"] == "subsegmento"]
aba("Segmentos", ["Segmento", "Período", "Posição", "Modelo", "Unidades", "% no segmento"], rows, None,
    "Fonte: Fenabrave ed. 286, p. 11 a 19 (acumulado jan-out/2026).")

reg = {}
rows = []
for x in uf:
    if int(x["posicao"]) <= (5 if x["categoria"] == "automovel" else 3):
        reg.setdefault((x["tipo_recorte"], x["recorte"], x["regiao"]), {"automovel": [], "comercial_leve": []})[x["categoria"]].append(
            f"{nome_bonito(x['modelo_fenabrave'])} ({int(x['frota_fabricados_2025_2026']):,})".replace(",", "."))
ordem = {"Brasil": 0, "regiao": 1, "uf": 2}
for (tp, rc, rg), d in sorted(reg.items(), key=lambda z: (ordem[z[0][0]], z[0][2], z[0][1])):
    rows.append([{"Brasil": "Brasil", "regiao": "Região", "uf": "Estado"}[tp], rc, rg, " · ".join(d["automovel"]), " · ".join(d["comercial_leve"])])
aba("Por estado", ["Recorte", "Nome", "Região", "Top 5 carros (frota fabricada em 2025-2026)", "Top 3 picapes/utilitários"], rows,
    {"Top 5 carros (frota fabricada em 2025-2026)": 95, "Top 3 picapes/utilitários": 60},
    "Fonte: Senatran, frota por UF, município, marca/modelo e ano de fabricação, outubro/2026 (publicado em 23/11/2026). "
    "Veículos com placa fabricados em 2025 e 2026 = o que foi vendido nos últimos ~2 anos. Inclui carro de locadora, "
    "registrado no estado da locadora (Minas Gerais é o caso mais forte).")

rows = [[x["medida"], x["recorte"], x["periodo"], x["posicao"], x["modelo"], x["unidades"], x["participacao_pct"], x["fonte"],
         x["url"], x["data_publicacao"], x["obs"]] for x in us]
aba("Usados e procura", ["Medida", "Recorte", "Período", "Posição", "Modelo", "Unidades ou dias", "%", "Fonte", "Link", "Publicado em", "Observação"],
    rows, {"Link": 50, "Observação": 70})

rows = [[x["modelo"], x["categoria"], x["ano_modelo"], x["versoes"], x["preco_min"], x["versao_mais_barata"], x["codigo_fipe_min"],
         x["preco_max"], x["versao_mais_cara"], x["codigo_fipe_max"], x["mes_referencia"]] for x in fp]
rows = [[int(v) if (isinstance(v, str) and v.isdigit()) else v for v in r] for r in rows]
aba("Precos FIPE", ["Modelo", "Categoria", "Ano-modelo", "Nº de versões", "Menor valor", "Versão mais barata", "Código FIPE",
                    "Maior valor", "Versão mais cara", "Código FIPE", "Mês de referência"], rows,
    {"Versão mais barata": 50, "Versão mais cara": 50},
    "Fonte: Tabela FIPE, consulta pública em veiculos.fipe.org.br, referência novembro/2026 (consulta em 29/11/2026). "
    "2023 = referência de seminovo.")

fontes = [
    ["Fenabrave — Informativo Emplacamentos ed. 286 (outubro/2026)", "https://www.fenabrave.org.br/portal/files/2026_10_02%202.pdf",
     "nov/2026 (baixado em 29/11/2026)", "0 km: mês, acumulado, varejo × venda direta, segmentos, regiões. Fonte oficial."],
    ["Senatran — frota por UF, município, marca/modelo e ano, outubro/2026",
     "https://dados.transportes.gov.br/dataset/12686da0-3d71-4499-b432-d270f785c907/resource/453f37c0-f01a-4193-b7ac-7b0c38901be7/download/i_frota_por_uf_municipio_marca_e_modelo_ano_outubro_2026.zip",
     "publicado em 23/11/2026", "Recorte por estado (frota fabricada em 2025-2026). Fonte oficial."],
    ["Tabela FIPE — consulta pública", "https://veiculos.fipe.org.br/", "referência novembro/2026", "Preços de 0 km e de 2023."],
]
vistos = set()
for x in ag + us:
    if x.get("url") and x["url"] not in vistos and x["medida"] in ("emplacamento_0km", "preco", "venda_usado", "busca", "liquidez", "valorizacao") \
            and not (x["medida"] == "emplacamento_0km" and "parcial" not in x["periodo"]):
        vistos.add(x["url"])
        fontes.append([x["fonte"], x["url"], x["data_publicacao"], x["medida"] + " — " + x["periodo"]])
fontes += [["Webmotors, OLX, Garagem360 (algumas páginas)", "—", "29/11/2026", "Bloqueados (HTTP 403) na leitura direta; usados só por matérias de terceiros."],
           ["Ranking de outubro por estado (Motor1, Falando sobre Carros)", "—", "29/11/2026", "Não publicado ou não encontrado; substituído pela frota da Senatran."]]
aba("Fontes", ["Fonte", "Link", "Data", "O que deu"], fontes, {"Link": 70, "O que deu": 70})
saida = os.path.join(P, "ranking-carros-quentes-brasil.xlsx")
wb.save(saida)
with open(os.path.join(P, "mais-quentes.csv"), "w", encoding="utf-8-sig", newline="") as fo:
    w = csv.writer(fo, delimiter=";")
    w.writerow(cab)
    w.writerows([[r[k] for k in cab] for r in quentes])
print("ok:", saida, "| modelos:", len(linhas), "| quentes (2+ listas):", len(quentes))
for r in quentes[:40]:
    print(f"{r['Sinais (de 8)']} | {r['Modelo']} ({r['Categoria']}) | varejo out {r['Varejo out/26 (pos.)']}º {r['Varejo out/26 (unid.)']} "
          f"| {r['% varejo out/26']}% PF | 0 km {r['FIPE 0 km (menor)']}–{r['FIPE 0 km (maior)']} | 2023 {r['FIPE 2023 (menor)']}–{r['FIPE 2023 (maior)']} | {r['Em quais listas']}")
