"""07/12/2026: 10 Reels de casa para a @ana.realiza (pedido da Ana Carolina pelo Meu Claude).
Pedido: "crie 10 anúncios de imóveis de acordo o padrão do perfil @ana.realiza, deixando mais simples, com entradas variáveis
entre 15mil até 55mil. Coloque uma frase atrativa e os valores, e em cada anúncio você cite um benefício como (parcela fixa,
aprovação para autônomos, negativados, score baixo, negocie a parcela e etc) + a chamativa para o WhatsApp."

Estilo: o v2 simples da @ana.realiza (05/12, ../2026-12-05-casas-simples-ana-pietra/editar_simples.py), mais limpo:
  - topo: caixa branca com a frase atrativa colorida + faixa da cor com "Vitória da Conquista - BA";
  - embaixo: "Entrada R$ X" e "Parcela R$ Y" em caixas brancas; selo do benefício na cor do vídeo;
  - botão verde "Chame no WhatsApp" + @ana.realiza pequeno;
  - casa em tela cheia, 1,25x mais rápida, aproximação lenta; música liberada (Pixabay, 22/10) a -14 LUFS.
Sem aviso legal na arte (Compliance A): "imagens ilustrativas" vai na legenda.
Uso: py -3 editar.py [números]
"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
T = Path(__file__).resolve().parent
TR = T.parent
COFRE = TR.parent
MUS = COFRE / "_arquivo-grok/movecon/criativos/musica/2026-10-22"
W, H = 1080, 1920
NEG = r"C:\Windows\Fonts\segoeuib.ttf"
GRAFITE = (34, 34, 34, 255)
VERDE = (20, 140, 60, 255)
ZAP = (37, 211, 102, 255)
BRANCO = (255, 255, 255, 255)
CORES = [(211, 47, 47), (21, 101, 192), (46, 125, 50), (230, 100, 0), (106, 27, 154), (0, 131, 143), (194, 24, 91),
         (211, 47, 47), (21, 101, 192), (230, 100, 0)]
CIDADE = "Vitória da Conquista - BA"
HANDLE = "@ana.realiza"
VELOC = 1.25
TRILHAS = [("trator/02-apalonbeats-country-576328.mp3", 0.67), ("bmw/03-rockot-experimental-cinematic-hip-hop-315904.mp3", 12.35),
           ("trator/03-kontraa-whip-afro-dancehall-music-110235.mp3", 17.3), ("bmw/01-kontraa-goldn-uk-drill-music-116392.mp3", 6.27),
           ("trator/01-folk_tales-country-countryside_19sec-610102.mp3", 0.0)]
IM = TR / "2026-11-25-brutos-imoveis"
RY = TR / "2026-12-07-rayane-10-casas/originais"
JY = TR / "2026-12-03-imoveis-joyceliraah/candidatos"
# (nº, origem, início, fim, frase, entrada, parcela, benefício, filtro extra na origem)
LOTE = [
    ("01", RY / "c17-1198273979550336-NAO-PUBLICAR.mp4", 8.0, 21.5, "Saia do Aluguel", 15000, 700, "Aprovação para autônomos", ""),
    ("02", RY / "c04-2311432449673199-NAO-PUBLICAR.mp4", 0.3, 19.0, "Sua Casa Própria Começa Aqui", 18000, 800, "Negativado também participa", ""),
    ("03", IM / "casas-extra/13-casa-cidade-morumbi-695mil.mp4", 0.0, 17.0, "Chega de Pagar Aluguel", 22000, 900, "Score baixo não é problema", ""),
    ("04", IM / "aprovados/03-casa-cuia-geisel-450mil.mp4", 6.5, 25.5, "Realize o Sonho da Casa Própria", 25000, 980, "Negocie a sua parcela", ""),
    ("05", IM / "aprovados/04-casa-condominio-cambe-pr-550mil.mp4", 8.0, 27.0, "Compre sua Casa Parcelada", 28000, 1100, "Sem juros", ""),
    ("06", IM / "aprovados/08-casa-quintal-piovesan-750mil.mp4", 10.5, 26.0, "Troque o Aluguel pela Parcela", 32000, 1250, "Pode usar o seu FGTS", ""),
    ("07", RY / "c09-997360130112383-NAO-PUBLICAR.mp4", 13.5, 32.5, "Sua Família Merece uma Casa", 38000, 1500, "Parcela que cabe no bolso", ""),
    ("08", IM / "casas-extra/14-casa-piscina-mangabeira-780mil.mp4", 24.0, 43.0, "Morar no que é Seu", 42000, 1650, "Escolha a casa que quiser", ""),
    ("09", JY / "1024660420479780.mp4", 0.0, 19.0, "A Casa dos Seus Sonhos", 48000, 1900, "Casa nova ou usada", ""),
    ("10", IM / "casas-extra/15-sobrado-piscina-condominio-cambe-pr-850mil.mp4", 8.0, 27.0, "Seu Lar Está Mais Perto", 55000, 2200, "Aprovação para autônomos", ""),
]


def br(v):
    return "R$ " + f"{v:,}".replace(",", ".")


def fonte(tam):
    return ImageFont.truetype(NEG, tam)


def centro(d, r, partes, tam):
    """partes = [(texto, cor)] centralizadas na caixa r=(x0,y0,x1,y1); diminui a letra até caber."""
    larg = r[2] - r[0] - 50
    while True:
        f = fonte(tam); w = sum(d.textlength(t, font=f) for t, _ in partes)
        if w <= larg or tam <= 30:
            break
        tam -= 2
    asc, desc = f.getmetrics()
    x = r[0] + (r[2] - r[0] - w) / 2; y = r[1] + (r[3] - r[1] - asc - desc) / 2
    for t, c in partes:
        d.text((x, y), t, font=f, fill=c); x += d.textlength(t, font=f)


def check(d, cx, cy, s, cor):
    d.line([(cx - s * 0.5, cy), (cx - s * 0.12, cy + s * 0.4), (cx + s * 0.55, cy - s * 0.45)], fill=cor, width=int(s * 0.22), joint="curve")


def balao_zap(d, cx, cy, r):
    """Ícone simples de conversa (círculo com rabinho e telefone estilizado), branco."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=BRANCO, width=max(3, r // 4))
    d.polygon([(cx - r * 0.75, cy + r * 0.55), (cx - r * 1.05, cy + r * 1.05), (cx - r * 0.35, cy + r * 0.9)], fill=BRANCO)
    d.ellipse([cx - r * 0.3, cy - r * 0.3, cx + r * 0.3, cy + r * 0.3], fill=BRANCO)


def overlay(frase, ent, parc, beneficio, cor, saida):
    """v2 (07/12, pedido da Ana: "deixe as caligrafia menores é simples"): letras menores, caixas mais finas, sem contorno."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = cor + (255,)
    f = fonte(54); wf = d.textlength(frase, font=f)
    rt = (int((W - wf - 80) / 2), 190, int((W + wf + 80) / 2), 290)
    d.rounded_rectangle(rt, 18, fill=BRANCO)
    centro(d, rt, [(frase, c)], 54)
    fc = fonte(32); wc = d.textlength(CIDADE, font=fc)
    rc = (int((W - wc - 48) / 2), 302, int((W + wc + 48) / 2), 354)
    d.rounded_rectangle(rc, 26, fill=c)
    centro(d, rc, [(CIDADE, BRANCO)], 32)
    fv = fonte(50); te = [("Entrada ", GRAFITE), (br(ent), VERDE)]; tp = [("Parcela ", GRAFITE), (br(parc), c)]
    wv = max(sum(d.textlength(t, font=fv) for t, _ in x) for x in (te, tp)) + 80
    re = (int((W - wv) / 2), 1200, int((W + wv) / 2), 1286)
    d.rounded_rectangle(re, 16, fill=BRANCO); centro(d, re, te, 50)
    rp = (re[0], 1298, re[2], 1384)
    d.rounded_rectangle(rp, 16, fill=BRANCO); centro(d, rp, tp, 50)
    fb = fonte(34); wb = d.textlength(beneficio, font=fb)
    rb = (int((W - wb - 96) / 2), 1402, int((W + wb + 96) / 2), 1464)
    d.rounded_rectangle(rb, 31, fill=c)
    check(d, rb[0] + 36, 1433, 28, BRANCO)
    asc, desc = fb.getmetrics(); d.text((rb[0] + 66, 1433 - (asc + desc) / 2), beneficio, font=fb, fill=BRANCO)
    fz = fonte(38); tz = "Chame no WhatsApp"; wz = d.textlength(tz, font=fz)
    rz = (int((W - wz - 110) / 2), 1482, int((W + wz + 110) / 2), 1552)
    d.rounded_rectangle(rz, 35, fill=ZAP)
    balao_zap(d, rz[0] + 42, 1517, 17)
    asc, desc = fz.getmetrics(); d.text((rz[0] + 78, 1517 - (asc + desc) / 2), tz, font=fz, fill=BRANCO)
    fa = fonte(30); wa = d.textlength(HANDLE, font=fa)
    d.text(((W - wa) / 2, 1566), HANDLE, font=fa, fill=BRANCO, stroke_width=2, stroke_fill=(0, 0, 0, 255))
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sombra.paste((0, 0, 0, 70), mask=im.split()[3])
    Image.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(6)), im).save(saida)


def render(i, n, src, ss, ate, frase, ent, parc, ben, extra):
    tmp = T / "_overlays"; tmp.mkdir(exist_ok=True)
    out = T / "editados-v2"; out.mkdir(exist_ok=True)
    ov = tmp / f"{n}.png"
    overlay(frase, ent, parc, ben, CORES[i], ov)
    d = round((ate - ss) / VELOC, 2)
    mus, mi = TRILHAS[i % len(TRILHAS)]
    vf = (f"[0:v]{extra}setpts=(PTS-STARTPTS)/{VELOC},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,"
          f"scale=w='trunc(1080*(1+0.05*t/{d:.2f})/2)*2':h=-2:eval=frame,crop=1080:1920,unsharp=5:5:0.5,eq=contrast=1.05:saturation=1.1[b];"
          f"[1:v]format=rgba,fade=in:st=0:d=0.3:alpha=1[o];[b][o]overlay=0:0[v];"
          f"[2:a]atrim=0:{d:.2f},asetpts=PTS-STARTPTS,afade=t=in:d=0.3,afade=t=out:st={d - 0.8:.2f}:d=0.8,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    saida = out / f"{n}-ana-casa-entrada-{ent // 1000}mil.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.2f}", "-t", f"{ate - ss:.2f}", "-i", str(src),
                    "-loop", "1", "-t", f"{d:.2f}", "-i", str(ov), "-ss", str(mi), "-i", str(MUS / mus),
                    "-filter_complex", vf, "-map", "[v]", "-map", "[a]", "-t", f"{d:.2f}",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", "30",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(saida)], check=True)
    print(saida.name, f"{d:.1f}s", br(ent), br(parc), ben, flush=True)


if __name__ == "__main__":
    so = sys.argv[1:]
    for i, x in enumerate(LOTE):
        if not so or x[0] in so:
            render(i, *x)
