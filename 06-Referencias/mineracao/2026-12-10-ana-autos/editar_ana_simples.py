"""10/12/2026: versão SIMPLES do catálogo @ana.realiz.autos. A Ana pediu "Deixe muito mais simples!" depois da 1ª versão.
Fica só: fundo liso em degradê (uma cor por vídeo), nome do carro e ano/versão em texto, o vídeo do carro numa janela,
entrada e parcela, e o rodapé fixo com Instagram e WhatsApp. Sai: chamada, selos que giram, capa OPORTUNIDADE,
ficha do veículo, faixa de CTA, padrões de fundo e transições variadas (só fade).
Usa o mesmo lote.json e as mesmas funções do editar_ana_autos.py. Saída em simples/.
Uso: py -3 editar_ana_simples.py [lote.json] [números]"""
import subprocess, sys
from PIL import Image, ImageDraw
import editar_ana_autos as base
from editar_ana_autos import W, H, BR, PALETAS, fonte, ajusta, sombra, T

WX, WY, WW, WH = 40, 350, 1000, 830
VAL_Y, ROD_Y = 1225, 1500
XF = 0.4


def fundo(p, saida):
    forte, escura, dest, clara = p
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        k = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(forte[i] + (escura[i] - forte[i]) * k) for i in range(3)) + (255,))
    fr = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(fr).rounded_rectangle([WX - 6, WY - 6, WX + WW + 6, WY + WH + 6], 40, fill=(255, 255, 255, 255))
    Image.alpha_composite(im, sombra(fr, 120, 16)).save(saida)


def titulo(p, modelo, linha2, saida):
    forte, escura, dest, clara = p
    im = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ajusta(modelo, 86, W - 100, minimo=50)
    d.text((W / 2, 70), modelo, font=f, fill=(255, 255, 255, 255), anchor="mt")
    f2 = ajusta(linha2, 44, W - 120, "seguisb.ttf")
    d.text((W / 2, 70 + f.size + 26), linha2, font=f2, fill=clara + (255,), anchor="mt")
    sombra(im, 120, 8).save(saida)


def valores(p, entrada, parcela, saida):
    forte, escura, dest, clara = p
    im = Image.new("RGBA", (W, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k, (rot, val) in enumerate([("ENTRADA", entrada), ("PARCELAS", parcela)]):
        x0 = 60 + k * 490; x1 = x0 + 470
        d.rounded_rectangle([x0, 20, x1, 200], 34, fill=(255, 255, 255, 255) if k == 0 else dest + (255,))
        cor = escura + (255,)
        d.text(((x0 + x1) / 2, 64), rot, font=fonte(34, "bahnschrift.ttf"), fill=cor, anchor="mm")
        t = f"R$ {BR(val)}"
        d.text(((x0 + x1) / 2, 136), t, font=ajusta(t, 70, 420), fill=(forte if k == 0 else escura) + (255,), anchor="mm")
    sombra(im, 110, 10).save(saida)


def editar(c, saida, cam):
    yc = c.get("yc", 0.5)
    tr = [list(c["capa"]) + [0.5]] + [list(t) for t in c["trechos"]] + [list(c["ficha"]) + [0.5]]
    partes = ""; dur_t = []
    for i, tk in enumerate(tr):
        a, b = tk[0], tk[1]; v = tk[2] if len(tk) > 2 else 1.0
        z0 = tk[3] if len(tk) > 3 else 1.0; yk = tk[4] if len(tk) > 4 else yc; xk = tk[5] if len(tk) > 5 else 0.5
        dur = (b - a) / v; dur_t.append(dur)
        z = f"(1+0.06*t/{dur:.2f})"
        sw = int(WW * 1.1 * z0) // 2 * 2; cw, ch = int(WW * 1.1) // 2 * 2, int(WH * 1.1) // 2 * 2
        partes += (f"[0:v]trim=start={a:.2f}:end={b:.2f},setpts=(PTS-STARTPTS)/{v},"
                   f"scale={sw}:-2,crop={cw}:{ch}:x='max(0\\,min(iw-{cw}\\,iw*{xk}-{cw}/2))':y='max(0\\,min(ih-{ch}\\,ih*{yk}-{ch}/2))',"
                   f"scale=w='trunc({WW}*1.0*{z}/2)*2+2':h=-2:eval=frame,crop={WW}:{WH}:x='(iw-{WW})/2':y='(ih-{WH})/2',"
                   f"eq=contrast=1.05:saturation=1.1,setsar=1,fps=30,format=yuv420p[t{i}];")
    ant, acum = "t0", dur_t[0]
    for i in range(1, len(tr)):
        off = acum - XF
        partes += f"[{ant}][t{i}]xfade=transition=fade:duration={XF}:offset={off:.2f}[x{i}];"
        ant = f"x{i}"; acum = off + dur_t[i]
    d = acum
    partes += f"[{ant}]format=rgba[jw];[2:v]format=gray,scale={WW}:{WH}[mk];[jw][mk]alphamerge[jan];"
    partes += f"[1:v][jan]overlay={WX}:{WY}:shortest=1[b0];"
    partes += f"[3:v]format=rgba,fade=in:st=0:d=0.6:alpha=1[ti];[b0][ti]overlay=0:0[b1];"
    partes += f"[4:v]format=rgba,fade=in:st=0.6:d=0.6:alpha=1[va];[b1][va]overlay=0:{VAL_Y}[b2];"
    partes += f"[b2][5:v]overlay=0:{ROD_Y}[v];"
    partes += f"[6:a]atrim=0:{d:.2f},asetpts=PTS-STARTPTS[a]"
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(c["fonte"])]
    for x in (cam["fundo"], cam["mascara"], cam["titulo"], cam["valores"], cam["rodape"]):
        cmd += ["-loop", "1", "-t", f"{d:.2f}", "-i", str(x)]
    cmd += ["-f", "lavfi", "-t", f"{d:.2f}", "-i", "anullsrc=r=48000:cl=stereo"]
    cmd += ["-filter_complex", partes, "-map", "[v]", "-map", "[a]", "-t", f"{d:.2f}",
            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", "30",
            "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", str(saida)]
    subprocess.run(cmd, check=True)
    return d


def main():
    filtro = set(a for a in sys.argv[1:] if not a.endswith('.json'))
    (T / "simples").mkdir(exist_ok=True); o = T / "_overlays_simples"; o.mkdir(exist_ok=True)
    base.WW, base.WH = WW, WH
    base.camada_mascara(o / "mascara.png")
    for c in base.VIDEOS:
        if filtro and c["n"] not in filtro:
            continue
        p = PALETAS[c["paleta"]]; n = c["n"]
        cam = {"fundo": o / f"{n}-fundo.png", "mascara": o / "mascara.png", "titulo": o / f"{n}-titulo.png",
               "valores": o / f"{n}-valores.png", "rodape": o / f"{n}-rodape.png"}
        fundo(p, cam["fundo"]); titulo(p, c["modelo"], c["linha2"], cam["titulo"])
        valores(p, c["entrada"], c["parcela"], cam["valores"]); base.camada_rodape(p, cam["rodape"])
        saida = T / "simples" / f"{n}-{c['slug']}.mp4"
        d = editar(c, saida, cam)
        print(saida.name, f"{d:.1f}s", flush=True)


if __name__ == "__main__":
    main()
