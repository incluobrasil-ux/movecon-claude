"""Tema visual da Ana Carolina, @ana.realiz.autos (pedido dela pelo Meu Claude, 05/12/2026):
frases curtas e chamativas em letras grandes, vermelho, branco e dourado; vídeo dinâmico; entrada e parcela progressivas.

O que entra na tela (posições do Padrão mínimo de edição, A2, com a frase grande no topo):
  - topo: frase grande em 2 tempos (frase1 do início até ~45% do vídeo, frase2 até o fim), branca com palavra-chave
    em dourado e contorno preto; entra com um "pop" curto;
  - meio-alto: cartão vermelho "ENTRADA" + valor em dourado e faixa branca "PARCELAS DE R$ Y" em vermelho;
  - modelo em etiqueta branca e @ em etiqueta preta com letra dourada;
  - rodapé "CLIQUE NO LINK / E FALE DIRETAMENTE NO WHATSAPP" branco com filete dourado, a partir de 1,2 s;
  - imagem com aproximação lenta de 6% (movimento), nitidez leve e contraste; música liberada a -14 LUFS.
Sem aviso legal na arte (Compliance A): "simulação ilustrativa" e "vídeo ilustrativo" vão na legenda.

lote.json: [{"arquivo": "...mp4", "saida": "...mp4", "modelo": "Hilux SRX 2024", "entrada": "R$ 25.000",
             "parcela": "R$ 1.200", "frase1": ["SUA PRÓXIMA", "*CONQUISTA*", "COMEÇA AGORA!"], "frase2": [...],
             "musica": 3 | "...mp3" | "original" | "app", "musica_in": 0}]
  Na frase, a linha entre *asteriscos* sai em dourado.
Uso: py -3 editar_reel_ana.py lote.json --handle @ana.realiz.autos"""
import importlib.util, json, subprocess, sys, argparse
from pathlib import Path

COFRE = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("editar_reel", COFRE / "07-Ferramentas/scripts/edicao/editar_reel.py")
er = importlib.util.module_from_spec(spec); spec.loader.exec_module(er)
Image, ImageDraw, ImageFilter, ImageFont = er.Image, er.ImageDraw, er.ImageFilter, er.ImageFont
W, H = er.W, er.H
VERMELHO = (214, 18, 38, 255)
VERMELHO_ESC = (150, 8, 22, 255)
BRANCO = (255, 255, 255, 255)
PRETO = (10, 10, 10, 255)
OURO_CLARO, OURO_ESC = (255, 232, 140), (212, 150, 18)
POPPINS_XB = str(er.F / "Poppins-ExtraBold.ttf")
POPPINS_B = str(er.F / "Poppins-Bold.ttf")
CONDENSADA = str(er.F / "BarlowCondensed-ExtraBold.ttf")


def dourado(tam):
    """Gradiente dourado vertical do tamanho pedido."""
    g = Image.new("RGBA", tam)
    d = ImageDraw.Draw(g)
    for y in range(tam[1]):
        k = y / max(1, tam[1] - 1)
        c = tuple(int(OURO_CLARO[i] + (OURO_ESC[i] - OURO_CLARO[i]) * k) for i in range(3))
        d.line([(0, y), (tam[0], y)], fill=c + (255,))
    return g


def texto(im, xy, s, f, cor, contorno=0, cor_contorno=PRETO, ancora="la"):
    """Escreve texto; cor = tupla ou "ouro" (gradiente). Contorno grosso para ler em cima de qualquer fundo."""
    d = ImageDraw.Draw(im)
    if contorno:
        d.text(xy, s, font=f, fill=cor_contorno, stroke_width=contorno, stroke_fill=cor_contorno, anchor=ancora)
    if cor == "ouro":
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).text(xy, s, font=f, fill=255, anchor=ancora)
        im.paste(dourado(im.size), (0, 0), m)
    else:
        d.text(xy, s, font=f, fill=cor, anchor=ancora)


def sombra(im, raio=8, alfa=110):
    s = Image.new("RGBA", im.size, (0, 0, 0, 0)); s.paste((0, 0, 0, alfa), mask=im.split()[3])
    return Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(raio)), im)


def frase_png(linhas, saida):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    y = 150
    for ln in linhas:
        ouro = ln.startswith("*") and ln.endswith("*")
        s = ln.strip("*")
        tam = 118 if ouro else 84
        f = ImageFont.truetype(POPPINS_XB, tam)
        while ImageDraw.Draw(im).textlength(s, font=f) > W - 90:
            tam -= 4; f = ImageFont.truetype(POPPINS_XB, tam)
        texto(im, (W // 2, y), s, f, "ouro" if ouro else BRANCO, contorno=9 if ouro else 7, ancora="mt")
        y += int(tam * 1.12)
    sombra(im, 10, 140).save(saida)
    return y


def valores_png(modelo, entrada, parcela, handle, y0, saida):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0, larg = 90, 640
    fl = ImageFont.truetype(CONDENSADA, 50)
    fv = ImageFont.truetype(CONDENSADA, 128)
    # cartão vermelho da entrada
    h1 = 232
    d.rounded_rectangle([x0, y0, x0 + larg, y0 + h1], 26, fill=VERMELHO, outline=(255, 214, 90, 255), width=5)
    d.rounded_rectangle([x0 + 10, y0 + h1 - 22, x0 + larg - 10, y0 + h1 - 10], 6, fill=VERMELHO_ESC)
    texto(im, (x0 + 34, y0 + 22), "ENTRADA DE", fl, BRANCO)
    texto(im, (x0 + 30, y0 + 78), entrada, fv, "ouro", contorno=4, cor_contorno=VERMELHO_ESC)
    # faixa branca da parcela
    fp = ImageFont.truetype(CONDENSADA, 74)
    t2 = f"PARCELAS DE {parcela}"
    w2 = int(d.textlength(t2, font=fp)) + 64
    y2 = y0 + h1 + 16
    d.rounded_rectangle([x0, y2, x0 + max(w2, 420), y2 + 100], 20, fill=BRANCO)
    texto(im, (x0 + 32, y2 + 50), t2, fp, VERMELHO, ancora="lm")
    # modelo e @
    fm, fh = ImageFont.truetype(CONDENSADA, 52), ImageFont.truetype(POPPINS_B, 32)
    y3 = y2 + 122
    wm = int(d.textlength(modelo.upper(), font=fm)) + 36
    d.rounded_rectangle([x0, y3, x0 + wm, y3 + 70], 12, fill=BRANCO)
    texto(im, (x0 + 18, y3 + 35), modelo.upper(), fm, PRETO, ancora="lm")
    y4 = y3 + 82
    wh = int(d.textlength(handle, font=fh)) + 36
    d.rounded_rectangle([x0, y4, x0 + wh, y4 + 58], 12, fill=(0, 0, 0, 225))
    texto(im, (x0 + 18, y4 + 29), handle, fh, "ouro", ancora="lm")
    sombra(im).save(saida)


def cta_png(saida):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(CONDENSADA, 72)
    d.rounded_rectangle([W // 2 - 110, 1562, W // 2 + 110, 1569], 3, fill=(240, 190, 40, 255))
    for i, linha in enumerate(["CLIQUE NO LINK", "E FALE DIRETAMENTE NO WHATSAPP"]):
        texto(im, (W // 2, 1592 + i * 80), linha, f, BRANCO, contorno=4, ancora="mt")
    sombra(im, 6, 120).save(saida)


def editar(p, handle, tmp):
    er.conferir_entrada(p)
    base = Path(p["saida"]).stem
    f1, f2, vv, ct = (tmp / f"{base}-{k}.png" for k in ("f1", "f2", "val", "cta"))
    yf = max(frase_png(p["frase1"], f1), frase_png(p["frase2"], f2))
    valores_png(p["modelo"], p["entrada"], p["parcela"], handle, max(yf + 40, 560), vv)
    cta_png(ct)
    d = min(er.dur(p["arquivo"]), 15.0)
    tc = round(d * 0.45, 2)
    vf = (f"[0:v]scale=1080:1920:flags=lanczos,setsar=1,fps=30,"
          f"scale=w='trunc(1080*(1+0.06*t/{d:.2f})/2)*2':h=-2:eval=frame,crop=1080:1920,"
          f"unsharp=5:5:0.6,eq=contrast=1.06:saturation=1.12[b];"
          f"[1:v]format=rgba,fade=out:st={tc - 0.15:.2f}:d=0.15:alpha=1[h1];"
          f"[2:v]format=rgba,fade=in:st={tc:.2f}:d=0.25:alpha=1[h2];"
          f"[4:v]format=rgba,fade=in:st=1.2:d=0.25:alpha=1[c];"
          f"[b][3:v]overlay=0:0[x1];[x1][h1]overlay=0:0:enable='lt(t,{tc:.2f})'[x2];"
          f"[x2][h2]overlay=0:0:enable='gte(t,{tc:.2f})'[x3];[x3][c]overlay=0:0:enable='gte(t,1.2)'[v];")
    modo = str(p.get("musica", "")).strip().lower()
    ent = ["-loop", "1", "-t", f"{d:.2f}"]
    imgs = [*ent, "-i", str(f1), *ent, "-i", str(f2), *ent, "-i", str(vv), *ent, "-i", str(ct)]
    if modo == "app":
        vf += f"[5:a]atrim=0:{d:.2f},asetpts=PTS-STARTPTS[a]"
        musica = ["-f", "lavfi", "-t", f"{d:.2f}", "-i", "anullsrc=r=48000:cl=stereo"]
    else:
        fa = "[0:a]" if modo == "original" else "[5:a]"
        vf += f"{fa}atrim=0:{d:.2f},asetpts=PTS-STARTPTS,afade=t=in:d=0.3,afade=t=out:st={d - 0.7:.2f}:d=0.7,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
        musica = [] if modo == "original" else ["-ss", str(p.get("musica_in", 0)), "-i", p["musica"]]
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", p["arquivo"], *imgs, *musica, "-filter_complex", vf,
           "-map", "[v]", "-map", "[a]", "-t", f"{d:.2f}", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
           "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
           "-movflags", "+faststart", p["saida"]]
    subprocess.run(cmd, check=True)
    print(Path(p["saida"]).name, f"{d:.1f}s", p["entrada"], p["parcela"], flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lote"); ap.add_argument("--handle", required=True); ap.add_argument("--so", nargs="*")
    a = ap.parse_args()
    lote = json.load(open(a.lote, encoding="utf-8"))
    tmp = Path(a.lote).parent / "_overlays"; tmp.mkdir(exist_ok=True)
    for p in lote:
        if a.so and not any(Path(p["saida"]).name.startswith(s) for s in a.so):
            continue
        Path(p["saida"]).parent.mkdir(parents=True, exist_ok=True)
        editar(p, a.handle, tmp)


if __name__ == "__main__":
    main()
