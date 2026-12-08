# Caminhões @barbarainvest.oficial, v2, 08/12/2026
Pedido (Barbara, CRM, 08/12): "quero que mude essa questão de 149X só quero o valor da parcela mesmo e a partir disso crie mais 3 vídeos nesse segmentos mas quero mais referências do tik tok porque quero que mostre mais o caminhão dentro do caminhão ! e já faça a legenda parte com as #"

## Refeitos (01 a 03, os 3 que ela mandou)
Mesmo vídeo e música; 2ª pílula "Parcela de R$ Y" no lugar de "149x de R$ Y". Lote: `lote-refeitos.json`.

## Novos (04 a 06), TikTok sem login (tiktok.com/discover), com tomada da cabine por dentro
| # | Caminhão | Valor do bem | Na tela | Fonte | Trechos |
|---|---|---|---|---|---|
| 04 | Volvo FH 460 Globetrotter 2019/2020 | R$ 390.000 (anúncio) | Entrada R$ 56.983 + Parcela R$ 5.058 (MOVECON 7, 2 cartas) | tiktok.com/@pse7e_caminhoes/video/7693570327590341894 | 10,3-12,6 + 0,3-3 + 15-18,5 + 19-23,2 s; plaquinha PSE7E tampada |
| 05 | Volvo FH 460 Globetrotter 6x2 2021 | R$ 579.900 (anúncio) | Entrada R$ 76.242 + Parcela R$ 7.440 (MOVECON 6, 2 cartas) | tiktok.com/@lelocaminhoes/video/7614109314432748808 | 55-56,8 + 49-51 + 34,5-36,5 + 37-40 + 42-45 s; faixa de baixo borrada (texto e telefone da loja) |
| 06 | Volvo FH 460 2014 | R$ 284.570 (estimado: média FIPE dez/2026 Globetrotter 6x2 e 6x4 2014; post sem preço) | Entrada R$ 41.642 + Parcela R$ 3.696 (MOVECON 7, 1 carta) | tiktok.com/@rodochape/video/7716180051456265479 | 1,5-4 + 94-96,5 + 110-113 + 122-124,5 + 135-138 s; logo da loja borrado |
Contas: `10-Trabalho/2026-12-04-caminhoes-barbarainvest/contas_pesados.py`. Cortes: `cortar.py`. Lote: `lote-novos.json`.
Busca: 20 termos no /discover (274 + 3 links); 26 baixados (`tiktok-1.json`, `tiktok-2.json`); folha `folha-1-1.jpg`.
Reprovados: quase todos com vendedor falando, legenda queimada ou preço de concorrente na tela o vídeo todo.

Legendas com hashtags: `LEGENDAS.md`. Falta: OK escrito do aprovador antes de postar.

## Versão de 19 s (08/12, pedido da Barbara: "queria com 19 segundos os vídeos")
Os 6 em `editados-19s/` (19 s; o 04 tem 18,9 s), mesmos valores, música e legendas. Cortes em `cortar19.py`, lote `lote-19s.json` (`max_s: 19`).
Entraram mais tomadas da cabine por dentro: 01 (+banco, volante, painel e rádio, rodas), 02 (até 19 s do original: painel e leito), 03 (+volante e painel), 04 (+traseira, sem o letreiro PSE7E do fundo), 05 (+lateral e mais interna), 06 (+lateral, painel e porta; trecho do tapete com logo da loja tirado).
A pasta `editados/` (12 a 13,5 s) fica como estava.
