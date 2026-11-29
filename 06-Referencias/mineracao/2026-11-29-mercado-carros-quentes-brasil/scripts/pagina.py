"""Mostra páginas do texto extraído do informativo da Fenabrave, em uma linha (uso: pagina.py arquivo.txt 5 7 ...)."""
import re, sys
sys.stdout.reconfigure(encoding="utf-8")
t = open(sys.argv[1], encoding="utf-8").read()
pg = re.split(r"\n##### PAGINA (\d+)\n", t)
pages = {int(pg[i]): pg[i + 1] for i in range(1, len(pg), 2)}
for n in sys.argv[2:]:
    s = pages[int(n)]
    linhas = [l.strip() for l in s.splitlines() if l.strip()]
    print(f"=== p{n}: " + " | ".join(linhas[3:]))
