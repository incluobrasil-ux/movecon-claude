# Reels de Tiggo 8 para a @raisa_consorcio — 05/12/2026

**Pedido (Raisa, 05/12, pelo celular):** "crie reels no modelo dos que estão no meu Instagram raisa_consorcio porém com veículo diferente, pode ser um Tiggo 8". Segui o modelo da leva de 04/12 (`10-Trabalho/2026-12-04-brutos-carros-raisa`): só "Entrada de R$ X" e "Parcelas de R$ Y", modelo, @raisa_consorcio e o rodapé padrão. Valores pela conta do lance do bolso do Simulador (Decisões, 04/12 ~17h; `contas_bolso.py`): HP1, tabela 4659, entrada = 1ª parcela + 30% da carta, parcelas = parcela cheia da 9ª à 80ª × 0,70.

## Como foi feito
- Biblioteca da Meta sem login (`brutos_meta.py`): 10 buscas de Tiggo 8, 236 vídeos, sem bloqueio.
- Peneira (`triagem_brutos.py`, R$ 60 mil a 400 mil, "tiggo 8"): 17 passaram, de 9 lojas. Conferidos no olho em `folhas/`. Ficou 1 por loja.
- Cortes em `cortes.json` → `aprovados/`. Plaquetas e adesivos de loja tampados com `tampa_plaquetas.py`, marcados à mão (`tampar/*-m.json`, `02-a/02-b.json`) e conferidos em quadros com grade (`tampar/*-fim.jpg`).
- Edição: `editar_reel.py --handle @raisa_consorcio`. Saem em 1080×1920.

## Resultado: 5 editados (aguardam OK)
Pasta `editados/`. Folha: `editados/contato.jpg`. Legendas: `legendas.md`. Planilha: `planilha.csv`.

| n | Carro | Valor (anúncio) | Entrada | Parcelas |
|---|---|---|---|---|
| 01 | Tiggo 8 1.6 TGDI 2022 (Via Motors) | R$ 122.900 | R$ 42.485,50 | R$ 1.400,14 |
| 02 | Tiggo 8 TXS 2022 (Destak) | R$ 123.900 | R$ 42.485,50 | R$ 1.400,14 |
| 03 | Tiggo 8 TXS 1.6 TGDI 2022 (Auto Up) | R$ 128.900 | R$ 44.332,68 | R$ 1.461,01 |
| 04 | Tiggo 8 1.6 Turbo 2022 (Davanti) | R$ 132.900 | R$ 46.179,89 | R$ 1.521,90 |
| 05 | Tiggo 8 Pro Híbrido 2027 (Chico) | R$ 235.000 | R$ 81.276,62 | R$ 2.678,55 |

## Pontos para olhar
- **Entrada acima da faixa de 20 a 30 mil** pedida em 04/12: Tiggo 8 custa mais de R$ 120 mil, então a entrada fica em R$ 42 a 46 mil (e R$ 81 mil no Pro Híbrido, com parcela acima de R$ 2 mil).
- **01 e 02** têm a mesma entrada e parcela (os dois caem na mesma carta de R$ 125.690,12).
- **04** tem só 9,8 s (o resto do vídeo tinha selo da loja ou letreiro ao fundo). Só a lateral e a frente; o carro inteiro aparece pouco.
- **05:** o anúncio diz "Ano: 2027" e 2.900 km; usei como está.
- **01:** o vídeo original tinha faixas pretas; foi recortado. Começa pela frente e vai para a lateral e o interior.
- **02:** adesivo da loja no para-brisa tampado na frente; ao longe (fim do vídeo) pode sobrar um resto minúsculo.
- Música: faixas do Pixabay já usadas antes (`_arquivo-grok/.../musica/2026-10-22/bmw`).

## Recusados / reservas
- Neto Car (Tiggo 8 Pro 2026, R$ 179.900): apresentadora no vídeo todo. Emporium (Pro PHEV 2025): legenda na tela o tempo todo.
- Reservas: a 2ª Davanti e a 2ª Destak (mesmos carros), 7 vídeos repetidos da Chico.

## Falta
- OK escrito do aprovador antes de ir ao ar. "Vídeo ilustrativo" vai só na legenda.
