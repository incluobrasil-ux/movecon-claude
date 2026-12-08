import json
B = "C:/Users/Samuel/Documents/MOVECON-Claude/10-Trabalho/2026-12-08-raisa-premium-5/"
CTA = ["Chama no link da bio!!!"]  # fixa desde 08/12/2026 (pedido da Raisa)
# (clipe, nome, modelo, preço de referência, entrada, parcela)
L = [
 ("clips/ram2z.mp4","01-ram-2500-laramie","RAM 2500 Laramie",299900,51418.18,4236.97),
 ("clips/x5t.mp4","02-bmw-x5-m-sport","BMW X5 M Sport",299900,69779.86,3944.76),
 ("clips/ett.mp4","03-audi-e-tron-sportback","Audi e-tron Sportback",249900,42236.35,3480.35),
 ("clips/x1.mp4","04-bmw-x1","BMW X1",249890,57319.17,3240.32),
 ("clips/glct.mp4","05-mercedes-amg-glc-43","Mercedes-AMG GLC 43",320000,61648.65,4435.25),
]
fmt = lambda v: "R$ " + f"{round(v):,}".replace(",", ".")
out = []
for a, s, m, v, e, p in L:
    out.append({"arquivo": B+a, "saida": B+"editados/"+s+".mp4", "modelo": m, "valor": v, "musica": "app", "max_s": 20,
                "parcela_vermelha": False, "pilulas": ["Entrada de "+fmt(e), "Parcelas de "+fmt(p)], "cta": CTA})
json.dump(out, open(B+"lote.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
