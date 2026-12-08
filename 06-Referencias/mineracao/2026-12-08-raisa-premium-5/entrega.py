import json, csv
lote = json.load(open("lote.json", encoding="utf-8"))
C3 = "2 × R$ 153.014,06 = R$ 306.028,12"
C2 = "2 × R$ 125.690,12 = R$ 251.380,24"
CG = "2 × R$ 163.943,64 = R$ 327.887,28"
H = "banco: 2026-11-27-brutos-premium-200k-1m/hd/"
D = [
 (C3,"13%","R$ 299.900 (RAM 2500 Laramie 6.7 diesel 2019, anúncio da GrandPrix na Meta, 2991289487900614)","RAM 2500 branca: frente, roda, lateral, emblema RAM e traseira.","A picape que domina qualquer estrada 🛻","#ram2500 #ramlaramie #picape","banco: 2026-11-27-cronograma-perfil-veiculos-200k-1m/PARA-ANALISAR/2-novos-cortados-sem-edicao/07-A-ram-2500-laramie-6-7-diesel-2019-299mil.mp4"),
 (C3,"19%","R$ 299.900 (BMW X5 xDrive45e M Sport 2022, anúncio da GrandPrix na Meta, 29788931044038213)","X5 branca: grade, farol, lateral, roda e traseira.","O SUV grande da BMW 🤍","#bmwx5 #bmwmsport #bmw",H+"r1-47-29788931044038213.mp4 (Meta 29788931044038213)"),
 (C2,"13%","R$ 249.900 (Audi e-tron Sportback Performance 2022, anúncio da GrandPrix na Meta, 29081160231554493)","e-tron Sportback: frente, lanterna inteira acesa, traseira e roda.","100% elétrico e com cara de cupê ⚡","#audietron #etronsportback #carroeletrico",H+"r1-52-29081160231554493.mp4 (Meta 29081160231554493)"),
 (C2,"19%","R$ 249.890 (BMW X1 X Line, anúncio da Gatti Veículos na Meta, 1451692639837108)","X1 X Line: lanterna, roda, lateral e detalhes.","Compacto por fora, completo por dentro ✨","#bmwx1 #bmw #suv",H+"r2-58-1451692639837108.mp4 (Meta 1451692639837108)"),
 (CG,"15%","R$ 320.000 (Mercedes-AMG GLC 43 2017/2018, anúncio da Avantgarde Motors na Meta, 968707959275361)","GLC 43 preto no estúdio: frente, volta pela lateral e traseira com lanterna acesa.","AMG preto, do jeito que tem que ser 🖤","#glc43 #mercedesamg #mercedes",H+"r1-18-968707959275361.mp4 (Meta 968707959275361)"),
]
BASE = "#consorcio #consorciodeveiculos #carros #carropremium #planejamento #raisaconsorcio"
md = ["# Raisa (@raisa_consorcio): lote premium 5, 5 Reels de carro de 15 a 20 s (08/12/2026)", "",
 "Pedido: mais 5 modelos diferentes, com a chamada final \"Chama no link da bio!!!\" (vale para todos os próximos vídeos).",
 "Faixa: entrada de R$ 40 a 90 mil e parcela de R$ 3 a 5 mil. Tabela Alpha 4659 (HP1), lance de 13% a 19% da carta.",
 "Nenhum carro, entrada ou parcela repete os lotes 2, 3 e 4.",
 "Limpeza: logo de loja tirado da RAM (frente e traseira), da X5 (própria e de carros ao fundo, placa ao fundo), da e-tron (frente e traseira) e do GLC (plaqueta e letreiro da tampa).",
 "Descartada: RAM 1500 (r1-34), por placa da loja na parede, logo VW e tapete com marca.", ""]
rows = []
for i, (p, d) in enumerate(zip(lote, D), 1):
    carta, lance, preco, cenas, abre, tags, orig = d
    e, par = p["pilulas"]; cta = " ".join(p["cta"])
    leg = f"{abre}\n\n{p['modelo']} pelo consórcio:\n✅ {e}\n✅ {par}\n\n{cta}\n\nVídeo ilustrativo. Valores de simulação com lance de {lance} da carta, sujeitos a análise e às regras do grupo. Contemplação por sorteio ou lance, sem data garantida. Sem juros, com taxa de administração.\n\n{BASE} {tags}"
    arq = p["saida"].split("raisa-premium-5/")[1]
    md += [f"## {i:02d}. {p['modelo']}", "", f"- Preço de referência: {preco}", f"- Carta: {carta} | lance {lance}",
           f"- Cenas: {cenas}", f"- {e} | {par}", f"- Chamada: {cta}", f"- Arquivo: {arq}", f"- Original: {orig}", "", "Legenda pronta:", "```", leg, "```", ""]
    rows.append([f"{i:02d}", p["modelo"], preco, carta, lance, e, par, cta, arq])
open("ENTREGA.md", "w", encoding="utf-8").write("\n".join(md))
with open("planilha.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter=";"); w.writerow(["n","modelo","preco_referencia","carta","lance","entrada","parcela","chamada","arquivo"]); w.writerows(rows)
