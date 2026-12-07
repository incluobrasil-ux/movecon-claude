"""07/12/2026, noite: Reels de casa de ~60 s para a @ana.realiza (pedido da Ana pelo Meu Claude):
"crie vídeos mais longos em torno de 60 segundos, pegue vídeos de CASAS, e que mostre mais os detalhes. Deixe sem áudio.
Deixe com cores mais básicas".
Como fica: tour em velocidade normal (1x) com aproximação lenta; letras pequenas (v2 de 07/12) em branco e preto;
"Chame no WhatsApp" em preto; trilha de áudio muda (silêncio) para o Instagram aceitar e a Ana pôr música no app.
Uso: py -3 editar_60s.py [números]
"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
T = Path(__file__).resolve().parent
TR = T.parent
W, H = 1080, 1920
NEG = r"C:\Windows\Fonts\segoeuib.ttf"
PRETO = (20, 20, 20, 255)
CINZA = (90, 90, 90, 255)
BRANCO = (255, 255, 255, 255)
CIDADE = "Vitória da Conquista - BA"
HANDLE = "@ana.realiza"
IM = TR / "2026-11-25-brutos-imoveis"
RY = TR / "2026-12-07-rayane-10-casas/originais"
YT = TR / "2026-12-05-rayane-tiktok-casas/originais-yt"
# (nº, origem, início, fim, frase, entrada, parcela, benefício, filtro na origem)
LOTE = [
    ("11", YT / "y00-yt3_AVhlkC7Mk-NAO-PUBLICAR.mp4", 2.0, 62.0, "Conheça cada Detalhe", 50000, 2000, "Aprovação para autônomos", ""),
    ("12", YT / "y26-ytsm90feTVR94-NAO-PUBLICAR.mp4", 1.0, 61.0, "Sua Casa Própria Parcelada", 20000, 850, "Negocie a sua parcela", "delogo=x=545:y=1160:w=130:h=116,"),
    ("13", IM / "casas-extra/15-sobrado-piscina-condominio-cambe-pr-850mil.mp4", 30.0, 90.0, "Um Sobrado para a Família", 45000, 1800, "Sem juros", ""),
    ("14", IM / "aprovados/04-casa-condominio-cambe-pr-550mil.mp4", 28.0, 88.0, "Saia do Aluguel", 30000, 1200, "Score baixo não é problema", ""),
    ("15", RY / "c04-2311432449673199-NAO-PUBLICAR.mp4", 0.3, 59.3, "Morar no que é Seu", 35000, 1400, "Negativado também participa", ""),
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


def overlay(frase, ent, parc, ben, saida):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = fonte(52); wf = d.textlength(frase, font=f)
    rt = (int((W - wf - 80) / 2), 190, int((W + wf + 80) / 2), 286)
    d.rounded_rectangle(rt, 16, fill=BRANCO); centro(d, rt, [(frase, PRETO)], 52)
    fc = fonte(30); wc = d.textlength(CIDADE, font=fc)
    rc = (int((W - wc - 44) / 2), 298, int((W + wc + 44) / 2), 346)
    d.rounded_rectangle(rc, 24, fill=PRETO); centro(d, rc, [(CIDADE, BRANCO)], 30)
    fv = fonte(48); te = [("Entrada ", CINZA), (br(ent), PRETO)]; tp = [("Parcela ", CINZA), (br(parc), PRETO)]
    wv = max(sum(d.textlength(t, font=fv) for t, _ in x) for x in (te, tp)) + 80
    re = (int((W - wv) / 2), 1210, int((W + wv) / 2), 1292)
    d.rounded_rectangle(re, 14, fill=BRANCO); centro(d, re, te, 48)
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


def render(n, src, ss, ate, frase, ent, parc, ben, extra):
    tmp = T / "_overlays"; tmp.mkdir(exist_ok=True)
    out = T / "editados-60s"; out.mkdir(exist_ok=True)
    ov = tmp / f"60s-{n}.png"; overlay(frase, ent, parc, ben, ov)
    d = round(ate - ss, 2)
    vf = (f"[0:v]{extra}scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,"
          f"scale=w='trunc(1080*(1+0.06*t/{d:.2f})/2)*2':h=-2:eval=frame,crop=1080:1920,unsharp=5:5:0.4,eq=contrast=1.04:saturation=1.05[b];"
          f"[1:v]format=rgba,fade=in:st=0:d=0.3:alpha=1[o];[b][o]overlay=0:0[v]")
    saida = out / f"{n}-ana-casa-60s-entrada-{ent // 1000}mil.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.2f}", "-t", f"{d:.2f}", "-i", str(src),
                    "-loop", "1", "-t", f"{d:.2f}", "-i", str(ov), "-f", "lavfi", "-t", f"{d:.2f}", "-i", "anullsrc=r=48000:cl=stereo",
                    "-filter_complex", vf, "-map", "[v]", "-map", "2:a", "-t", f"{d:.2f}",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", "30",
                    "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", str(saida)], check=True)
    print(saida.name, f"{d:.0f}s", br(ent), br(parc), ben, flush=True)


if __name__ == "__main__":
    so = sys.argv[1:]
    for x in LOTE:
        if not so or x[0] in so:
            render(*x)
