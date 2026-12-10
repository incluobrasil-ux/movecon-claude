"""10/12/2026: catálogo de anúncios de picape para @ana.realiz.autos (Haíra Veículos), pedido da Ana Carolina pelo CRM.
Pedido: Hilux, Strada, S10, Saveiro, Amarok, RAM, Ranger, Frontier, L200, Titano, F-150, Silverado...; referência de
valores e apresentação da @raisa_consorcio (sem copiar); vídeos COLORIDOS e VARIADOS (cada um com sua combinação de cores),
elementos gráficos, textos em movimento e transições sem poluir; 40 a 50 s; em TODOS: Instagram @ana.realiz.autos e
WhatsApp (77) 98107-9578 em área fixa. "Não invente preços, anos, versões, parcelas ou condições": ano, versão, motor,
km e destaques vêm do texto do anúncio de origem; entrada e parcela vêm da tabela Alpha 4659 (contas_lance.py da Raisa).

Layout "janela": fundo colorido com padrão (listras, bolinhas ou círculos), o carro numa janela grande no meio
(corte do meio do vídeo de origem: tira o título da loja no alto e a legenda embaixo), e por cima:
  chamada (desliza da esquerda) -> modelo e ano/versão (desliza da direita) -> destaques do anúncio trocando a cada
  ~5 s -> cartão de condições (sobe) -> faixa "chame no WhatsApp" nos últimos 6 s -> rodapé fixo com Instagram e WhatsApp.
Vídeo mudo (a música entra no app). Uso: py -3 editar_ana_autos.py [lote.json] [números]"""
import json, math, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.stdout.reconfigure(encoding="utf-8")
T = Path(__file__).resolve().parent
W, H = 1080, 1920
INSTAGRAM = "@ana.realiz.autos"
WHATSAPP = "(77) 98107-9578"
BR = lambda v: f"{v:,.0f}".replace(",", ".")

# janela do carro
WX, WY, WW, WH = 40, 420, 1000, 830
CHIP_Y, CARTAO_Y, RODAPE_Y = 1268, 1338, 1600

# combinações: forte, escura, destaque, clara
PALETAS = {
    "rosa_roxo": ((222, 52, 138), (58, 18, 104), (196, 156, 255), (255, 224, 240)),
    "azul_verdeagua": ((26, 98, 226), (8, 34, 96), (0, 205, 188), (212, 236, 255)),
    "laranja_goiaba": ((242, 112, 22), (118, 28, 40), (255, 122, 132), (255, 232, 210)),
    "verde_lilas": ((20, 156, 88), (6, 66, 40), (204, 166, 255), (214, 250, 230)),
    "roxo_laranja": ((112, 54, 204), (42, 16, 92), (255, 152, 40), (236, 224, 255)),
    "vermelho_amarelo": ((210, 30, 42), (92, 8, 16), (255, 204, 44), (255, 222, 222)),
    "verdeagua_rosa": ((0, 166, 156), (0, 66, 70), (255, 92, 164), (206, 248, 242)),
    "goiaba_azul": ((238, 92, 102), (104, 24, 46), (92, 172, 255), (255, 226, 222)),
    "lilas_verde": ((150, 102, 222), (58, 30, 108), (64, 212, 124), (242, 232, 255)),
}

LOTE = T / next((a for a in sys.argv[1:] if a.endswith('.json')), 'lote.json')
VIDEOS = json.load(open(LOTE, encoding="utf-8")) if LOTE.exists() else []


def fonte(tam, nome="seguibl.ttf"):
    return ImageFont.truetype("C:/Windows/Fonts/" + nome, tam)


def sombra(im, alfa=110, raio=8):
    s = Image.new("RGBA", im.size, (0, 0, 0, 0)); s.paste((0, 0, 0, alfa), mask=im.split()[3])
    return Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(raio)), im)


def ajusta(texto, tam, larg, nome="seguibl.ttf", minimo=26):
    f = fonte(tam, nome)
    while f.getlength(texto) > larg and f.size > minimo:
        f = fonte(f.size - 2, nome)
    return f


# ---------- camadas fixas ----------
def camada_fundo(p, padrao, saida):
    forte, escura, dest, clara = p
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):  # degradê vertical forte -> escura -> forte
        k = abs(y / H - 0.5) * 2
        c = tuple(int(escura[i] + (forte[i] - escura[i]) * k) for i in range(3))
        d.line([(0, y), (W, y)], fill=c + (255,))
    pat = Image.new("RGBA", (W, H), (0, 0, 0, 0)); q = ImageDraw.Draw(pat)
    if padrao == "listras":
        for x in range(-H, W, 90):
            q.line([(x, H), (x + H, 0)], fill=dest + (34,), width=26)
    elif padrao == "bolinhas":
        for yy in range(0, H, 64):
            for xx in range((yy // 64) % 2 * 32, W, 64):
                q.ellipse([xx - 7, yy - 7, xx + 7, yy + 7], fill=clara + (40,))
    else:  # circulos
        for (cx, cy, r) in [(980, 160, 260), (90, 1420, 300), (1010, 1880, 220), (60, 300, 120)]:
            q.ellipse([cx - r, cy - r, cx + r, cy + r], outline=dest + (70,), width=22)
            q.ellipse([cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55], fill=clara + (26,))
    im = Image.alpha_composite(im, pat)
    # moldura da janela: sombra + borda em destaque
    fr = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(fr)
    g.rounded_rectangle([WX - 10, WY - 10, WX + WW + 10, WY + WH + 10], 42, fill=dest + (255,))
    im = Image.alpha_composite(im, sombra(fr, 150, 18))
    im.save(saida)


def camada_mascara(saida):
    m = Image.new("L", (WW, WH), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, WW - 1, WH - 1], 34, fill=255)
    m.save(saida)


def camada_rodape(p, saida):
    forte, escura, dest, clara = p
    im = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0, x1, y0, y1 = 70, 1010, 20, 220
    d.rounded_rectangle([x0, y0, x1, y1], 36, fill=(255, 255, 255, 250))
    d.rounded_rectangle([x0, y0, x0 + 22, y1], 11, fill=dest + (255,))
    f = fonte(42, "seguisb.ttf"); fb = fonte(44)
    for k, (rot, val) in enumerate([("Instagram ", INSTAGRAM), ("WhatsApp ", WHATSAPP)]):
        y = y0 + 34 + k * 84; s = 58; x = x0 + 60
        if k == 0:
            d.rounded_rectangle([x, y, x + s, y + s], 16, fill=forte + (255,))
            r = s * 0.22; cx, cy = x + s / 2, y + s / 2
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 255, 255, 255), width=5)
            d.ellipse([x + s * 0.7, y + s * 0.2, x + s * 0.82, y + s * 0.32], fill=(255, 255, 255, 255))
        else:
            d.ellipse([x, y, x + s, y + s], fill=(37, 211, 102, 255))
            d.polygon([(x + 4, y + s), (x + s * 0.18, y + s * 0.62), (x + s * 0.42, y + s * 0.86)], fill=(37, 211, 102, 255))
            d.text((x + s / 2, y + s / 2 - 1), "✆", font=fonte(38, "seguisym.ttf"), fill=(255, 255, 255, 255), anchor="mm")
        tx = x + s + 22
        d.text((tx, y + s / 2), rot, font=f, fill=escura + (255,), anchor="lm")
        d.text((tx + f.getlength(rot), y + s / 2), val, font=fb, fill=forte + (255,), anchor="lm")
    sombra(im, 120, 10).save(saida)


def camada_chamada(p, chamada, saida):
    forte, escura, dest, clara = p
    linhas = [chamada]
    if fonte(56).getlength(chamada) > 900:  # frase longa: 2 linhas
        p_ = chamada.split(); k = min(range(1, len(p_)), key=lambda i: abs(len(" ".join(p_[:i])) - len(" ".join(p_[i:]))))
        linhas = [" ".join(p_[:k]), " ".join(p_[k:])]
    f = fonte(56)
    while max(f.getlength(l) for l in linhas) > 900 and f.size > 34: f = fonte(f.size - 2)
    tw = max(f.getlength(l) for l in linhas); w = int(tw + 90); h = 104 if len(linhas) == 1 else 168
    im = Image.new("RGBA", (W, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0, y0 = int((W - w) / 2), 60 if len(linhas) == 1 else 14
    d.rounded_rectangle([x0 + 10, y0 + 10, x0 + w + 10, y0 + h + 10], 30, fill=escura + (255,))
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 30, fill=dest + (255,))
    for j, l in enumerate(linhas):
        d.text((W / 2, y0 + h / 2 + (j - (len(linhas) - 1) / 2) * 66), l, font=f, fill=escura + (255,), anchor="mm")
    sombra(im, 100).save(saida)


def camada_modelo(p, modelo, linha2, saida):
    forte, escura, dest, clara = p
    im = Image.new("RGBA", (W, 250), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ajusta(modelo, 80, W - 120, minimo=48)
    d.text((W / 2, 10), modelo, font=f, fill=(255, 255, 255, 255), anchor="mt", stroke_width=4, stroke_fill=escura + (255,))
    y = 10 + f.size + 22
    f2 = ajusta(linha2, 38, W - 200, "seguisb.ttf")
    tw = f2.getlength(linha2); x0 = (W - tw - 64) / 2
    d.rounded_rectangle([x0, y, x0 + tw + 64, y + 62], 31, fill=clara + (255,))
    d.text((W / 2, y + 31), linha2, font=f2, fill=escura + (255,), anchor="mm")
    sombra(im, 120).save(saida)


def camada_chip(p, texto, saida):
    forte, escura, dest, clara = p
    f = ajusta("✔ " + texto, 40, 900, "seguisb.ttf")
    t = texto; tw = f.getlength(t) + 70
    im = Image.new("RGBA", (W, 90), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0 = (W - tw - 30) / 2
    d.rounded_rectangle([x0, 6, x0 + tw + 30, 80], 37, fill=escura + (245,))
    d.ellipse([x0 + 14, 17, x0 + 66, 69], fill=dest + (255,))
    d.text((x0 + 40, 43), "✔", font=fonte(30, "seguisym.ttf"), fill=escura + (255,), anchor="mm")
    d.text((x0 + 82, 43), t, font=f, fill=(255, 255, 255, 255), anchor="lm")
    sombra(im, 90, 6).save(saida)


def camada_cartao(p, entrada, parcela, saida):
    forte, escura, dest, clara = p
    im = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    larg = 900; x0, x1 = (W - larg) / 2, (W + larg) / 2; meio = W / 2; y0, hc, hv = 14, 54, 150
    d.rounded_rectangle([x0, y0, x1, y0 + hc + hv], 26, fill=escura + (255,))
    d.rounded_rectangle([x0 + 8, y0 + hc, meio - 4, y0 + hc + hv - 8], 20, fill=(255, 255, 255, 255))
    d.rounded_rectangle([meio + 4, y0 + hc, x1 - 8, y0 + hc + hv - 8], 20, fill=forte + (255,))
    d.text((W / 2, y0 + hc / 2 + 1), "CONDIÇÕES ESPECIAIS", font=fonte(30, "bahnschrift.ttf"), fill=dest + (255,), anchor="mm")
    fr = fonte(28, "bahnschrift.ttf")
    for cx, rot, val, cr, cv in [((x0 + meio) / 2, "ENTRADA DE", entrada, escura + (255,), (20, 20, 20, 255)),
                                  ((meio + x1) / 2, "PARCELAS DE", parcela, (255, 255, 255, 255), (255, 255, 255, 255))]:
        d.text((cx, y0 + hc + 34), rot, font=fr, fill=cr, anchor="mm")
        t = f"R$ {BR(val)}" if isinstance(val, (int, float)) else str(val)
        fv = fonte(58)
        while fv.getlength(t) > (meio - x0) - 50: fv = fonte(fv.size - 3)
        d.text((cx, y0 + hc + 94), t, font=fv, fill=cv, anchor="mm")
    sombra(im, 130).save(saida)


def camada_cta(p, saida):
    forte, escura, dest, clara = p
    im = Image.new("RGBA", (W, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    l1, l2 = "Gostou? Chame no WhatsApp", "e faça sua simulação!"
    x0, x1, y0, y1 = 90, 990, 20, 180
    d.rounded_rectangle([x0, y0, x1, y1], 34, fill=forte + (248,))
    d.rounded_rectangle([x0, y0, x1, y1], 34, outline=(255, 255, 255, 255), width=5)
    d.text((W / 2, y0 + 52), l1, font=ajusta(l1, 50, 820), fill=(255, 255, 255, 255), anchor="mm")
    d.text((W / 2, y0 + 112), l2, font=ajusta(l2, 46, 820, "seguisb.ttf"), fill=clara + (255,), anchor="mm")
    sombra(im, 140, 12).save(saida)


TRANS = ["slideleft", "circleopen", "wipeup", "smoothleft", "fade", "slideright", "radial", "smoothup"]
XF = 0.4


def camada_capa(p, modelo, ano, saida):
    """Capa (primeiros segundos): selo grande no meio da janela, sobre a imagem desfocada."""
    forte, escura, dest, clara = p
    im = Image.new("RGBA", (WW, WH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([60, 230, WW - 60, 600], 44, fill=escura + (235,))
    d.rounded_rectangle([60, 230, WW - 60, 600], 44, outline=dest + (255,), width=8)
    d.text((WW / 2, 300), "OPORTUNIDADE", font=fonte(44, "bahnschrift.ttf"), fill=dest + (255,), anchor="mm")
    f = ajusta(modelo, 84, WW - 190, minimo=46)
    d.text((WW / 2, 410), modelo, font=f, fill=(255, 255, 255, 255), anchor="mm")
    f2 = ajusta(ano, 50, WW - 260, "seguisb.ttf")
    tw = f2.getlength(ano); x0 = (WW - tw - 70) / 2
    d.rounded_rectangle([x0, 482, x0 + tw + 70, 556], 37, fill=dest + (255,))
    d.text((WW / 2, 519), ano, font=f2, fill=escura + (255,), anchor="mm")
    sombra(im, 140, 14).save(saida)


def camada_ficha(p, itens, saida):
    """Ficha (últimos segundos): lista dos destaques do anúncio sobre a imagem desfocada."""
    forte, escura, dest, clara = p
    im = Image.new("RGBA", (WW, WH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    n = len(itens); alt = 120 + n * 78
    y0 = max(40, (WH - 230 - alt) // 2)
    d.rounded_rectangle([70, y0, WW - 70, y0 + alt], 40, fill=(255, 255, 255, 240))
    d.rounded_rectangle([70, y0, WW - 70, y0 + 86], 40, fill=forte + (255,))
    d.rectangle([70, y0 + 50, WW - 70, y0 + 86], fill=forte + (255,))
    d.text((WW / 2, y0 + 45), "FICHA DO VEÍCULO", font=fonte(44, "bahnschrift.ttf"), fill=(255, 255, 255, 255), anchor="mm")
    for k, t in enumerate(itens):
        y = y0 + 128 + k * 78
        d.ellipse([110, y - 24, 158, y + 24], fill=dest + (255,))
        d.text((134, y), "✔", font=fonte(28, "seguisym.ttf"), fill=escura + (255,), anchor="mm")
        d.text((180, y), t, font=ajusta(t, 40, WW - 290, "seguisb.ttf"), fill=escura + (255,), anchor="lm")
    sombra(im, 140, 14).save(saida)


def editar(c, saida, cam):
    yc = c.get("yc", 0.5)
    # capa e ficha: trechos desfocados e lentos no começo e no fim
    tr = [list(c["capa"]) + [0.5, 1.0, yc, 0.5, "blur"]] + [list(t) for t in c["trechos"]] + \
         [list(c["ficha"]) + [0.5, 1.0, yc, 0.5, "blur"]]
    n = len(tr)
    partes = ""; dur_t = []
    for i, tk in enumerate(tr):
        a, b = tk[0], tk[1]; v = tk[2] if len(tk) > 2 else 1.0  # v < 1 = câmera lenta
        z0 = tk[3] if len(tk) > 3 else 1.0; yk = tk[4] if len(tk) > 4 else yc; xk = tk[5] if len(tk) > 5 else 0.5
        blur = ",boxblur=18:2,eq=brightness=-0.08:saturation=1.2" if len(tk) > 6 and tk[6] == "blur" else ""
        dur = (b - a) / v; dur_t.append(dur)
        z = f"(1+0.08*t/{dur:.2f})" if i % 2 == 0 else f"(1.08-0.08*t/{dur:.2f})"
        sw = int(WW * 1.1 * z0) // 2 * 2; cw, ch = int(WW * 1.1) // 2 * 2, int(WH * 1.1) // 2 * 2
        partes += (f"[0:v]trim=start={a:.2f}:end={b:.2f},setpts=(PTS-STARTPTS)/{v},"
                   f"scale={sw}:-2,crop={cw}:{ch}:x='max(0\\,min(iw-{cw}\\,iw*{xk}-{cw}/2))':y='max(0\\,min(ih-{ch}\\,ih*{yk}-{ch}/2))',"
                   f"scale=w='trunc({WW}*1.0*{z}/2)*2+2':h=-2:eval=frame,crop={WW}:{WH}:x='(iw-{WW})/2':y='(ih-{WH})/2',"
                   f"eq=contrast=1.06:saturation=1.14:brightness=0.015{blur},setsar=1,fps=30,format=yuv420p[t{i}];")
    ant, acum = "t0", dur_t[0]
    for i in range(1, n):
        off = acum - XF
        partes += f"[{ant}][t{i}]xfade=transition={TRANS[(i - 1 + int(c['n'])) % len(TRANS)]}:duration={XF}:offset={off:.2f}[x{i}];"
        ant = f"x{i}"; acum = off + dur_t[i]
    d = acum
    # janela com cantos arredondados
    partes += f"[{ant}]format=rgba[jw];[2:v]format=gray,scale={WW}:{WH}[mk];[jw][mk]alphamerge[jan];"
    partes += f"[1:v][jan]overlay={WX}:{WY}:shortest=1[b0];"
    # chamada, modelo, destaques, cartão, cta, rodapé
    partes += f"[b0][3:v]overlay=x='-overlay_w*pow(max(0\\,1-t/0.5)\\,3)':y=0[b1];"
    partes += f"[b1][4:v]overlay=x='overlay_w*pow(max(0\\,1-(t-0.35)/0.55)\\,3)':y=196:enable='gte(t,0.35)'[b2];"
    ult = "b2"
    tcapa = dur_t[0] - XF / 2; tfim = d - dur_t[-1] + XF / 2
    # capa (selo no meio da janela) e ficha (lista no fim), entram com escala/deslize
    partes += (f"[{ult}][9:v]overlay=x={WX}:y='{WY}-60*pow(max(0\\,1-t/0.5)\\,3)':enable='lt(t,{tcapa:.2f})'[k1];"
               f"[k1][10:v]overlay=x='{WX}+{WW}*pow(max(0\\,1-(t-{tfim:.2f})/0.5)\\,3)':y={WY}:enable='gte(t,{tfim:.2f})'[k2];")
    ult = "k2"
    chips = cam["chips"]; nchip = len(chips)
    if nchip:
        janela = max(3.5, (tfim - tcapa) / nchip)
        for j, ch in enumerate(chips):
            t0 = tcapa + j * janela; t1 = min(tfim, t0 + janela)
            if t0 >= tfim - 1: break
            idx = 11 + j
            partes += (f"[{ult}][{idx}:v]overlay=x='(overlay_w)*pow(max(0\\,1-(t-{t0:.2f})/0.4)\\,3)':y={CHIP_Y}:"
                       f"enable='between(t,{t0:.2f},{t1:.2f})'[c{j}];")
            ult = f"c{j}"
    partes += f"[{ult}][5:v]overlay=x=0:y='{CARTAO_Y}+700*pow(max(0\\,1-(t-1.1)/0.55)\\,3)':enable='gte(t,1.1)'[b3];"
    tc = tfim + 0.4
    partes += f"[b3][6:v]overlay=x=0:y='{WY + WH - 215}+500*pow(max(0\\,1-(t-{tc:.2f})/0.5)\\,3)':enable='gte(t,{tc:.2f})'[b4];"
    partes += f"[b4][7:v]overlay=0:{RODAPE_Y}[v];"
    partes += f"[8:a]atrim=0:{d:.2f},asetpts=PTS-STARTPTS[a]"
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(c["fonte"])]
    for x in (cam["fundo"], cam["mascara"], cam["chamada"], cam["modelo"], cam["cartao"], cam["cta"], cam["rodape"]):
        cmd += ["-loop", "1", "-t", f"{d:.2f}", "-i", str(x)]
    cmd += ["-f", "lavfi", "-t", f"{d:.2f}", "-i", "anullsrc=r=48000:cl=stereo"]
    for x in (cam["capa"], cam["ficha"]):
        cmd += ["-loop", "1", "-t", f"{d:.2f}", "-i", str(x)]
    for x in chips:
        cmd += ["-loop", "1", "-t", f"{d:.2f}", "-i", str(x)]
    cmd += ["-filter_complex", partes, "-map", "[v]", "-map", "[a]", "-t", f"{d:.2f}",
            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", "30",
            "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", str(saida)]
    subprocess.run(cmd, check=True)
    return d


def main():
    filtro = set(a for a in sys.argv[1:] if not a.endswith('.json'))
    (T / "editados").mkdir(exist_ok=True); o = T / "_overlays"; o.mkdir(exist_ok=True)
    camada_mascara(o / "mascara.png")
    for c in VIDEOS:
        if filtro and c["n"] not in filtro:
            continue
        p = PALETAS[c["paleta"]]; n = c["n"]
        cam = {"fundo": o / f"{n}-fundo.png", "mascara": o / "mascara.png", "chamada": o / f"{n}-chamada.png",
               "modelo": o / f"{n}-modelo.png", "cartao": o / f"{n}-cartao.png", "cta": o / f"{n}-cta.png",
               "rodape": o / f"{n}-rodape.png", "chips": []}
        camada_fundo(p, c.get("padrao", "listras"), cam["fundo"]); camada_chamada(p, c["chamada"], cam["chamada"])
        camada_modelo(p, c["modelo"], c["linha2"], cam["modelo"]); camada_cartao(p, c["entrada"], c["parcela"], cam["cartao"])
        camada_cta(p, cam["cta"]); camada_rodape(p, cam["rodape"])
        cam["capa"] = o / f"{n}-capa.png"; camada_capa(p, c["modelo"], c["ano"], cam["capa"])
        cam["ficha"] = o / f"{n}-ficha.png"; camada_ficha(p, c["ficha_itens"], cam["ficha"])
        for j, ch in enumerate(c.get("destaques", [])):
            f = o / f"{n}-chip{j}.png"; camada_chip(p, ch, f); cam["chips"].append(f)
        saida = T / "editados" / f"{n}-{c['slug']}.mp4"
        d = editar(c, saida, cam)
        print(saida.name, f"{d:.1f}s", flush=True)


if __name__ == "__main__":
    main()
