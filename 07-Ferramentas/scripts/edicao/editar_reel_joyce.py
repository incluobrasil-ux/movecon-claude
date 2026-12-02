"""Tema visual da @joyceliraah_ (pedido do Samuel, 02/12/2026: "trabalhar a identidade visual dos videos com base no
perfil dela"). Usa a ferramenta do cofre (07-Ferramentas/scripts/edicao/editar_reel.py) e troca só o desenho dos textos:
  - perfil dela (visto em 02/12, só olhando): destaques pretos com ícone e aro dourados e letra serifada dourada;
    Reel de carro dela com caixas brancas e texto preto condensado em negrito;
  - entrada: caixa branca, texto preto condensado; parcelas: caixa preta com borda e texto dourados;
  - colchete dourado (no lugar do vermelho); modelo em caixa branca; @ em etiqueta preta com letra serifada dourada;
  - rodapé obrigatório "CLIQUE NO LINK / E FALE DIRETAMENTE NO WHATSAPP" branco com sombra e um filete dourado.
Estrutura, posições, valores (18% / 0,9%, calc_valores --reel) e checagens seguem o Padrão mínimo de edição.
Uso: py -3 editar_reel_joyce.py lote.json --handle @joyceliraah_"""
import importlib.util, sys
from pathlib import Path

COFRE = Path(__file__).resolve().parents[3]   # 07-Ferramentas/scripts/edicao -> raiz do cofre
spec = importlib.util.spec_from_file_location("editar_reel", COFRE / "07-Ferramentas/scripts/edicao/editar_reel.py")
er = importlib.util.module_from_spec(spec); spec.loader.exec_module(er)
Image, ImageDraw, ImageFilter, ImageFont = er.Image, er.ImageDraw, er.ImageFilter, er.ImageFont
W, H = er.W, er.H
OURO = (214, 178, 94, 255)        # dourado dos destaques dela
OURO_ESC = (150, 116, 44, 255)
PRETO = (12, 12, 12, 255)
BRANCO = (255, 255, 255, 255)
CONDENSADA = str(er.F / "BarlowCondensed-ExtraBold.ttf")
SERIFADA = r"C:\Windows\Fonts\georgiab.ttf"


def caixa(d, x, y, texto, f, fundo, cor, px=24, py=10, raio=6, borda=None):
    l, t, r, b = d.textbbox((0, 0), texto, font=f)
    w, h = r - l + 2 * px, b - t + 2 * py
    d.rounded_rectangle([x, y, x + w, y + h], raio, fill=fundo, outline=borda, width=4 if borda else 0)
    d.text((x + px - l, y + py - t), texto, font=f, fill=cor)
    return w, h


def overlay(modelo, valor, handle, parcela_vermelha, saida, pilulas=None):
    v = er.reel(valor)
    t1, t2 = pilulas if pilulas else (f"Entrada de {er.brl(v['entrada'])}", f"Parcelas de {er.brl(v['parcela'])}")
    v["texto"] = [t1, t2]
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fv = ImageFont.truetype(CONDENSADA, 72)
    x0, y0 = 112, 352
    w1, h1 = caixa(d, x0, y0, t1, fv, BRANCO, PRETO)
    y1 = y0 + h1 + 14
    w2, h2 = caixa(d, x0, y1, t2, fv, PRETO, OURO, borda=OURO)
    # colchete dourado
    xb, yt, yb = x0 - 34, y0 - 8, y1 + h2 + 8
    for ret in ([xb, yt, xb + 10, yb], [xb, yt, xb + 34, yt + 10], [xb, yb - 10, xb + 34, yb]):
        d.rectangle(ret, fill=OURO)
    # modelo (caixa branca, como no Reel dela) e @ (etiqueta preta, serifada dourada, como os destaques)
    fm, fh = ImageFont.truetype(CONDENSADA, 44), ImageFont.truetype(SERIFADA, 30)
    ym = yb + 22
    _, hm = caixa(d, x0, ym, modelo, fm, BRANCO, PRETO, px=16, py=7)
    caixa(d, x0, ym + hm + 10, handle, fh, (0, 0, 0, 225), OURO, px=16, py=8, raio=10)
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sombra.paste((0, 0, 0, 90), mask=im.split()[3])
    sombra = sombra.filter(ImageFilter.GaussianBlur(6))
    Image.alpha_composite(sombra, im).save(saida)
    return v


def cta(saida):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(CONDENSADA, 70)
    d.rounded_rectangle([W // 2 - 90, 1566, W // 2 + 90, 1572], 3, fill=OURO)   # filete dourado acima do rodapé
    for i, linha in enumerate(["CLIQUE NO LINK", "E FALE DIRETAMENTE NO WHATSAPP"]):
        l, t, r, b = d.textbbox((0, 0), linha, font=f)
        x, y = (W - (r - l)) // 2 - l, 1590 + i * 78 - t
        for dx, dy in ((3, 4), (2, 3)):
            d.text((x + dx, y + dy), linha, font=f, fill=(0, 0, 0, 170))
        d.text((x, y), linha, font=f, fill=BRANCO)
    im.save(saida)


er.overlay, er.cta = overlay, cta
if __name__ == "__main__":
    er.main()
