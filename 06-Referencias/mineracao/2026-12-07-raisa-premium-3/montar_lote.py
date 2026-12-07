import json
B = "C:/Users/Samuel/Documents/MOVECON-Claude/10-Trabalho/2026-12-07-raisa-premium-3/"
L = [
 ("tampar/a.mp4","01-land-rover-discovery-sport-2023","Land Rover Discovery Sport 2023",225900,43154.07,3104.68,["Aventura com sotaque","britânico. Me chame."]),
 ("tampar/b.mp4","02-mercedes-c300-coupe-2020","Mercedes C300 Coupé 2020",259900,51941.99,3506.43,["Seu coupé alemão","começa no direct."]),
 ("tampar/c.mp4","03-porsche-macan","Porsche Macan",249990,47263.96,3400.34,["O Porsche do dia a dia.","Peça a simulação."]),
 ("tampar/e.mp4","04-chevrolet-camaro-ss","Chevrolet Camaro SS",209900,56400.49,2713.32,["V8 na garagem?","Comente CAMARO."]),
 ("tampar/f.mp4","05-volvo-xc60","Volvo XC60",229000,52334.91,2958.57,["Conforto sueco","em parcelas leves."]),
 ("tampar/g.mp4","06-chevrolet-s10-ltz-2026","Chevrolet S10 LTZ 2026",249990,54805.36,3280.33,["Picape zero na mão.","Mande S10 no direct."]),
 ("tampar/h.mp4","07-porsche-cayenne","Porsche Cayenne",239900,50018.03,3176.00,["Luxo e esportividade.","Fale com a Raisa."]),
 ("tampar/i.mp4","08-bmw-x6-m","BMW X6 M",229500,56925.33,2885.52,["Presença que impõe.","Clique no link da bio."]),
 ("tampar/j.mp4","09-audi-a5-sportback","Audi A5 Sportback",159990,40660.94,2061.09,["Sedã com alma","de cupê. Me chama."]),
 ("tampar/k.mp4","10-volvo-xc90","Volvo XC90",170000,48617.85,2115.00,["Sete lugares premium.","Salve e me envie."]),
]
fmt = lambda v: "R$ " + f"{round(v):,}".replace(",", ".")
out = []
for a, s, m, v, e, p, c in L:
    out.append({"arquivo": B+a, "saida": B+"editados/"+s+".mp4", "modelo": m, "valor": v, "musica": "app", "max_s": 20,
                "parcela_vermelha": False, "pilulas": ["Entrada de "+fmt(e), "Parcelas de "+fmt(p)], "cta": c})
json.dump(out, open("lote.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
