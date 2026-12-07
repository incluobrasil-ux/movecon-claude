"""Igual ao contas_bolso.py (HP1, tabela 4659, sem embutido, carta cobre o carro), com o lance do bolso em % variável:
entrada = 1ª parcela + L% da carta; parcela = cheia (9ª a 80ª) x (1 - L). Uso: py -3 contas_lance.py 0.20 209900 ..."""
import sys
from contas_bolso import plano, r2
L = float(sys.argv[1])
for v in map(float, sys.argv[2:]):
    n, l = plano(v); ct = r2(n*l["credito"])
    ent = r2(r2(n*l["parcela_1"]) + r2(L*ct)); par = r2(r2(n*l["parcela_9_a_80"])*(1-L))
    print(f"{v:>10,.0f} | {n}x {l['credito']:,.2f} = {ct:,.2f} | lance {L:.0%} | entrada {ent:>10,.2f} | parcela {par:,.2f}")
