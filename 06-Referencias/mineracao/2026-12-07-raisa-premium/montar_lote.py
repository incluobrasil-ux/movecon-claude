import json
B = "C:/Users/Samuel/Documents/MOVECON-Claude/10-Trabalho/2026-12-07-raisa-premium/"
L = [
 ("tampar/x4.mp4","01-jaecoo-7","Jaecoo 7",189990,46825.81,2504.61,["Híbrido e sofisticado.","Peça sua simulação."]),
 ("aprovados/x3-byd-song-plus.mp4","02-byd-song-plus","BYD Song Plus",249990,59832.97,3200.32,["O elétrico que cabe","no seu planejamento."]),
 ("aprovados/03-range-rover-evoque-2022.mp4","03-range-rover-evoque-2022","Range Rover Evoque 2022",199900,49427.25,2643.76,["Elegância britânica.","Fale comigo no direct."]),
 ("tampar/x1.mp4","04-volvo-ex30-2024","Volvo EX30 2024",207900,52028.66,2782.90,["Comente EX30 e receba","os detalhes do plano."]),
 ("aprovados/05-audi-q7-2022.mp4","05-audi-q7-2022","Audi Q7 2022",289000,55483.78,3991.72,["Sete lugares de luxo.","Chame no WhatsApp."]),
 ("tampar/06.mp4","06-ford-ranger-limited-2024","Ford Ranger Limited 2024",264990,51373.87,3696.04,["Força V6 sem juros.","Simule pelo link."]),
 ("aprovados/07-vw-amarok-v6-extreme.mp4","07-vw-amarok-v6","VW Amarok V6",173800,41622.92,2226.32,["Sua picape V6 começa","com uma mensagem."]),
 ("tampar/08.mp4","08-volvo-xc40-2020","Volvo XC40 2020",159990,42300.38,2035.00,["Segurança sueca","ao seu alcance."]),
 ("aprovados/09-nissan-frontier-platinum-2024.mp4","09-nissan-frontier-2024","Nissan Frontier 2024",212900,47656.83,2852.47,["Reserve sua cota.","Envie um oi agora."]),
 ("tampar/10.mp4","10-bmw-330i-2020","BMW 330i 2020",192000,42891.16,2567.22,["Esportivo premium.","Peça seus números."]),
]
fmt = lambda v: "R$ " + f"{round(v):,}".replace(",", ".")
out = []
for a, s, m, v, e, p, c in L:
    out.append({"arquivo": B+a, "saida": B+"editados/"+s+".mp4", "modelo": m, "valor": v, "musica": "app",
                "parcela_vermelha": False, "pilulas": ["Entrada de "+fmt(e), "Parcelas de "+fmt(p)], "cta": c})
json.dump(out, open("lote.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
