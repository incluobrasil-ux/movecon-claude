"""Faixa de preço FIPE (novembro/2026) dos modelos mais quentes: menor e maior valor entre as versões 0 km e entre as
versões ano-modelo 2023 (referência de seminovo). Consulta pública, sem login, com cache e pausa de 2,5 s.
Uso: py -3 fipe_faixas.py <pasta_cache> <saida.csv>"""
import csv, re, sys
sys.stdout.reconfigure(encoding="utf-8")
from fipe import Fipe

A, C = "automovel", "comercial_leve"
FAMILIAS = [  # (nome, marcas na FIPE, regex na versão, categoria)
    ("Dolphin Mini", ["BYD"], r"DOLPHIN MINI", A), ("Dolphin", ["BYD"], r"DOLPHIN(?! MINI)", A),
    ("Song Plus", ["BYD"], r"SONG PLUS", A), ("Song Pro", ["BYD"], r"SONG PRO", A), ("King", ["BYD"], r"KING", A),
    ("Atto 2", ["BYD"], r"ATTO 2", A),
    ("Haval H6", ["GWM"], r"(HAVAL )?H6\b", A), ("Poer", ["GWM"], r"POER", C),
    ("Yaris Cross", ["Toyota"], r"YARIS CROSS", A), ("Corolla Cross", ["Toyota"], r"COROLLA CROSS", A),
    ("Corolla", ["Toyota"], r"COROLLA(?! CROSS)(?!.*4X4)", A), ("Hilux SW4", ["Toyota"], r"HILUX SW4|SW4", A),
    ("Hilux (picape)", ["Toyota"], r"HILUX(?! SW4)", C),
    ("T-Cross", ["VW - VolksWagen"], r"T-?CROSS", A), ("Tera", ["VW - VolksWagen"], r"TERA\b", A),
    ("Nivus", ["VW - VolksWagen"], r"NIVUS", A), ("Polo", ["VW - VolksWagen"], r"POLO", A),
    ("Saveiro", ["VW - VolksWagen"], r"SAVEIRO", C),
    ("Onix", ["GM - Chevrolet"], r"ONIX (?!PLUS)(?!SED)", A), ("Tracker", ["GM - Chevrolet"], r"TRACKER", A),
    ("Sonic", ["GM - Chevrolet"], r"SONIC", A), ("S10", ["GM - Chevrolet"], r"S10", C),
    ("Tiggo 7", ["Caoa Chery", "Caoa Chery/Chery"], r"TIGGO 7", A), ("Tiggo 5X", ["Caoa Chery", "Caoa Chery/Chery"], r"TIGGO 5X", A),
    ("Creta", ["Hyundai"], r"CRETA", A), ("HB20", ["Hyundai"], r"HB20(?!S)", A),
    ("Fastback", ["Fiat"], r"FASTBACK", A), ("Pulse", ["Fiat"], r"PULSE", A), ("Argo", ["Fiat"], r"ARGO", A),
    ("Mobi", ["Fiat"], r"MOBI", A), ("Strada", ["Fiat"], r"STRADA", C), ("Toro", ["Fiat"], r"TORO", C),
    ("Omoda 5", ["Omoda"], r"(OMODA )?5\b", A), ("Jaecoo 7", ["Jaecoo"], r"(JAECOO )?7\b", A),
    ("Kwid", ["Renault"], r"KWID(?!.*(E-TECH|ELÉTRICO|ELETRICO))", A), ("Compass", ["Jeep"], r"COMPASS", A),
    ("HR-V", ["Honda"], r"HR-?V", A), ("Civic", ["Honda"], r"CIVIC", A),
    ("Geely EX2", ["GEELY"], r"EX2", A), ("BMW 320i", ["BMW"], r"320I", A), ("BMW X3", ["BMW"], r"X3\b", A),
    ("Porsche 911", ["Porsche"], r"911", A),
    ("Ranger", ["Ford"], r"RANGER", C), ("Triton", ["Mitsubishi"], r"TRITON", C), ("Rampage", ["RAM"], r"RAMPAGE", C),
]
ANOS = (32000, 2023)
f = Fipe(sys.argv[1], pausa=2.5)
tab = f.tabela()
marcas = {m["Label"]: m["Value"] for m in f.post("ConsultarMarcas", codigoTabelaReferencia=tab, codigoTipoVeiculo=1)}
brl = lambda s: float(s.replace("R$", "").replace(".", "").replace(",", ".").strip())
versoes = {}  # (marca, ano) -> [(label, codigo, combustivel)]
for marca in sorted({m for _, ms, _, _ in FAMILIAS for m in ms}):
    cod = marcas[marca]
    anos = f.post("ConsultarModelos", codigoTabelaReferencia=tab, codigoTipoVeiculo=1, codigoMarca=cod)["Anos"]
    for ano in ANOS:
        lst = []
        for a in anos:
            if a["Value"].split("-")[0] != str(ano):
                continue
            comb = a["Value"].split("-")[1]
            r = f.post("ConsultarModelosAtravesDoAno", codigoTipoVeiculo=1, codigoTabelaReferencia=tab, codigoMarca=cod,
                       ano=a["Value"], codigoTipoCombustivel=comb, anoModelo=ano)
            if isinstance(r, list):
                lst += [(m["Label"], m["Value"], comb) for m in r]
        versoes[(marca, ano)] = lst
    print(f"{marca}: {len(versoes[(marca, 32000)])} versões 0 km, {len(versoes[(marca, 2023)])} versões 2023", flush=True)

linhas = []
for nome, ms, rx, cat in FAMILIAS:
    rxc = re.compile(r"^(?:" + rx + r")", re.I)
    for ano in ANOS:
        vals = []
        for marca in ms:
            for label, cod, comb in versoes[(marca, ano)]:
                if not rxc.match(label.strip()):
                    continue
                v = f.post("ConsultarValorComTodosParametros", codigoTabelaReferencia=tab, codigoMarca=marcas[marca],
                           codigoModelo=cod, codigoTipoVeiculo=1, anoModelo=ano, codigoTipoCombustivel=comb,
                           tipoVeiculo="carro", modeloCodigoExterno="", tipoConsulta="tradicional")
                if isinstance(v, dict) and v.get("Valor"):
                    vals.append((brl(v["Valor"]), label.strip(), v.get("CodigoFipe", ""), v.get("MesReferencia", "").strip()))
        if vals:
            vals.sort()
            lo, hi = vals[0], vals[-1]
            linhas.append([nome, cat, "0 km" if ano == 32000 else str(ano), len(vals), round(lo[0]), lo[1], lo[2],
                           round(hi[0]), hi[1], hi[2], lo[3]])
        else:
            linhas.append([nome, cat, "0 km" if ano == 32000 else str(ano), 0, "", "sem versão na FIPE", "", "", "", "", ""])
        print(f"  {nome} {ano}: {len(vals)} versões" + (f", R$ {vals[0][0]:,.0f} a R$ {vals[-1][0]:,.0f}" if vals else ""), flush=True)
with open(sys.argv[2], "w", encoding="utf-8-sig", newline="") as fo:
    w = csv.writer(fo, delimiter=";")
    w.writerow(["modelo", "categoria", "ano_modelo", "versoes", "preco_min", "versao_mais_barata", "codigo_fipe_min",
                "preco_max", "versao_mais_cara", "codigo_fipe_max", "mes_referencia"])
    w.writerows(linhas)
print("ok ->", sys.argv[2])
