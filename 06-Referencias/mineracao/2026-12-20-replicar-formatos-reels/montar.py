"""Calcula os valores pelas contas do cofre (nada de cabeça) e monta lote.json para fazer.py.
Carros: contas_4504.py de 10-Trabalho/2026-12-20-carros-300k-samuel-planeja (médio 4504 / curto 4659), preço = FIPE dez/26
já usada naquele lote (LEIA-ME de lá). Imóveis: contas_imovel.py de 10-Trabalho/2026-12-20-imoveis-1a5mi-samuel-tanan,
preço = texto do anúncio (LEIA-ME de lá). Centavos cortados como nos lotes (R$ 59.461,08 -> R$ 59.461)."""
import json, sys, importlib.util
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
T = Path(__file__).resolve().parent; TR = T.parent


def carregar(nome, arq):
    s = importlib.util.spec_from_file_location(nome, arq); m = importlib.util.module_from_spec(s)
    sys.path.insert(0, str(Path(arq).parent)); s.loader.exec_module(m); return m


C = carregar("contas_4504", TR / "2026-12-20-carros-300k-samuel-planeja" / "contas_4504.py")
I = carregar("contas_imovel", TR / "2026-12-20-imoveis-1a5mi-samuel-tanan" / "contas_imovel.py")
r = lambda v: C.reais(v).rsplit(",", 1)[0]
m = lambda v: f"{int(v):,}".replace(",", ".")

carros = {"defender": ("Land Rover Defender 90 HSE 2024", 567707, "FIPE dez/26 Defender 90 D300 HSE Diesel (Híbr.) 2024"),
          "911": ("Porsche 911 Carrera S 2025", 1026098, "FIPE dez/26 911 Carrera S Coupe 3.0 (991/992) 2025"),
          "g63": ("Mercedes-AMG G 63 Brabus 2019", 1488319, "FIPE dez/26 usada no lote 19/12 (lista-20.md, item 03)")}
imoveis = {"praia": ("Casa pé na areia com piscina e rooftop", 1500000, "lote 20/12 item 04"),
           "piscina": ("Casa com piscina aquecida em lote de 400 m²", 1200000, "lote 20/12 item 20"),
           "terrea": ("Casa térrea de 200 m² com piscina aquecida", 1690000, "lote 20/12 item 13"),
           "sobrado": ("Sobrado com 4 suítes e piscina aquecida", 2000000, "lote 20/12 item 17")}
V = {}
for k, (nome, preco, fonte) in carros.items():
    p, c = C.plano(preco), C.plano_curto(preco)
    V[k] = {"nome": nome, "preco": preco, "fonte_preco": fonte,
            "medio": {"cartas": p["cartas"], "credito_total": r(p["credito_total"]), "entrada": r(p["entrada"]), "parcela": r(p["parcela"])},
            "curto": {"cartas": c["cartas"], "credito_total": r(c["credito_total"]), "primeira": r(c["primeira"]), "lance_bolso": r(c["lance_bolso"]), "depois": r(c["depois"])}}
for k, (nome, preco, fonte) in imoveis.items():
    p = I.plano(preco)
    V[k] = {"nome": nome, "preco": preco, "fonte_preco": fonte, "cotas": p["cotas"], "credito": m(p["credito"]), "antes": m(p["parcela_antes"]),
            "medio": {"cotas_lance": p["medio"]["cotas_lance"], "lance": m(p["medio"]["lance"]), "depois": m(p["medio"]["depois"])},
            "curto": {"lance": m(p["curto"]["lance"]), "depois": m(p["curto"]["depois"])}}
json.dump(V, open(T / "valores.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

S20 = TR / "2026-12-20-carros-300k-samuel-planeja" / "tampar"
IM = TR / "2026-12-20-imoveis-1a5mi-samuel-tanan" / "tampar"
MUS = "C:/Users/Samuel/Documents/MOVECON-Claude/_arquivo-grok/movecon/criativos/musica/2026-11-02/"
FUNK, CALMA = MUS + "miromaxmusic-stylish-funk-smooth-party-no-copyright-620664.mp3", MUS + "itswatr-ever-flowing-12277.mp3"
PLANEJA, TANAN = "@samuel.planeja", "Samuel Tanan | Crédito para imóveis"
d, n9, g, pr, pi, te, so = V["defender"], V["911"], V["g63"], V["praia"], V["piscina"], V["terrea"], V["sobrado"]

leg05 = [(0.0, "O imóvel na planta"), (1.0, "ele é muito simples"), (2.0, "é muito fácil"), (2.5, "de você comprar"), (3.5, "é muito pouca"),
         (4.0, "burocracia"), (4.5, "Eu hoje faço isso"), (5.5, "pô, quantos imóveis"), (6.5, "eu tenho pra ficar pronto"), (7.5, "eu tenho o número"),
         (8.5, "de carta de consórcio"), (9.5, "porque aí"), (10.0, "se ficar pronto"), (10.5, "eu posso usar"), (11.0, "carta de consórcio, né"),
         (12.5, "sair na carta de consórcio"), (13.5, "eu posso"), (14.0, "Então eu já criei"), (15.0, "toda uma arquitetura"), (16.0, "um ecossistema"),
         (17.0, "e aí eu vou"), (17.5, "fazendo o negócio todo"), (18.5, "parar de pé"), (19.0, "Então hoje"), (19.5, "eu pago meus imóveis"),
         (21.0, "com o dinheiro"), (21.5, "dos meus aluguéis"), (22.5, "com o próprio dinheiro"), (23.0, "dos aluguéis"), (23.5, "aí eu tenho os consórcios"),
         (24.5, "por trás"), (26.0, "E aí eu já vou"), (26.5, "conseguindo fazer"), (27.0, "o meu próprio"), (28.0, "patrimônio"), (28.5, "sustentar"),
         (29.0, "o crescimento dele")]
leg07 = [(0.0, "Eu tenho consórcio"), (1.0, "o que cê acha sobre consórcio?"), (2.5, "Consórcio, cara"), (3.5, "é a melhor opção que existe"),
         (5.5, "é a melhor opção que tem"), (6.5, "pra você não pagar juros"), (8.0, "Mas ainda não contemplei"), (9.0, "ainda não dei lance"),
         (10.0, "É isso"), (10.5, "só que o consórcio"), (11.0, "você tem que"), (12.5, "tem que ser algo programado"), (14.5, "Por exemplo"),
         (15.0, "eu vou comprar uma G63"), (16.0, "pra minha esposa"), (17.0, "vou dar pra ela uma G63"), (19.0, "O ano que vem"),
         (20.0, "eu já tô me programando"), (21.5, "com consórcio agora"), (22.5, "pra o ano que vem"), (24.0, "que eu vou mudar"),
         (24.5, "eu quero dar uma G63 pra ela"), (26.0, "vou usar um consórcio"), (27.5, "eu já tô fazendo algo programado"),
         (29.5, "E qual é essa programação"), (30.5, "pra galera aprender?"), (31.0, "É normalmente"), (31.5, "a programação que eu faço"),
         (32.5, "é o seguinte"), (33.5, "Cara"), (34.0, "você começa a pagar agora"), (35.0, "você tem que ter"), (35.5, "pelo menos 50% do valor"),
         (37.5, "pra poder dar o lance"), (38.5, "que aí vai sair"), (40.0, "Então você tem lá 50%"), (41.0, "Pô, tô com 50% do valor"),
         (42.0, "então vou me programar aqui"), (43.5, "6 meses"), (44.5, "pra ter 50% do valor"), (46.0, "daqui 6 meses"), (47.0, "eu vou dar um lance"),
         (48.0, "pra pegar a outra metade"), (49.5, "Então eu vou financiar"), (50.0, "meio que metade"), (51.0, "com metade à vista"),
         (52.5, "então eu tô fazendo"), (53.0, "algo programado")]

lote = [
 {"n": "01", "slug": "truque-favorito-defender-medio-samuel-planeja", "tipo": "lista", "estilo": "bia", "conta": PLANEJA,
  "fonte": str(S20 / "20" / "tampado.mp4"), "de": 0.0, "dur": 8.0, "musica": FUNK, "musica_de": 20.0, "y": 930, "selo": PLANEJA,
  "titulo": "MEU TRUQUE FAVORITO NO CONSÓRCIO",
  "linhas": ["Escolhi a Defender 90 HSE 2024.", f"Somei {d['medio']['cartas']} cartas de crédito.",
             f"Começo com entrada de R$ {d['medio']['entrada']}.", f"Depois, parcelas de R$ {d['medio']['parcela']}.",
             "Ofereço o lance fixo da própria carta.", "Contemplou, compro o carro à vista.", "Planejamento a médio prazo.", "",
             "Comente DEFENDER.", "Que te mostro como fazer."]},
 {"n": "02", "slug": "breaking-news-casa-praia-curto-samuel-tanan", "tipo": "breaking", "conta": TANAN,
  "fonte": str(IM / "04" / "tampado.mp4"), "de": 4.4, "dur": 8.0, "musica": CALMA, "musica_de": 10.0, "y": 760, "selo": TANAN,
  "titulo": "\u201cO HACK DO IMÓVEL À VISTA\u201d",
  "linhas": ["Casa pé na areia de R$ 1,5 milhão.", f"Somando {pr['cotas']} cotas de crédito:",
             f"parcelas de R$ {pr['antes']} antes de contemplar.", f"Lance do próprio bolso de R$ {pr['curto']['lance']}",
             "para sair mais rápido.", f"Depois, parcelas de R$ {pr['curto']['depois']}.", "Compra à vista, sem financiamento.",
             "Fuja da manada.", "", "Comente PRAIA"]},
 {"n": "03", "slug": "como-planejar-casa-1-2-mi-medio-samuel-tanan", "tipo": "serif", "conta": TANAN,
  "fonte": str(IM / "20" / "tampado.mp4"), "de": 0.0, "dur": 8.0, "musica": CALMA, "musica_de": 60.0, "y": 760, "selo": TANAN,
  "linhas": ["Como planejar uma casa", "de R$ 1,2 milhão com", f"parcelas de R$ {pi['antes']}"]},
 {"n": "04", "slug": "meu-hack-porsche-911-curto-samuel-planeja", "tipo": "lista", "estilo": "gabrielly", "conta": PLANEJA,
  "fonte": str(S20 / "09" / "tampado.mp4"), "de": 0.0, "dur": 15.3, "musica": FUNK, "musica_de": 100.0, "y": 940, "selo": PLANEJA,
  "titulo": "Meu hack no consórcio", "tam_titulo": 46, "tam": 36, "gap_titulo": 26,
  "linhas": ["Escolhi o Porsche 911 Carrera S 2025.", f"Somei {n9['curto']['cartas']} cartas de crédito.",
             f"Pago a 1ª parcela de R$ {n9['curto']['primeira']}.", f"Dou lance do próprio bolso de R$ {n9['curto']['lance_bolso']}",
             "para sair mais rápido.", "Contemplou, compro o 911 à vista", f"e sigo com parcelas de R$ {n9['curto']['depois']}.",
             "Planejamento a curto prazo.", "Comente 911.", "Que te mostro como fazer."]},
 {"n": "05", "slug": "famoso-patrimonio-imoveis-medio-samuel-tanan", "tipo": "famoso", "conta": TANAN,
  "fonte": str(next((T / "originais").glob("05-*.mp4"))), "recorte": "720:485:0:0", "topo": 728, "faixa_h": 200, "dur": 30.0,
  "baixo": str(IM / "17" / "tampado.mp4"), "baixo_y": 500, "vel_baixo": 1.0, "cor": (250, 196, 0),
  "titulo": ["A ESTRATÉGIA PARA EXPANDIR", "O PATRIMÔNIO COM CARTA DE CRÉDITO"],
  "valores": [["Parcelas de ", f"R$ {so['antes']}"], ["Lance de ", f"R$ {so['medio']['lance']}"], ["Depois de contemplar ", f"R$ {so['medio']['depois']}"]],
  "etiquetas": ["Imóvel de R$ 2.000.000", TANAN], "faixa_baixo": "Médio prazo com recursos próprios", "legenda": leg05},
 {"n": "06", "slug": "truque-favorito-casa-1-69-mi-medio-samuel-tanan", "tipo": "cartao", "conta": TANAN,
  "fonte": str(IM / "13" / "tampado.mp4"), "de": 9.0, "dur": 9.0, "musica": CALMA, "musica_de": 110.0, "y": 1080, "selo": TANAN,
  "titulo": "MEU TRUQUE FAVORITO NO CONSÓRCIO:",
  "linhas": [[["Escolho um imóvel de ", 0], ["R$ 1.690.000", 1]], [["Somo ", 0], [f"{te['cotas']} cotas", 1], [" de crédito", 0]],
             [["Começo pagando ", 0], [f"R$ {te['antes']}", 1], [" por mês", 0]],
             [["Dou ", 0], ["lance do próprio bolso", 1], [f" em {te['medio']['cotas_lance']} cotas", 0]],
             [["Lance de ", 0], [f"R$ {te['medio']['lance']}", 1], [", o resto no sorteio", 0]],
             [["Contemplou: compro o imóvel ", 0], ["à vista", 1]], [["Depois, parcelas de ", 0], [f"R$ {te['medio']['depois']}", 1]]]},
 {"n": "07", "slug": "famoso-estrategia-g63-curto-samuel-planeja", "tipo": "famoso", "conta": PLANEJA,
  "fonte": str(next((T / "originais").glob("07-*.mp4"))), "recorte": "1080:728:0:0", "topo": 728, "faixa_h": 200, "dur": 54.4,
  "baixo": str(TR / "2026-12-19-20-carros-300k-samuel-planeja" / "tampar" / "03" / "tampado.mp4"), "baixo_y": 600, "vel_baixo": 1.0, "cor": (226, 30, 45),
  "titulo": ["A ESTRATÉGIA DO CONSÓRCIO", "PARA CARROS DE ALTO PADRÃO"],
  "valores": [["1ª parcela de ", f"R$ {g['curto']['primeira']}"], ["Lance de ", f"R$ {g['curto']['lance_bolso']}"], ["Parcelas de ", f"R$ {g['curto']['depois']}"]],
  "etiquetas": [g["nome"], PLANEJA], "faixa_baixo": "Planejamento a curto prazo", "legenda": leg07},
]
for c in lote:
    if "legenda" in c:
        c["legenda"] = [list(x) for x in c["legenda"]]
json.dump(lote, open(T / "lote.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(V, ensure_ascii=False, indent=1))
