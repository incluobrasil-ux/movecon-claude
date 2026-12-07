"""Tema visual da Raisa, @raisa_consorcio (pedido dela pelo CRM, 07/12/2026: "Cores: laranja, off-white e preto.
Fonte premium, elegante e moderna. Visual sofisticado, limpo e profissional").
Usa a ferramenta do cofre (editar_reel.py) e troca só o desenho dos textos, como o editar_reel_andre.py:
  - modelo em letra serifada (Instrument Serif), off-white, com filete laranja;
  - entrada: caixa off-white, texto preto (Montserrat); parcelas: caixa preta, borda e texto laranja;
  - @ em off-white pequeno, com ponto laranja;
  - rodapé: a chamada do lote (campo "cta", uma por vídeo) em serifa itálica off-white, com filete laranja.
Valores: vêm prontos no lote ("pilulas"). Uso: py -3 editar_reel_raisa.py lote.json --handle @raisa_consorcio"""
import importlib.util
from pathlib import Path

COFRE = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("editar_reel", COFRE / "07-Ferramentas/scripts/edicao/editar_reel.py")
er = importlib.util.module_from_spec(spec); spec.loader.exec_module(er)
Image, ImageDraw, ImageFilter, ImageFont = er.Image, er.ImageDraw, er.ImageFilter, er.ImageFont
W, H = er.W, er.H
LARANJA = (242, 110, 34, 255)
OFF = (246, 241, 232, 255)
PRETO = (14, 14, 14, 235)
SERIF = str(er.F / "InstrumentSerif-Regular.ttf")
SERIF_IT = str(er.F / "InstrumentSerif-Italic.ttf")
MONT = str(er.F / "Montserrat-VF.ttf")


def mont(tam, peso="Bold"):
    f = ImageFont.truetype(MONT, tam)
    try:
        f.set_variation_by_name(peso)
    except Exception:
        pass
    return f


def caixa(d, x, y, texto, f, fundo, cor, px=26, py=13, raio=6, borda=None):
    l, t, r, b = d.textbbox((0, 0), texto, font=f)
    w, h = r - l + 2 * px, b - t + 2 * py
    d.rounded_rectangle([x, y, x + w, y + h], raio, fill=fundo, outline=borda, width=3 if borda else 0)
    d.text((x + px - l, y + py - t), texto, font=f, fill=cor)
    return w, h


def com_sombra(im, alfa=110, raio=7):
    s = Image.new("RGBA", (W, H), (0, 0, 0, 0)); s.paste((0, 0, 0, alfa), mask=im.split()[3])
    return Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(raio)), im)


def overlay(modelo, valor, handle, parcela_vermelha, saida, pilulas=None):
    t1, t2 = pilulas
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0, y0 = 90, 330
    # modelo em serifa, com filete laranja acima
    d.rectangle([x0, y0, x0 + 70, y0 + 5], fill=LARANJA)
    fm = ImageFont.truetype(SERIF, 74)
    l, t, r, b = d.textbbox((0, 0), modelo, font=fm)
    while r - l > W - 2 * x0 and fm.size > 48:
        fm = ImageFont.truetype(SERIF, fm.size - 4); l, t, r, b = d.textbbox((0, 0), modelo, font=fm)
    d.text((x0 - l, y0 + 22 - t), modelo, font=fm, fill=OFF)
    y = y0 + 22 + (b - t) + 26
    fv = mont(44, "Bold")
    _, h1 = caixa(d, x0, y, t1, fv, OFF, (14, 14, 14, 255))
    y += h1 + 12
    _, h2 = caixa(d, x0, y, t2, fv, PRETO, LARANJA, borda=LARANJA)
    y += h2 + 22
    fh = mont(28, "SemiBold")
    d.ellipse([x0, y + 9, x0 + 12, y + 21], fill=LARANJA)
    l, t, _, _ = d.textbbox((0, 0), handle, font=fh)
    d.text((x0 + 22 - l, y - t + 2), handle, font=fh, fill=OFF)
    com_sombra(im).save(saida)
    return {"texto": [t1, t2]}


def cta(saida, linhas=None):
    linhas = linhas or ["Clique no link e fale comigo no WhatsApp"]
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(SERIF_IT, 76)
    y = 1580
    d.rectangle([(W - 90) // 2, y - 34, (W + 90) // 2, y - 29], fill=LARANJA)
    for linha in linhas:
        l, t, r, b = d.textbbox((0, 0), linha, font=f)
        d.text(((W - (r - l)) // 2 - l, y - t), linha, font=f, fill=OFF)
        y += 84
    com_sombra(im, 150, 8).save(saida)


er.overlay = overlay
er.cta = lambda saida, linhas=None: cta(saida, [x for x in linhas] if linhas else None)

if __name__ == "__main__":
    er.main()
