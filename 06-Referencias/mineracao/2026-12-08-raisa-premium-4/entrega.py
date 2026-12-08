import json, csv
lote = json.load(open("lote.json", encoding="utf-8"))
C1 = "2 × R$ 153.014,06 = R$ 306.028,12"
C2 = "2 × R$ 147.549,27 = R$ 295.098,54"
CX = "2 × R$ 114.760,55 = R$ 229.521,10"
CJ = "2 × R$ 142.084,49 = R$ 284.168,98"
CF = "3 × R$ 125.690,12 = R$ 377.070,36"
P1 = "R$ 299.990 (Cayenne 2019 V6, anúncio da GrandPrix na Meta, 4291188974511705)"
P2 = "R$ 288.900 (Cayenne 2019, anúncio da Strutura na Meta, 1143751154797361)"
P3 = "R$ 299.800 (Cayenne V6 3.0 2019, legenda do TikTok @andycarmultimarcas 7675485351770737938)"
PX = "R$ 229.500 (X6 M 2016, legenda do vídeo da @gpdmotors, TikTok 7696897067448339728)"
PJ = "R$ 275.900 (F-Pace 3.0 2021, anúncio da Santos Autos na Meta, 1027796172994247)"
PF = "R$ 375.000 (F-150 V8 usada, anúncio na Meta 1164895949591634)"
D = [
 (C1,"16%",P1,"Cayenne Coupé cinza: farol, brasão, roda, lanterna e lateral.","O Porsche com linhas de cupê 🖤","#cayennecoupe #porschecayenne #porsche","meta-videos/1026880983776039.mp4 (Meta 1026880983776039)"),
 (C2,"12%",P2,"Cayenne E-Hybrid azul-escuro no estúdio: frente, lateral e roda.","Esportivo e híbrido no mesmo SUV ⚡","#cayenneehybrid #porschecayenne #hibrido","meta-videos/1824166645565204.mp4 (Meta 1824166645565204)"),
 (C1,"20%",P3,"Cayenne Turbo S preto: traseira e escapamento em destaque.","O ronco que faz qualquer um virar o pescoço 🔥","#cayenneturbo #porschecayenne #porsche","tiktok-videos/7031266149887167745.mp4 (TikTok @porsche.azerbaijan)"),
 (C2,"20%",P2,"Cayenne por dentro: volante, painel, teto solar e bancos vermelhos.","Um interior que fala por si 🍷","#porschecayenne #interior #porsche","tiktok-videos/7214595303234669829.mp4 (TikTok 7214595303234669829)"),
 (C1,"14%",P3,"Cayenne cinza: volta completa da frente até a traseira.","Cayenne completo, do farol à lanterna 🔘","#porschecayenne #porsche #suvdeluxo","tiktok-videos/7713273103413038344.mp4 (TikTok 7713273103413038344)"),
 (CX,"14%",PX,"X6 M Sport branco no showroom: frente, farol, lanterna, emblema e interior.","O SUV cupê com alma esportiva 🤍","#bmwx6 #bmwmsport #bmw","banco: 2026-12-03-brutos-carros-400k/aprovados/06-bmw-x6-xdrive40i-m-sport-2026-720mil.mp4"),
 (CX,"16%",PX,"X6 preto fosco com grade vermelha: frente, lanterna e detalhes.","Preto fosco e grade vermelha: presença total 🖤","#bmwx6 #bmw #suvcupe","banco: 2026-12-03-brutos-carros-400k/aprovados/13-bmw-x6-xdrive40i-black-vermilion-2022-490mil.mp4"),
 (CJ,"18%",PJ,"F-Pace grafite na orla: estrada, interior caramelo, porta e frente.","O SUV inglês de quem gosta de estilo 🌅","#jaguarfpace #jaguar #suvpremium","meta-videos/3572511286241635.mp4 (Meta 3572511286241635)"),
 (CF,"20%",PF,"F-150 vermelha: chegada, frente e grade em close.","Picape grande para quem pensa grande 🛻","#f150 #fordf150 #picape","meta-videos/1016512370390574.mp4 (Meta 1016512370390574)"),
 (CF,"18%",PF,"F-150 Lariat preta: frente, grade, interior e volta pela traseira.","Toda preta, alta e completa 🖤","#f150lariat #fordf150 #picape","tiktok-videos/7670220706755513614.mp4 (TikTok @bartowford)"),
]
BASE = "#consorcio #consorciodeveiculos #carros #carropremium #planejamento #raisaconsorcio"
md = ["# Raisa (@raisa_consorcio): lote premium 4, 10 Reels de carro de 15 a 20 s (08/12/2026)", "",
 "Pedido: Porsche Cayenne, Porsche Purosangue, BMW X6 M, Jaguar e Ford F-150. Mesmo estilo do lote 3 (aprovado), sem placa, sem logo de loja, sem pessoas, sem música.",
 "Faixa nova (Raisa, 07/12): entrada de R$ 40 a 90 mil e parcela de R$ 3 a 5 mil. Tabela Alpha 4659 (HP1), lance de 12% a 20% da carta.",
 "Purosangue ficou de fora: custa cerca de R$ 8 milhões e não cabe na faixa. As duas F-150 usam 3 cartas (preço de R$ 375.000): falta a Raisa confirmar se pode.",
 "Nenhum carro, entrada, parcela ou chamada repete os lotes 2 e 3.",
 "Limpeza: plaquetas de loja tampadas (Cayenne E-Hybrid, F-Pace, as duas X6); placas tampadas (F-150 vermelha, Cayenne cinza).", ""]
rows = []
for i, (p, d) in enumerate(zip(lote, D), 1):
    carta, lance, preco, cenas, abre, tags, orig = d
    e, par = p["pilulas"]; cta = " ".join(p["cta"])
    leg = f"{abre}\n\n{p['modelo']} pelo consórcio:\n✅ {e}\n✅ {par}\n\n{cta}\n\nVídeo ilustrativo. Valores de simulação com lance de {lance} da carta, sujeitos a análise e às regras do grupo. Contemplação por sorteio ou lance, sem data garantida. Sem juros, com taxa de administração.\n\n{BASE} {tags}"
    arq = p["saida"].split("raisa-premium-4/")[1]
    md += [f"## {i:02d}. {p['modelo']}", "", f"- Preço de referência: {preco}", f"- Carta: {carta} | lance {lance}",
           f"- Ideia de cenas: {cenas}", f"- {e} | {par}", f"- Chamada exclusiva: {cta}", f"- Arquivo: {arq}", f"- Original: {orig}", "", "Legenda pronta:", "```", leg, "```", ""]
    rows.append([f"{i:02d}", p["modelo"], preco, carta, lance, e, par, cta, arq])
open("ENTREGA.md", "w", encoding="utf-8").write("\n".join(md))
with open("planilha.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter=";"); w.writerow(["n","modelo","preco_referencia","carta","lance","entrada","parcela","chamada","arquivo"]); w.writerows(rows)
