"""20/12/2026: 7 formatos de Reels mandados pelo Samuel, refeitos com os NOSSOS planos.
Valores: contas_4504.py (carros, 20/12) e contas_imovel.py (imóveis, 20/12), ver valores.json (gerado por valores.py).
Vídeo de famoso (05, 07): parte de cima = vídeo original recortado ACIMA da legenda dele (legenda, faixa vermelha,
foto e @ da autora ficam fora do quadro); nossa legenda em caixa branca, nossa faixa em caixa branca e, embaixo,
vídeo nosso do bem com os valores.
Uso: py -3 fazer.py [01 02 ...] [--previa]     (--previa: só a camada sobre um quadro, sem render)"""
import json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.stdout.reconfigure(encoding="utf-8")
T = Path(__file__).resolve().parent
TR = T.parents[0]
W, H = 1080, 1920
FON = "C:/Users/Samuel/Documents/MOVECON-Claude/07-Ferramentas/scripts/edicao/fontes/"
MUS = "C:/Users/Samuel/Documents/MOVECON-Claude/_arquivo-grok/movecon/criativos/musica/2026-11-02/"
FUNK = MUS + "miromaxmusic-stylish-funk-smooth-party-no-copyright-620664.mp3"
CALMA = MUS + "itswatr-ever-flowing-12277.mp3"
V = json.load(open(T / "valores.json", encoding="utf-8"))
PLANEJA, TANAN = "@samuel.planeja", "Samuel Tanan | Crédito para imóveis"
VERM, AZUL = (226, 30, 45), (30, 98, 196)


def pop(tam, peso="Bold"):
    return ImageFont.truetype(FON + f"Poppins-{peso}.ttf", tam)


def mont(tam, peso=800):
    f = ImageFont.truetype(FON + "Montserrat-VF.ttf", tam); f.set_variation_by_axes([peso]); return f


def sombra(im, a=90, r=6):
    s = Image.new("RGBA", im.size, (0, 0, 0, 0)); s.paste((0, 0, 0, a), mask=im.split()[3])
    return Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(r)), im)


def caixa_txt(d, x, y, txt, f, pad=(12, 6), fundo=(255, 255, 255, 250), cor=(12, 12, 12, 255), raio=4):
    tw = f.getlength(txt); asc, desc = f.getmetrics(); h = asc + desc
    d.rounded_rectangle([x, y, x + tw + 2 * pad[0], y + h + 2 * pad[1]], raio, fill=fundo)
    d.text((x + pad[0], y + pad[1]), txt, font=f, fill=cor)
    return y + h + 2 * pad[1], x + tw + 2 * pad[0]


def etiqueta(d, x, y, txt, tam=30):
    f = mont(tam, 650); return caixa_txt(d, x, y, txt, f, pad=(16, 9), fundo=(10, 10, 10, 225), cor=(255, 255, 255, 255), raio=10)


# ---------- camadas dos formatos de texto ----------
def lista_truque(c):
    """01 (Bia) e 04 (Gabrielly): título em caixa branca + frases em caixas brancas coladas + barra/colchete vermelho."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x, y = 96, c["y"]
    ft, fl = pop(c.get("tam_titulo", 44), "ExtraBold"), pop(c.get("tam", 38), "Bold")
    y_ini = y
    yb, xb = caixa_txt(d, x, y, c["titulo"], ft, pad=(14, 6))
    if c.get("estilo") == "gabrielly":   # colchete quadrado vermelho só em volta do começo do título
        d.rectangle([x - 22, y - 10, x + 40, y - 3], fill=VERM + (255,)); d.rectangle([x - 22, y - 10, x - 15, yb + 10], fill=VERM + (255,))
        d.rectangle([x - 22, yb + 3, x + 40, yb + 10], fill=VERM + (255,))
    y = yb + c.get("gap_titulo", 24)
    for ln in c["linhas"]:
        if ln == "":
            y += 22; continue
        y, _ = caixa_txt(d, x, y, ln, fl, pad=(12, 5)); y += 1
    d.rectangle([x - 22, (y_ini if c.get("estilo") != "gabrielly" else yb + 22), x - 12, y], fill=VERM + (255,))
    etiqueta(d, x, y + 18, c["selo"])
    return sombra(im, 60, 5)


def breaking(c):
    """02 (@reidacontemplacao): etiqueta BREAKING NEWS + título entre aspas + aspas + colchete vermelho + frases."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x, y = 120, c["y"]
    fb = pop(30, "ExtraBold")
    tw = fb.getlength("BREAKING NEWS"); d.rectangle([x - 8, y, x + tw + 16, y + 44], fill=VERM + (255,))
    d.text((x + 4, y + 4), "BREAKING NEWS", font=fb, fill=(255, 255, 255, 255))
    y += 50
    y, _ = caixa_txt(d, x - 8, y, c["titulo"], pop(38, "ExtraBold"), pad=(16, 6), raio=0)
    y += 18
    d.text((x - 4, y - 6), "\u201c", font=ImageFont.truetype("C:/Windows/Fonts/georgiab.ttf", 110), fill=(255, 255, 255, 255))
    y += 62
    y0 = y; fl = pop(36, "Bold")
    for ln in c["linhas"]:
        if ln == "":
            y += 26; continue
        y, _ = caixa_txt(d, x + 20, y, ln, fl, pad=(10, 4), raio=0); y += 1
    cx = x - 4
    for r in ([cx, y0 - 8, cx + 9, y + 8], [cx, y0 - 8, cx + 26, y0 + 1], [cx, y + 1, cx + 26, y + 8]):
        d.rectangle(r, fill=VERM + (255,))
    etiqueta(d, x + 20, y + 26, c["selo"])
    return sombra(im, 60, 5)


def serif(c):
    """03 (@beckjoice): frase grande em serifa branca no meio + LEIA A LEGENDA embaixo."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FON + "InstrumentSerif-Regular.ttf", 96)
    y = c["y"]
    for ln in c["linhas"]:
        d.text((W / 2, y), ln, font=f, fill=(255, 255, 255, 255), anchor="mm"); y += 92
    d.text((W / 2, 1440), "LEIA A LEGENDA", font=ImageFont.truetype(FON + "InstrumentSerif-Regular.ttf", 66), fill=(255, 255, 255, 255), anchor="mm")
    fs = ImageFont.truetype(FON + "InstrumentSerif-Regular.ttf", 44)
    d.text((W / 2, 1530), c["selo"], font=fs, fill=(255, 255, 255, 235), anchor="mm")
    im = sombra(im, 200, 12)
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for yy in range(500, 1650):   # véu escuro suave atrás do texto (o céu claro apagava a serifa)
        a = int(95 * max(0, 1 - abs(yy - 1075) / 575)); gd.line([(0, yy), (W, yy)], fill=(0, 0, 0, a))
    return Image.alpha_composite(g, im)


def cartao_azul(c):
    """06 (@tainaangelis): faixa azul condensada + cartão branco com marcadores e destaques em azul."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x, y, larg = 90, c["y"], 900
    fh = ImageFont.truetype(FON + "BarlowCondensed-ExtraBold.ttf", 62)
    d.rectangle([x, y, x + larg, y + 84], fill=AZUL + (255,))
    d.text((x + larg / 2, y + 44), c["titulo"], font=fh, fill=(255, 255, 255, 255), anchor="mm")
    y += 96
    fn, fb = pop(31, "SemiBold"), pop(31, "Bold")
    alt = 47; ch = 30 + alt * len(c["linhas"])
    d.rounded_rectangle([x, y, x + larg, y + ch], 14, fill=(255, 255, 255, 250))
    yy = y + 16
    for partes in c["linhas"]:   # lista de [texto, destaque?]
        xx = x + 22; d.text((xx, yy), "\u2022 ", font=fb, fill=(20, 20, 20, 255)); xx += fb.getlength("\u2022 ")
        for t, hi in partes:
            f = fb if hi else fn
            d.text((xx, yy), t, font=f, fill=(AZUL + (255,)) if hi else (20, 20, 20, 255)); xx += f.getlength(t)
        yy += alt
    etiqueta(d, x, y + ch + 16, c["selo"])
    return sombra(im, 60, 5)


# ---------- vídeo de famoso ----------
def camada_famoso(c):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    TOPO, FAIXA = c["topo"], c["faixa_h"]
    # nossa faixa: caixa branca de lado a lado com o nosso título
    d.rectangle([0, TOPO, W, TOPO + FAIXA], fill=(255, 255, 255, 255))
    d.rectangle([0, TOPO, W, TOPO + 8], fill=VERM + (255,)); d.rectangle([0, TOPO + FAIXA - 8, W, TOPO + FAIXA], fill=VERM + (255,))
    f = pop(48, "ExtraBold"); n = len(c["titulo"]); y = TOPO + FAIXA / 2 - (n - 1) * 30
    for ln in c["titulo"]:
        d.text((W / 2, y), ln, font=f, fill=(12, 12, 12, 255), anchor="mm"); y += 60
    # valores no vídeo de baixo (modelo validado: colchete + caixas brancas + etiquetas)
    x, y = 110, TOPO + FAIXA + 40
    fv = mont(46, 800); y0 = y
    for rot, val in c["valores"]:
        tw = fv.getlength(rot + val)
        d.rounded_rectangle([x, y, x + tw + 44, y + 70], 14, fill=(255, 255, 255, 252))
        d.text((x + 22, y + 37), rot + val, font=fv, fill=(12, 12, 12, 255), anchor="lm"); y += 80
    y1 = y - 10; cx = x - 26
    for r in ([cx, y0 - 8, cx + 8, y1 + 8], [cx, y0 - 8, cx + 22, y0], [cx, y1, cx + 22, y1 + 8]):
        d.rectangle(r, fill=tuple(c["cor"]) + (255,))
    y += 8
    for e in c["etiquetas"]:
        y, _ = etiqueta(d, x, y, e, 30); y += 8
    fx = mont(28, 700); tw = fx.getlength(c["faixa_baixo"])
    d.rounded_rectangle([x, y + 4, x + tw + 28, y + 48], 6, fill=tuple(c["cor"]) + (245,))
    tc = (12, 12, 12, 255) if sum(c["cor"][:2]) > 400 else (255, 255, 255, 255)
    d.text((x + 14, y + 26), c["faixa_baixo"], font=fx, fill=tc, anchor="lm")
    return sombra(im, 70, 5)


def legendas_famoso(c, pasta):
    """Uma imagem por trecho falado (caixa branca, letra preta) + lista do concat do ffmpeg."""
    pasta.mkdir(parents=True, exist_ok=True)
    f = pop(44, "Bold"); vazio = pasta / "vazio.png"; Image.new("RGBA", (W, H), (0, 0, 0, 0)).save(vazio)
    linhas = []; trechos = c["legenda"] + [[c["dur"], None]]
    if trechos[0][0] > 0:
        linhas += [f"file '{vazio.as_posix()}'", f"duration {trechos[0][0]:.2f}"]
    for i, (t, txt) in enumerate(trechos[:-1]):
        p = pasta / f"l{i:03d}.png"
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        tw = f.getlength(txt); yc = c["topo"] - 70
        d.rounded_rectangle([W / 2 - tw / 2 - 22, yc - 36, W / 2 + tw / 2 + 22, yc + 38], 12, fill=(255, 255, 255, 250))
        d.text((W / 2, yc + 2), txt, font=f, fill=(12, 12, 12, 255), anchor="mm")
        sombra(im, 70, 5).save(p)
        linhas += [f"file '{p.as_posix()}'", f"duration {trechos[i + 1][0] - t:.2f}"]
    linhas += [f"file '{p.as_posix()}'"]
    (pasta / "lista.txt").write_text("\n".join(linhas), encoding="utf-8")
    return pasta / "lista.txt"


ENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "19", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", "30",
       "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", "-threads", "3", "-filter_complex_threads", "2"]


def render_texto(c, cam, saida):
    dur, ini = c["dur"], c.get("de", 0)
    vel = c.get("vel", 1.0)
    z = f"(1+0.05*t/{dur:.2f})"
    fc = (f"[0:v]trim=start={ini}:duration={dur * vel:.2f},setpts=(PTS-STARTPTS)/{vel},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
          f"scale=w='trunc(1080*{z}/2)*2+2':h=-2:eval=frame,crop=1080:1920,setsar=1,fps=30,format=yuv420p[b];[b][1:v]overlay=0:0[v];"
          f"[2:a]atrim={c['musica_de']}:{c['musica_de'] + dur:.2f},asetpts=PTS-STARTPTS,afade=t=out:st={dur - 0.7:.2f}:d=0.7,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", c["fonte"], "-loop", "1", "-t", f"{dur:.2f}", "-i", str(cam), "-i", c["musica"],
           "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", f"{dur:.2f}"] + ENC + [str(saida)]
    subprocess.run(cmd, check=True)


def render_famoso(c, cam, lista, saida):
    dur, TOPO = c["dur"], c["topo"]
    baixo = H - TOPO - c["faixa_h"]
    fc = (f"[0:v]trim=0:{dur:.2f},setpts=PTS-STARTPTS,crop={c['recorte']},scale=1080:{TOPO},setsar=1,fps=30[top];"
          f"[1:v]setpts=PTS-STARTPTS/{c.get('vel_baixo', 1.0)},scale=1080:1920,crop=1080:{baixo}:0:{c.get('baixo_y', 450)},setsar=1,fps=30[bot];"
          f"color=c=white:s=1080x1920:r=30:d={dur:.2f}[fundo];[fundo][top]overlay=0:0[a1];[a1][bot]overlay=0:{TOPO + c['faixa_h']}:shortest=0[a2];"
          f"[a2][2:v]overlay=0:0[a3];[3:v]fps=30,format=rgba[leg];[a3][leg]overlay=0:0:eof_action=pass,format=yuv420p[v];"
          f"[0:a]atrim=0:{dur:.2f},asetpts=PTS-STARTPTS,afade=t=out:st={dur - 0.5:.2f}:d=0.5,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", c["fonte"], "-stream_loop", "-1", "-i", c["baixo"], "-loop", "1", "-t", f"{dur:.2f}", "-i", str(cam),
           "-f", "concat", "-safe", "0", "-i", str(lista),
           "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", f"{dur:.2f}"] + ENC + [str(saida)]
    subprocess.run(cmd, check=True)


FORMATOS = {"lista": lista_truque, "breaking": breaking, "serif": serif, "cartao": cartao_azul}


def main():
    args = sys.argv[1:]; previa = "--previa" in args
    filtro = {a for a in args if not a.startswith("--")}
    lote = json.load(open(T / "lote.json", encoding="utf-8"))
    (T / "_camadas").mkdir(exist_ok=True); (T / "postar").mkdir(exist_ok=True)
    for c in lote:
        if filtro and c["n"] not in filtro:
            continue
        cam = T / "_camadas" / f"{c['n']}.png"
        if c["tipo"] == "famoso":
            camada_famoso(c).save(cam); lista = legendas_famoso(c, T / "_camadas" / f"leg{c['n']}")
        else:
            FORMATOS[c["tipo"]](c).save(cam)
        if previa:
            q = T / "_camadas" / f"{c['n']}-quadro.png"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(c.get("de", 0) + 1), "-i", c["baixo"] if c["tipo"] == "famoso" else c["fonte"],
                            "-frames:v", "1", "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920", str(q)], check=True)
            Image.alpha_composite(Image.open(q).convert("RGBA"), Image.open(cam)).convert("RGB").resize((540, 960)).save(T / "_camadas" / f"{c['n']}-previa.jpg", quality=85)
            print("prévia", c["n"]); continue
        saida = T / "postar" / f"{c['n']}-{c['slug']}.mp4"
        (render_famoso(c, cam, lista, saida) if c["tipo"] == "famoso" else render_texto(c, cam, saida))
        print("ok", saida.name, flush=True)


if __name__ == "__main__":
    main()
