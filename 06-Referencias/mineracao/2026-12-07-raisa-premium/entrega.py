import json, csv
lote = json.load(open("lote.json", encoding="utf-8"))
D = [  # carta, lance, preço/fonte, cenas, abertura da legenda, hashtags do modelo, original
 ("2 × R$ 98.366,18 = R$ 196.732,36","20%","R$ 189.990 (Jaecoo 7 Elite Híbrido, anúncio da Carrera Omoda Jaecoo na Meta)",
  "Jaecoo 7 preto na garagem: faróis acendendo, frente em ângulo baixo e lateral.","SUV híbrido com cara de importado de luxo ⚡","#jaecoo7 #jaecoo #suvhibrido","tiktok-videos (TikTok @acar.roni73 7656381652834487570)"),
 ("2 × R$ 125.690,12 = R$ 251.380,24","20%","R$ 249.990 (preço de tabela do Song Plus 2027 citado em vídeo do TikTok)",
  "BYD Song Plus preto no pátio: traseira, giro até a lateral e a frente.","Elétrico, espaçoso e silencioso 🔋","#bydsongplus #byd #carroeletrico","aprovados/x3-byd-song-plus.mp4 (TikTok @365chcar 7710561707273260308)"),
 ("2 × R$ 103.830,97 = R$ 207.661,94","20%","R$ 199.900 (anúncio de loja na Meta, Evoque Si4 HSE Dynamic 2022)",
  "Evoque branco: capô com a escrita Range Rover, retrovisor, roda e lateral.","Design britânico que chama atenção em qualquer lugar ✨","#rangerover #evoque #rangeroverevoque","aprovados/03-range-rover-evoque-2022.mp4 (Meta 1900868627563166)"),
 ("2 × R$ 109.295,76 = R$ 218.591,52","20%","R$ 207.900 (anúncio de loja, EX30 Ultra 2024)",
  "Volvo EX30 branco: farol em close, roda, traseira no pátio molhado.","O elétrico compacto mais desejado da Volvo 🔌","#volvoex30 #volvo #carroeletrico","aprovados/x1-volvo-ex30.mp4 (banco r1-43-987123297317651)"),
 ("2 × R$ 147.549,27 = R$ 295.098,54","15%","R$ 289.000 (anúncio de loja, Q7 3.0 V6 TFSI Performance 2022)",
  "Audi Q7 preto no showroom: lateral longa, rodas grandes e traseira.","Sete lugares, V6 e acabamento de primeira 🖤","#audiq7 #audi #suv7lugares","aprovados/05-audi-q7-2022.mp4 (banco)"),
 ("2 × R$ 136.619,70 = R$ 273.239,40","15%","R$ 264.990 (anúncio de loja, Ranger Limited Plus 3.0 V6 2024)",
  "Ranger prata: lanterna traseira, caixa de roda, frente e farol.","Picape V6 para quem trabalha e viaja 💪","#fordranger #ranger #picape","aprovados/06-ford-ranger-limited-plus-2024.mp4 (banco andre 142-1474811027310847)"),
 ("2 × R$ 87.436,61 = R$ 174.873,22","20%","R$ 173.800 (anúncio de loja, Amarok Highline V6 Extreme)",
  "Amarok cinza: lateral, roda e pneu de uso misto em close.","A picape V6 mais desejada do Brasil 🛻","#amarok #amarokv6 #volkswagen","aprovados/07-vw-amarok-v6-extreme.mp4 (banco r2-05-1618937979769579)"),
 ("1 × R$ 163.943,64","22%","R$ 159.990 (anúncio de loja, XC40 R-Design AWD 2020)",
  "Volvo XC40 branco no showroom: frente, farol e roda.","SUV premium com a segurança da Volvo 🛡️","#volvoxc40 #volvo #suvpremium","aprovados/08-volvo-xc40-r-design-2020.mp4 (banco)"),
 ("2 × R$ 109.295,76 = R$ 218.591,52","18%","R$ 212.900 (anúncio de loja, Frontier Platinum 2024)",
  "Frontier cinza: frente, roda com pneu de uso misto e lateral.","Picape topo de linha para o trabalho e o lazer 🏞️","#nissanfrontier #frontier #picape","aprovados/09-nissan-frontier-platinum-2024.mp4 (banco)"),
 ("2 × R$ 98.366,18 = R$ 196.732,36","18%","R$ 192.000 (anúncio de loja, 330i Sport 2020)",
  "BMW 330i preto em estúdio escuro: emblema, farol, lanterna e reflexos da lataria.","Sedã esportivo para quem gosta de dirigir 🏁","#bmw330i #bmw #bmwseries3","aprovados/10-bmw-330i-sport-2020.mp4 (banco andre 07-4202239666741437)"),
]
BASE = "#consorcio #consorciodeveiculos #carros #carropremium #planejamento #raisaconsorcio"
md = ["# Raisa (@raisa_consorcio): lote premium, 10 Reels de carro (07/12/2026)", "",
 "Pedido: marcas variadas, nenhum carro repetido, entrada de R$ 40 a 60 mil, parcela de R$ 2 a 4 mil, cores laranja, off-white e preto, letra premium, sem placa, sem pessoa e sem logo ou fachada de loja.",
 "Visual novo: nome do carro em letra serifada off-white com filete laranja; entrada em caixa off-white; parcelas em caixa preta com borda laranja; chamada em itálico no rodapé. Sem música (a música entra no app). 10 a 15 s.", "",
 "**Como saíram os valores (precisa de OK):** tabela Alpha 4659 (HP1). Com a regra antiga (lance de 30% e parcela × 0,70), entrada e parcela não ficam dentro das duas faixas ao mesmo tempo. Usei lance de 15% a 22% da carta: entrada = 1ª parcela + lance; parcela = parcela cheia × (1 − lance). Carros acima de R$ 163.943 usam 2 cartas.", "",
 "**Ficaram de fora:** Porsche e Range Rover Sport (o mais barato passa de R$ 400 mil: a parcela fica acima de R$ 4 mil). Mercedes: todos os vídeos achados tinham letreiro de loja, plaqueta ou pessoa. BMW: entrou o 330i; o 320i já foi usado no lote anterior (mesmo modelo, versão diferente).",
 "Os perfis do TikTok de referência (@garagem75_br e @bamaqseminovos) pedem captcha sem login; segui o estilo deles (closes de detalhes e ângulo baixo) com vídeos de outras fontes.",
 "Plaquetas e adesivos de loja: tampados (Jaecoo, EX30, Ranger, XC40) ou cortados (BMW).", ""]
rows = []
for i, (p, d) in enumerate(zip(lote, D), 1):
    carta, lance, preco, cenas, abre, tags, orig = d
    e, par = p["pilulas"]; cta = " ".join(p["cta"])
    leg = f"{abre}\n\n{p['modelo']} pelo consórcio:\n✅ {e}\n✅ {par}\n\n{cta}\n\nVídeo ilustrativo. Valores de simulação com lance de {lance} da carta, sujeitos a análise e às regras do grupo. Contemplação por sorteio ou lance, sem data garantida. Sem juros, com taxa de administração.\n\n{BASE} {tags}"
    arq = p["saida"].split("raisa-premium/")[1]
    md += [f"## {i:02d}. {p['modelo']}", "", f"- Preço de referência: {preco}", f"- Carta: {carta} | lance {lance}",
           f"- Ideia de cenas: {cenas}", f"- {e} | {par}", f"- Chamada exclusiva: {cta}", f"- Arquivo: {arq}", f"- Original: {orig}", "", "Legenda pronta:", "```", leg, "```", ""]
    rows.append([f"{i:02d}", p["modelo"], preco, carta, lance, e, par, cta, arq])
open("ENTREGA.md", "w", encoding="utf-8").write("\n".join(md))
with open("planilha.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter=";"); w.writerow(["n","modelo","preco_referencia","carta","lance","entrada","parcela","chamada","arquivo"]); w.writerows(rows)
