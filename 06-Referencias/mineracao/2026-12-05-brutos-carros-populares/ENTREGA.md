# Brutos de carros populares e SUVs compactos — 05/12/2026

**Pedido (Samuel, 05/12):** "eu quero uma mineração de carros para postar no insta comece". Sem @ nem faixa definidos, assumi: 10 vídeos brutos de carros populares e SUVs compactos ainda não minerados (Onix, HB20, Polo, Nivus, T-Cross, Tera, Tracker, Renegade, Saveiro, Strada), de R$ 45 mil a R$ 160 mil. Padrão do cofre: 9:16, carro inteiro, sem texto, sem pessoa, um por loja, placa e plaqueta tampadas. **Ainda sem edição** (entrada e parcela) porque falta saber o @.

## Como foi feito
- Biblioteca da Meta sem login (`brutos_meta.py`): 2 rodadas, 18 buscas, 1.075 vídeos, sem bloqueio.
- Peneira (`triagem_brutos.py`, R$ 45 mil a R$ 160 mil, nomes dos modelos): 61 passaram. Conferidos no olho em folhas de quadros (`folhas/`). Ficou 1 por loja.
- Cortes em `cortes.json` → `aprovados/` (720×1280, 30 q/s).
- Placas e plaquetas tampadas com `tampa_plaquetas.py` a partir do OCR (`tampar/achar_loja.py`). Em 05 e 08 a leitura automática falhou: as áreas foram marcadas à mão (`tampar/05-m.json`, `tampar/08-m1.json`, `tampar/08-m2.json`). Tudo conferido em folhas de 1 quadro por segundo (`qa/`).

## Resultado: 10 brutos tampados (aguardam OK)
Pasta `tampados/`. Folha de contato: `contato.jpg`. Planilha: `planilha.csv`.

| n | Carro | Valor (anúncio) | Duração |
|---|---|---|---|
| 01 | Hyundai HB20 1.0 Comfort 2025 | R$ 69.900 | 16 s |
| 02 | Jeep Renegade Longitude 1.8 2021 | R$ 75.900 | 21 s |
| 03 | VW Polo Highline 2023 | R$ 87.900 | 15 s |
| 04 | VW Saveiro Cross 1.6 CD 2023 | R$ 90.900 | 13 s |
| 05 | Fiat Strada Freedom CD 2023 | R$ 96.900 | 13,3 s |
| 06 | VW T-Cross Comfortline 1.0 TSI 2020 | R$ 99.800 | 16,5 s |
| 07 | Chevrolet Tracker Premier 1.2 Turbo 2022 | R$ 107.900 | 16,5 s |
| 08 | VW Nivus Highline 200 TSI 2024 | R$ 114.900 | 22,3 s |
| 09 | VW Tera High 170 TSI 2026 | R$ 132.900 | 9,8 s |
| 10 | Fiat Strada Freedom 2019 | R$ 69.900 | 19 s |

## Pontos para o aprovador olhar
- **01:** ficou o logo verde redondo da loja na plaqueta (sem texto). Uma mão aparece de leve por cerca de 1 s.
- **03:** a fonte é 576p, então a qualidade é menor.
- **04:** depois de 7 s é só interior.
- **09:** só 9,8 s.
- **10:** ficou o desenho laranja pequeno da plaqueta (sem texto) e o letreiro da loja aparece pequeno no fundo nos 3 primeiros segundos.
- **Duas Strada** (05 e 10).
- **Onix não rendeu**: todos os vídeos limpos tinham texto, preço ou legenda na tela.

## O que não deu / reservas
- **Recusados** (pessoa, texto na tela, letreiro grande, mãos ou faixas pretas): Nobre, 4F, autorace, Bona, VGC, Líder, Kar, F1, Automotivo, Century, Meta Veículos, WF, VoxCar, Paulinho Yule, Nova, Raiffcar, Isocar, Aggio, entre outros. O Renegade da DM CARS saiu porque a marca da loja aparece na parede e na plaqueta em quase todos os quadros (`_fora/`).
- **Reservas:** Nivus da Ideal (R$ 107.900, pessoa só de 0 a 6 s), Nivus da Autogrid/Mendonça (R$ 112.900, texto de 0 a 6 s), T-Cross 2026 da PB (R$ 149.900), Onix LTZ 2024 da MF Car (R$ 84.900, legendas pequenas) e Tracker da Dinho.

## Falta
- Definir o @ que vai postar e então editar com "Entrada de R$ X" e "Parcelas de R$ Y" (Simulador HP1, lance do bolso, igual à da Raisa).
- OK escrito do aprovador antes de ir ao ar. "Vídeo ilustrativo" vai só na legenda.
