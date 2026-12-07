import json, csv
lote = json.load(open("lote.json", encoding="utf-8"))
D = [
 ("2 × R$ 114.760,55 = R$ 229.521,10","15%","R$ 225.900 (anúncio de loja na Meta, Discovery Sport 2023; Meta 1676938163805399)",
  "Discovery Sport vermelho entre árvores: frente em ângulo, volta pela lateral e traseira.","SUV britânico para a família aventureira 🌿","#discoverysport #landrover #suvpremium","aprovados/a-land-rover-discovery-sport-2023.mp4 (Meta 1676938163805399)"),
 ("2 × R$ 131.154,91 = R$ 262.309,82","16%","R$ 259.900 (anúncio de loja na Meta, C300 Coupé 2020; Meta 1777587180005259)",
  "C300 Coupé prata: lateral, retrovisor, maçaneta, farol e traseira no showroom claro.","Coupé alemão com linhas de esportivo ✨","#mercedesc300 #mercedesbenz #coupe","aprovados/b-mercedes-c300-coupe-2020.mp4 (Meta 1777587180005259)"),
 ("2 × R$ 125.690,12 = R$ 251.380,24","15%","R$ 249.990 (Macan 2.0 Turbo 2018, anúncio da Loja Infinity Car na Meta, 1183847490634361)",
  "Macan azul: chegada pela rua, brasão, roda, escapamento e frente.","O SUV da Porsche para usar todo dia 🏁","#porschemacan #porsche #suvesportivo","aprovados/c-porsche-macan.mp4 (Meta 1113683451154595)"),
 ("2 × R$ 109.295,76 = R$ 218.591,52","22%","R$ 209.900 (Camaro 2SS 2013, anúncio da JHOW V8 na Meta, 30195006786754693)",
  "Camaro amarelo no pôr do sol: lateral, frente, capô aberto com o V8 e afastamento.","O ronco do V8 que todo mundo reconhece 🔥","#camaro #camaross #chevrolet","aprovados/e-chevrolet-camaro-ss.mp4 (Meta 1686363632959259)"),
 ("2 × R$ 114.760,55 = R$ 229.521,10","19%","R$ 229.000 (XC60 T8 Plus 2022/2023, anúncio da R1 Automotive na Meta, 1319177540301881)",
  "XC60 cinza ao sol: frente, volta completa pela traseira e lateral.","SUV sueco com conforto e segurança de sobra 🛡️","#volvoxc60 #volvo #suvpremium","aprovados/f-volvo-xc60.mp4 (TikTok @specialcar.bh 7382229868844453125)"),
 ("2 × R$ 125.690,12 = R$ 251.380,24","18%","R$ 249.990 (S10 LTZ diesel 2026, anúncio de loja; banco de brutos)",
  "S10 LTZ cinza: frente, farol, roda, emblemas e interior.","Picape zero, diesel e completa 🛻","#s10 #chevrolets10 #picape","aprovados/g-chevrolet-s10-ltz.mp4 (banco 2026-11-27-brutos-carros-120-250k)"),
 ("2 × R$ 120.225,33 = R$ 240.450,66","17%","R$ 239.900 (Cayenne 3.6 V6 2015/2016, 90.000 km, anúncio no Webmotors)",
  "Cayenne preto entre pinheiros: frente, traseira, lateral e painel.","Luxo, conforto e o DNA esportivo da Porsche 🖤","#porschecayenne #porsche #suvdeluxo","aprovados/h-porsche-cayenne.mp4 (TikTok @autoalpha__ 7689870001896983826)"),
 ("2 × R$ 114.760,55 = R$ 229.521,10","21%","R$ 229.500 (o mesmo X6 M 2016, legenda do vídeo da @gpdmotors)",
  "BMW X6 M preto: volta pela lateral, roda, saída de ar e farol.","O SUV cupê com alma de esportivo 💥","#bmwx6 #bmwx6m #bmw","aprovados/i-bmw-x6-m.mp4 (TikTok @gpdmotors 7696897067448339728)"),
 ("1 × R$ 163.943,64","21%","R$ 159.990 (A5 Sportback 2018/2019, anúncio da JHOW CAR na Meta, 29748145794815419)",
  "A5 Sportback branco à noite: faróis acesos, frente e lateral.","Elegância de cupê com praticidade de 4 portas 🌙","#audia5 #audia5sportback #audi","aprovados/j-audi-a5-sportback.mp4 (Meta 29748145794815419)"),
 ("2 × R$ 87.436,61 = R$ 174.873,22","24%","R$ 170.000 (XC90 T6 Momentum 7 lugares, anúncio da FA Imports na Meta, 1752695303110369)",
  "XC90 branco chegando de frente, depois close passando pela lateral até a lanterna.","Sete lugares com o luxo sueco 🤍","#volvoxc90 #volvo #suv7lugares","tiktok-videos/7714619594362670343.mp4 (TikTok @carfolk.ltd)"),
]
BASE = "#consorcio #consorciodeveiculos #carros #carropremium #planejamento #raisaconsorcio"
md = ["# Raisa (@raisa_consorcio): lote premium 3, 10 Reels de carro de 15 a 20 s (07/12/2026)", "",
 "Pedido: vídeos de 15 a 20 s mostrando mais o carro, sem logo de loja e sem placa. Mesmo visual do lote 2 (laranja, off-white e preto, sem música).",
 "Nenhum carro, entrada, parcela ou chamada repete os lotes 1 e 2. Valores: tabela Alpha 4659 (HP1), lance de 15% a 24% da carta; acima de R$ 163.943 são 2 cartas.",
 "Limpeza: textos queimados cortados no enquadramento (X6 M, A5, XC90); plaquetas de loja tampadas (Camaro, XC60, S10, A5, Discovery); placas de fundo desfocadas no XC90 (primeiros 6 s).", ""]
rows = []
for i, (p, d) in enumerate(zip(lote, D), 1):
    carta, lance, preco, cenas, abre, tags, orig = d
    e, par = p["pilulas"]; cta = " ".join(p["cta"])
    leg = f"{abre}\n\n{p['modelo']} pelo consórcio:\n✅ {e}\n✅ {par}\n\n{cta}\n\nVídeo ilustrativo. Valores de simulação com lance de {lance} da carta, sujeitos a análise e às regras do grupo. Contemplação por sorteio ou lance, sem data garantida. Sem juros, com taxa de administração.\n\n{BASE} {tags}"
    arq = p["saida"].split("raisa-premium-3/")[1]
    md += [f"## {i:02d}. {p['modelo']}", "", f"- Preço de referência: {preco}", f"- Carta: {carta} | lance {lance}",
           f"- Ideia de cenas: {cenas}", f"- {e} | {par}", f"- Chamada exclusiva: {cta}", f"- Arquivo: {arq}", f"- Original: {orig}", "", "Legenda pronta:", "```", leg, "```", ""]
    rows.append([f"{i:02d}", p["modelo"], preco, carta, lance, e, par, cta, arq])
open("ENTREGA.md", "w", encoding="utf-8").write("\n".join(md))
with open("planilha.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter=";"); w.writerow(["n","modelo","preco_referencia","carta","lance","entrada","parcela","chamada","arquivo"]); w.writerows(rows)
