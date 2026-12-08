import json
B = "C:/Users/Samuel/Documents/MOVECON-Claude/10-Trabalho/2026-12-08-raisa-premium-4/"
# (clipe, nome, modelo, preço de referência, lance, entrada, parcela, CTA)
L = [
 ("clips/c1.mp4","01-porsche-cayenne-coupe","Porsche Cayenne Coupé",299990,0.16,60599.02,4090.87,["Linhas de cupê.","Me chame no direct."]),
 ("clips/c2t.mp4","02-porsche-cayenne-e-hybrid","Porsche Cayenne E-Hybrid",288900,0.12,46630.82,4132.60,["Potência e economia.","Mande HÍBRIDO no direct."]),
 ("clips/c3.mp4","03-porsche-cayenne-turbo-s","Porsche Cayenne Turbo S",299800,0.20,72840.14,3896.06,["Escute esse ronco.","Comente TURBO."]),
 ("clips/c4.mp4","04-porsche-cayenne-interior","Porsche Cayenne",288900,0.20,70238.71,3756.91,["Interior que encanta.","Peça seu plano."]),
 ("clips/c5t.mp4","05-porsche-cayenne-cinza","Porsche Cayenne",299800,0.14,54478.46,4188.27,["Cayenne na garagem?","Fale comigo hoje."]),
 ("clips/x1t.mp4","06-bmw-x6-m-sport","BMW X6 M Sport",229500,0.14,40858.85,3141.20,["Esportivo de verdade.","Chame a Raisa."]),
 ("clips/x2t.mp4","07-bmw-x6-preta","BMW X6",229500,0.16,45449.28,3068.15,["O SUV cupê da BMW","cabe no seu plano."]),
 ("clips/j2t.mp4","08-jaguar-f-pace","Jaguar F-Pace",275900,0.18,61953.90,3708.20,["Elegância inglesa.","Simule no direct."]),
 ("clips/f1t.mp4","09-ford-f-150-raptor","Ford F-150",375000,0.20,89749.45,4800.48,["Picape gigante,","plano sob medida."]),
 ("clips/f2.mp4","10-ford-f-150-lariat","Ford F-150 Lariat",375000,0.18,82208.04,4920.49,["Força americana.","Comente F150."]),
]
fmt = lambda v: "R$ " + f"{round(v):,}".replace(",", ".")
out = []
for a, s, m, v, lance, e, p, c in L:
    out.append({"arquivo": B+a, "saida": B+"editados/"+s+".mp4", "modelo": m, "valor": v, "musica": "app", "max_s": 20,
                "parcela_vermelha": False, "pilulas": ["Entrada de "+fmt(e), "Parcelas de "+fmt(p)], "cta": c})
json.dump(out, open(B+"lote.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
