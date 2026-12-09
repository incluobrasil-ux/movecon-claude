"""09/12/2026: tours de casa de ~60 s da @ana.realiza com detalhes de Natal (pedido da Ana pelo Meu Claude):
"crie vídeos nos mesmos padrões e com detalhes imagem de natal".
Mesmo padrão do lote de 60 s de 07/12 (../2026-12-07-ana-10-casas/editar_60s.py): tour em 1x, arte branco e preto,
letras pequenas, sem áudio (trilha muda). Natal em detalhe: cordão de luzinhas piscando no topo, neve leve caindo,
ramo de azevinho (folhas verdes e frutinhas vermelhas) na caixa da frase e laço vermelho na caixa da entrada.
lote: lista LOTE abaixo. Uso: py -3 editar_natal_60s.py [números]
"""
import math, random, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
T = Path(__file__).resolve().parent
W, H = 1080, 1920
NEG = r"C:\Windows\Fonts\segoeuib.ttf"
PRETO = (20, 20, 20, 255)
CINZA = (90, 90, 90, 255)
BRANCO = (255, 255, 255, 255)
VERMELHO = (200, 30, 40, 255)
VERDE = (30, 110, 60, 255)
OURO = (240, 190, 70)
CIDADE = "Vitória da Conquista - BA"
HANDLE = "@ana.realiza"
V = T / "tiktok-videos"
YT = T.parent / "2026-12-05-rayane-tiktok-casas" / "originais-yt"
# (nº, origem, início, fim, frase, entrada, parcela, benefício, filtro na origem) — preenchido depois da conferência
LOTE = [
    ("21", V / "7688052610229603591.mp4", 0.0, 57.0, "Seu Natal na Casa Nova", 32000, 1250, "Aprovação para autônomos", ""),
    ("22", V / "7498791953119628599.mp4", 0.5, 60.5, "O Melhor Presente: Sua Casa", 28000, 1100, "Negocie a sua parcela", ""),
    # 09/12, Ana pediu 10: mais 8 (banco do PC + TikTok). extra tampa logo/legenda da origem
    ("23", V / "7709880961923550485.mp4", 1.0, 60.0, "Neste Natal, Casa Própria", 22000, 900, "Score baixo não é problema", "delogo=x=270:y=1245:w=540:h=75,"),
    ("24", YT / "y23-yt96_5zWhpgWw-NAO-PUBLICAR.mp4", 0.5, 57.5, "Comece 2027 na Casa Nova", 25000, 980, "Negativado também participa", "crop=iw:ih*0.89:0:0,"),
    ("25", YT / "y11-ytpiUuEWLie3w-NAO-PUBLICAR.mp4", 10.5, 70.0, "Natal com Chave Nova", 40000, 1600, "Sem juros", "crop=iw:ih*0.9:0:0,"),
    ("26", V / "7623575771012926741.mp4", 5.0, 57.0, "Presente pra Família Toda", 35000, 1400, "Parcela que cabe no bolso", ""),  # y06 saiu: homem no espelho do box
    ("27", YT / "y18-ytHPTpK4XBGj0-NAO-PUBLICAR.mp4", 2.5, 56.5, "Ano Novo, Casa Nova", 45000, 1800, "Casa nova ou usada", ""),
    ("28", YT / "y39-ytIs28Ca7bMME-NAO-PUBLICAR.mp4", 0.0, 60.0, "Seu Pedido de Natal: Uma Casa", 50000, 2000, "Escolha a casa que quiser", "eq=brightness=0.04:saturation=1.2,"),
    ("29", V / "7421559600584969478.mp4", 4.0, 61.0, "Um Lar pra Chamar de Seu", 18000, 750, "Aprovação para autônomos", ""),
    ("30", V / "7710755268782624020.mp4", 36.0, 96.0, "Saia do Aluguel em 2027", 15000, 700, "Negocie a sua parcela", ""),
]


def br(v):
    return "R$ " + f"{v:,}".replace(",", ".")


def fonte(tam):
    return ImageFont.truetype(NEG, tam)


def centro(d, r, partes, tam):
    larg = r[2] - r[0] - 40
    while True:
        f = fonte(tam); w = sum(d.textlength(t, font=f) for t, _ in partes)
        if w <= larg or tam <= 28:
            break
        tam -= 2
    asc, desc = f.getmetrics()
    x = r[0] + (r[2] - r[0] - w) / 2; y = r[1] + (r[3] - r[1] - asc - desc) / 2
    for t, c in partes:
        d.text((x, y), t, font=f, fill=c); x += d.textlength(t, font=f)


def check(d, cx, cy, s, cor):
    d.line([(cx - s * 0.5, cy), (cx - s * 0.12, cy + s * 0.4), (cx + s * 0.55, cy - s * 0.45)], fill=cor, width=int(s * 0.22), joint="curve")


def folha(d, cx, cy, ang, tam, cor):
    """Folha de azevinho: elipse girada."""
    pts = []
    for i in range(24):
        a = 2 * math.pi * i / 24
        x, y = tam * math.cos(a), tam * 0.42 * math.sin(a) * (1 + 0.18 * math.cos(6 * a))
        pts.append((cx + x * math.cos(ang) - y * math.sin(ang), cy + x * math.sin(ang) + y * math.cos(ang)))
    d.polygon(pts, fill=cor)
    d.line([(cx - tam * 0.8 * math.cos(ang), cy - tam * 0.8 * math.sin(ang)), (cx + tam * 0.8 * math.cos(ang), cy + tam * 0.8 * math.sin(ang))],
           fill=(20, 80, 40, 255), width=2)


def azevinho(d, cx, cy, s=1.0):
    folha(d, cx - 20 * s, cy, math.radians(200), 26 * s, VERDE)
    folha(d, cx + 20 * s, cy, math.radians(-20), 26 * s, VERDE)
    for dx, dy in ((-7, -6), (7, -6), (0, 6)):
        d.ellipse([cx + dx * s - 8 * s, cy + dy * s - 8 * s, cx + dx * s + 8 * s, cy + dy * s + 8 * s], fill=VERMELHO)


def laco(d, cx, cy, s=1.0):
    c = VERMELHO
    d.polygon([(cx, cy), (cx - 34 * s, cy - 20 * s), (cx - 34 * s, cy + 20 * s)], fill=c)
    d.polygon([(cx, cy), (cx + 34 * s, cy - 20 * s), (cx + 34 * s, cy + 20 * s)], fill=c)
    d.polygon([(cx - 4 * s, cy + 4 * s), (cx - 20 * s, cy + 40 * s), (cx - 10 * s, cy + 40 * s), (cx, cy + 8 * s)], fill=c)
    d.polygon([(cx + 4 * s, cy + 4 * s), (cx + 20 * s, cy + 40 * s), (cx + 10 * s, cy + 40 * s), (cx, cy + 8 * s)], fill=c)
    d.ellipse([cx - 9 * s, cy - 9 * s, cx + 9 * s, cy + 9 * s], fill=(150, 15, 25, 255))


def overlay(frase, ent, parc, ben, saida):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = fonte(52); wf = d.textlength(frase, font=f)
    rt = (int((W - wf - 110) / 2), 200, int((W + wf + 110) / 2), 296)
    d.rounded_rectangle(rt, 16, fill=BRANCO); centro(d, rt, [(frase, PRETO)], 52)
    azevinho(d, rt[0] + 10, rt[1] + 8, 1.3)
    fc = fonte(30); wc = d.textlength(CIDADE, font=fc)
    rc = (int((W - wc - 44) / 2), 308, int((W + wc + 44) / 2), 356)
    d.rounded_rectangle(rc, 24, fill=PRETO); centro(d, rc, [(CIDADE, BRANCO)], 30)
    fv = fonte(48); te = [("Entrada ", CINZA), (br(ent), PRETO)]; tp = [("Parcela ", CINZA), (br(parc), PRETO)]
    wv = max(sum(d.textlength(t, font=fv) for t, _ in x) for x in (te, tp)) + 80
    re = (int((W - wv) / 2), 1210, int((W + wv) / 2), 1292)
    d.rounded_rectangle(re, 14, fill=BRANCO); centro(d, re, te, 48)
    laco(d, re[2] - 6, re[1] + 2, 0.9)
    rp = (re[0], 1302, re[2], 1384)
    d.rounded_rectangle(rp, 14, fill=BRANCO); centro(d, rp, tp, 48)
    fb = fonte(32); wb = d.textlength(ben, font=fb)
    rb = (int((W - wb - 90) / 2), 1400, int((W + wb + 90) / 2), 1458)
    d.rounded_rectangle(rb, 29, fill=BRANCO)
    check(d, rb[0] + 34, 1429, 26, PRETO)
    asc, desc = fb.getmetrics(); d.text((rb[0] + 62, 1429 - (asc + desc) / 2), ben, font=fb, fill=PRETO)
    fz = fonte(36); tz = "Chame no WhatsApp"; wz = d.textlength(tz, font=fz)
    rz = (int((W - wz - 70) / 2), 1474, int((W + wz + 70) / 2), 1540)
    d.rounded_rectangle(rz, 33, fill=PRETO); centro(d, rz, [(tz, BRANCO)], 36)
    fa = fonte(30); wa = d.textlength(HANDLE, font=fa)
    d.text(((W - wa) / 2, 1554), HANDLE, font=fa, fill=BRANCO, stroke_width=2, stroke_fill=(0, 0, 0, 255))
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sombra.paste((0, 0, 0, 60), mask=im.split()[3])
    Image.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(6)), im).save(saida)


def luzes(estado, arq):
    """Cordão de luzinhas (vermelho, verde, dourado) em 3 arcos no topo; estado 0/1 acende lâmpadas alternadas."""
    base = Image.new("RGBA", (W, H), (0, 0, 0, 0)); glow = base.copy(); d = ImageDraw.Draw(base); g = ImageDraw.Draw(glow)
    cores = [(230, 40, 50), (40, 170, 80), OURO]
    k = 0
    for x0, x1 in [(-40, 380), (340, 740), (700, 1120)]:
        pts = [(x0 + (x1 - x0) * i / 60, 18 + 60 * math.sin(math.pi * i / 60)) for i in range(61)]
        d.line(pts, fill=(30, 40, 30, 230), width=3)
        for i in range(3, 60, 6):
            x, y = pts[i]; k += 1
            cor = cores[k % 3]; aceso = (k % 2 == estado)
            d.ellipse([x - 3, y - 2, x + 3, y + 6], fill=(30, 40, 30, 255))
            d.ellipse([x - 8, y + 4, x + 8, y + 26], fill=cor + (255 if aceso else 110,))
            if aceso:
                g.ellipse([x - 24, y - 10, x + 24, y + 38], fill=cor + (140,))
    Image.alpha_composite(glow.filter(ImageFilter.GaussianBlur(12)), base).save(arq)


def neve(arq):
    """Neve leve: tela de 1080x3840 com as duas metades iguais (rola em loop)."""
    random.seed(9)
    meia = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(meia)
    for _ in range(70):
        x, y, r = random.randint(0, W), random.randint(0, H), random.choice([3, 4, 5, 6])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, random.randint(120, 200)))
    meia = meia.filter(ImageFilter.GaussianBlur(1.2))
    im = Image.new("RGBA", (W, 2 * H), (0, 0, 0, 0)); im.paste(meia, (0, 0)); im.paste(meia, (0, H)); im.save(arq)


def render(n, src, ss, ate, frase, ent, parc, ben, extra):
    tmp = T / "_overlays"; tmp.mkdir(exist_ok=True)
    out = T / "editados"; out.mkdir(exist_ok=True)
    ov = tmp / f"{n}.png"; overlay(frase, ent, parc, ben, ov)
    lz = [tmp / f"luzes-{e}.png" for e in (0, 1)]
    for e, p in enumerate(lz):
        luzes(e, p)
    nv = tmp / "neve.png"; neve(nv)
    d = round(ate - ss, 2)
    vf = (f"[0:v]{extra}scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,"
          f"scale=w='trunc(1080*(1+0.06*t/{d:.2f})/2)*2':h=-2:eval=frame,crop=1080:1920,unsharp=5:5:0.4,eq=contrast=1.04:saturation=1.05[b];"
          f"[4:v]format=rgba[nv];[b][nv]overlay=x=0:y='mod(t*70,1920)-1920'[b1];"
          f"[1:v]format=rgba,fade=in:st=0:d=0.3:alpha=1[o];[b1][o]overlay=0:0[b2];"
          f"[b2][2:v]overlay=0:0:enable='lt(mod(t,1.2),0.6)'[b3];[b3][3:v]overlay=0:0:enable='gte(mod(t,1.2),0.6)',format=yuv420p[v]")
    saida = out / f"{n}-ana-casa-natal-60s-entrada-{ent // 1000}mil.mp4"
    lp = ["-loop", "1", "-t", f"{d:.2f}", "-i"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.2f}", "-t", f"{d:.2f}", "-i", str(src),
                    *lp, str(ov), *lp, str(lz[0]), *lp, str(lz[1]), *lp, str(nv),
                    "-f", "lavfi", "-t", f"{d:.2f}", "-i", "anullsrc=r=48000:cl=stereo",
                    "-filter_complex", vf, "-map", "[v]", "-map", "5:a", "-t", f"{d:.2f}",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", "30",
                    "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", str(saida)], check=True)
    print(saida.name, f"{d:.0f}s", br(ent), br(parc), ben, flush=True)


if __name__ == "__main__":
    so = sys.argv[1:]
    for x in LOTE:
        if not so or x[0] in so:
            render(*x)
