"""Gera apps/web/src/features/simulacao/tabelas.ts a partir do resumo das tabelas da Alpha.

Automóveis: as 7 de sempre. Pesados: família S2003/U2011. Imóveis: família S1005/S1007/A1008
(decisão do Samuel em 03/12/2026: as famílias que têm grupo de 30% e de 50%).
Desde 05/12/2026 (Samuel) entram também a 4052 (imóvel M7) e a 4169 (pesados M4);
caiu a regra de 22/10 que tirava 4051, 4052, 4168 e 4169.
"""
import re
import sys
from pathlib import Path

RESUMO = Path(r"C:\Users\Samuel\Documents\MOVECON-Claude\07-Ferramentas\tabelas\resumo-tabelas-alpha-2026-10-22.md")
SAIDA = Path(r"C:\projetos-incluo\crmcons-rcio\apps\web\src\features\simulacao\tabelas.ts")

SEGMENTOS = {
    "auto": [4659, 4554, 4543, 4541, 4539, 4509, 4508],
    "pesado": [4504, 4420, 4414, 4169, 4167, 4078, 4076],
    "imovel": [4074, 4072, 4068, 4064, 4060, 4056, 4052],
}

texto = RESUMO.read_text(encoding="utf-8")
secoes = re.split(r"^#### ", texto, flags=re.M)[1:]


def num(s: str) -> float:
    return float(s.replace("R$", "").strip().replace(".", "").replace(",", "."))


tabelas = {}
for s in secoes:
    m = re.match(r"MOVECON (\d) · tabela (\d{4})", s)
    if not m:
        continue
    movecon, numero = int(m.group(1)), int(m.group(2))
    cab = re.search(r"^\| Crédito \| 1ª parcela \| 2ª a (\d+)ª \((\d+)x\) \| (\d+)ª a (\d+)ª \((\d+)x\) \|", s, re.M)
    assert cab, numero
    ate1, qtd1, ini2, prazo, qtd2 = map(int, cab.groups())
    assert ini2 == ate1 + 1 and 1 + qtd1 + qtd2 == prazo, numero
    linhas = []
    for l in re.findall(r"^\| (R\$ [\d.,]+) \| (R\$ [\d.,]+) \| (R\$ [\d.,]+) \| (R\$ [\d.,]+) \|", s, re.M):
        linhas.append([num(x) for x in l])
    assert linhas, numero
    creditos = [l[0] for l in linhas]
    assert creditos == sorted(creditos), f"créditos fora de ordem em {numero}"
    tabelas[numero] = dict(movecon=movecon, numero=numero, prazo=prazo, ate1=ate1, qtd1=qtd1, qtd2=qtd2, linhas=linhas)

for seg, nums in SEGMENTOS.items():
    for n in nums:
        assert n in tabelas, n


def fmt(v: float) -> str:
    return f"{v:.2f}"


def bloco(seg: str) -> str:
    out = []
    for n in SEGMENTOS[seg]:
        t = tabelas[n]
        nome = "Hiper 1" if t["movecon"] == 1 else f"MOVECON {t['movecon']}"
        out.append("  {")
        out.append(f"    movecon: {t['movecon']},")
        out.append(f"    numero: {n},")
        out.append(f"    nome: '{nome}',")
        out.append(f"    prazo: {t['prazo']},")
        out.append(f"    ateBloco1: {t['ate1']},")
        out.append(f"    qtdBloco1: {t['qtd1']},")
        out.append(f"    qtdBloco2: {t['qtd2']},")
        out.append("    linhas: [")
        for l in t["linhas"]:
            out.append("      [" + ", ".join(fmt(x) for x in l) + "],")
        out.append("    ],")
        out.append("  },")
    return "\n".join(out)


ts = f"""// Tabelas da Alpha (marca MOVECON). Arquivo GERADO por gerar_tabelas.py a partir de
// MOVECON-Claude/07-Ferramentas/tabelas/resumo-tabelas-alpha-2026-10-22.md
// (PDFs escaneados, conferidos célula por célula). Valores exatos, sem arredondar.
// Linha = [crédito, 1ª parcela, parcela do 1º bloco, parcela do 2º bloco].
// Pesados = família S2003/U2011 e imóveis = família S1005/S1007/A1008, as que têm
// grupo de 30% e de 50% (Samuel, 03/12/2026). Imóvel M7 (4052) e
// pesados M4 (4169) voltaram em 05/12/2026 (Samuel).

export interface Tabela {{
  movecon: number;
  numero: number;
  nome: string;
  prazo: number; // meses
  ateBloco1: number; // o 1º bloco vai da 2ª até esta parcela
  qtdBloco1: number;
  qtdBloco2: number;
  linhas: Array<[number, number, number, number]>;
}}

export type Segmento = 'auto' | 'pesado' | 'imovel';

export interface InfoSegmento {{
  rotulo: string;
  descricao: string;
  grupos30: string;
  grupos50: string;
  tabelas: Tabela[]; // do Hiper 1 até a maior MOVECON
}}

const AUTOS: Tabela[] = [
{bloco('auto')}
];

const PESADOS: Tabela[] = [
{bloco('pesado')}
];

const IMOVEIS: Tabela[] = [
{bloco('imovel')}
];

export const SEGMENTOS: Record<Segmento, InfoSegmento> = {{
  auto: {{
    rotulo: 'Automóvel',
    descricao: 'Carros e motos',
    grupos30: 'grupos 0030 e 0031',
    grupos50: 'grupos A0032 e U2010',
    tabelas: AUTOS,
  }},
  pesado: {{
    rotulo: 'Pesados',
    descricao: 'Caminhões, tratores e máquinas',
    grupos30: 'grupo S2003',
    grupos50: 'grupo U2011',
    tabelas: PESADOS,
  }},
  imovel: {{
    rotulo: 'Imóvel',
    descricao: 'Casa, apartamento, terreno e construção',
    grupos30: 'grupo S1007',
    grupos50: 'grupos A1008 e S1005',
    tabelas: IMOVEIS,
  }},
}};
"""
antigo = SAIDA.read_text(encoding="utf-8")
SAIDA.write_text(ts, encoding="utf-8", newline="\n")

# Confere: tudo o que já estava no ar continua igual; só entram linhas novas.
norm = lambda s: ", ".join(f"{float(x):.2f}" for x in s.split(","))
linhas_antigas = [norm(a) for a in re.findall(r"^\s+\[([\d., ]+)\],$", antigo, re.M)]
linhas_novas = [", ".join(fmt(x) for x in l) for nums in SEGMENTOS.values() for n in nums for l in tabelas[n]["linhas"]]
iguais = all(l in linhas_novas for l in linhas_antigas)
print("linhas antes:", len(linhas_antigas), "depois:", len(linhas_novas))
for seg, nums in SEGMENTOS.items():
    for n in nums:
        t = tabelas[n]
        print(seg, n, f"M{t['movecon']}", f"{t['prazo']} meses", f"{len(t['linhas'])} cartas",
              f"R$ {t['linhas'][0][0]:,.2f} a R$ {t['linhas'][-1][0]:,.2f}", f"blocos 2-{t['ate1']} / {t['ate1']+1}-{t['prazo']}")
print("tudo o que estava no ar continua igual:", iguais)
sys.exit(0 if iguais else 1)
