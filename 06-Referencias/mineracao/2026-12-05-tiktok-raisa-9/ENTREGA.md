# Entrega — @raisa_consorcio, 9 Reels de carro (05/12/2026)

Pedido da Raisa: mais 9 Reels no modelo da 1ª opção do Tiggo. Entrada de 30 a 80 mil e parcela de 1 a 3 mil, sem repetir valor nem carro. Referências do TikTok, sem placa, logo de loja ou pessoas. Carros mais novos, lugares abertos e bem iluminados. Legenda com hashtags e vídeo sem música.

## Os 9 (valor do carro → lance do bolso, tabela 4659)
| n | carro | valor do carro (fonte) | entrada | parcelas | origem do vídeo |
|---|---|---|---|---|---|
| 01 | Jeep Compass Longitude 2022 | 110.648 (FIPE dez/2026, legenda sem preço) | 38.791,12 | 1.278,40 | TikTok @struturaveiculos |
| 02 | BYD Dolphin Mini GS 2027 | 119.800 (legenda) | 40.638,31 | 1.339,28 | TikTok @tomazin.veiculos |
| 03 | Mercedes-Benz C200 híbrida 2019 | 136.900 (anúncio) | 48.027,09 | 1.582,77 | Biblioteca da Meta, ShoppingCar |
| 04 | Toyota Corolla XEi 2.0 2024 | 148.800 (legenda) | 51.721,48 | 1.704,53 | TikTok @tomazin.veiculos |
| 05 | RAM Rampage Rebel 2024 | 173.900 (anúncio) | 59.110,25 | 1.948,03 | Biblioteca da Meta, LT Motors Prime |
| 06 | VW Jetta GLI 2024 | 190.992 (FIPE dez/2026, legenda sem preço) | 66.499,05 | 2.191,53 | TikTok @topmotorbr |
| 07 | VW Tiguan Allspace R-Line 2024 | 199.900 (legenda) | 70.193,44 | 2.313,29 | TikTok @chicoautomoveis |
| 08 | BMW 320i M Sport 2022 | 211.073 (FIPE dez/2026, legenda sem preço) | 73.887,82 | 2.435,03 | TikTok @struturaveiculos |
| 09 | Ford Bronco Sport Badlands 2025 | 219.900 (legenda) | 77.582,23 | 2.556,79 | TikTok @chicoautomoveis |

## O que foi feito
- 43 vídeos do TikTok (sem login, tiktok_links.py) e 283 anúncios da Biblioteca da Meta. Triagem e conferência no olho, folha a folha.
- Cortes só com o carro. Plaquinha e logo de loja cobertos com tampa_plaquetas.py nos vídeos 03, 05 (plaquinha e logo da parede), 07 e 09. Bronco: legenda da loja tirada com recorte (zoom de 25%).
- Edição: editar_reel.py com `"musica": "app"` (faixa muda) e @raisa_consorcio. Arquivos em `editados/`, folha `editados/contato.jpg`.
- Legendas: `legendas.md`, com 5 hashtags cada e "Vídeo ilustrativo". As hashtags são relevantes e populares do nicho. Não há dado medido de "em alta" para dezembro.

## Avisos
- 03 e 05 vieram da Biblioteca da Meta: o TikTok não tinha Mercedes nem Rampage limpa na faixa de valor.
- 01, 06 e 08: a legenda do vídeo não tinha preço. O valor é da FIPE de dez/2026.
- Porsche: todos os vídeos achados custam R$ 325 mil ou mais. A entrada passaria de 80 mil, por isso ficou de fora. Commander e Audi também ficaram de fora: o único vídeo limpo de Commander tinha texto na tela, e o Audi A3 (203.900) daria a mesma entrada da Tiguan.
- Vídeos ficaram em ambiente fechado quando não havia outro: Compass, BYD, Mercedes, Corolla, Rampage, Jetta e BMW são de showroom. Tiguan e Bronco são ao ar livre.
- 01 (9,8 s), 05 (9,8 s) e 09 (10,4 s) ficaram mais curtos para não mostrar placa, logo ou pessoa.
- Regra: a coleta do TikTok e a da Meta rodaram ao mesmo tempo, contra "uma coleta por vez". Não houve bloqueio.

## Falta
- OK escrito da Raisa para cada Reel antes de postar.
