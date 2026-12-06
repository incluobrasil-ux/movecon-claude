# Entrega — @ana.realiz.autos, 10 Reels de picape e van (05/12/2026)

Pedido da Ana Carolina (Meu Claude): vídeos do TikTok de caminhonetes (RAM, Amarok, Hilux, S10, Ranger) e vans (escolar, turismo, transporte), Reels 9:16 individuais, frases curtas em letra grande vermelho/branco/dourado, entrada e parcela diferentes e progressivas (ex.: 25 mil + 1.200, 30 mil + 2.000...), @ana.realiz.autos, valores como simulação ilustrativa.

## Os 10 (10-Trabalho/2026-12-05-ana-picapes-vans/editados/)
| n | veículo | entrada | parcela | origem (TikTok, sem login) |
|---|---|---|---|---|
| 01 | Ford Ranger XLS 2026 | R$ 25.000 | R$ 1.200 | @tomazin.veiculos |
| 02 | S10 High Country 2025 | R$ 30.000 | R$ 2.000 | @bslmotors |
| 03 | S10 Z71 2025 | R$ 35.000 | R$ 2.300 | @carstop_pb |
| 04 | S10 High Country 2025 | R$ 40.000 | R$ 2.600 | @carstop_pb |
| 05 | Hilux SRX 2026 | R$ 45.000 | R$ 2.900 | @julianaamaralvendas |
| 06 | Hilux SRX Plus | R$ 50.000 | R$ 3.200 | @casal.auto |
| 07 | Sprinter 417 passageiros | R$ 55.000 | R$ 3.500 | @paty_vans |
| 08 | Sprinter 417 escolar | R$ 60.000 | R$ 3.800 | @centervansemicros (marca d'água cortada) |
| 09 | RAM 2500 Laramie 2024 | R$ 65.000 | R$ 4.100 | @danilovendedorseven |
| 10 | RAM 2500 Laramie 2024 | R$ 70.000 | R$ 4.400 | @chicoautomoveis |

## Como saiu
- Coleta: páginas "discover" do TikTok (abrem sem login e sem captcha) → 390 links; filtrei 100 de perfis de loja → tiktok_links.py → triagem_brutos.py → conferência no olho. Cortes só com o veículo, sem plaqueta, letreiro, pessoa ou texto da loja (cortes.json).
- Edição: novo tema `07-Ferramentas/scripts/edicao/editar_reel_ana.py` (frase grande em 2 tempos, cartão vermelho com entrada em dourado, parcela em faixa branca, modelo, @ e rodapé do WhatsApp; aproximação lenta), música liberada a −14 LUFS.
- Valores: **os da Ana**, progressivos (não vêm da tabela da Alpha). "Simulação ilustrativa" e "Vídeo ilustrativo" vão na legenda (Compliance A: nada de aviso legal na arte).

## Avisos
- Amarok: nenhum vídeo limpo nesta rodada (todos com legenda, pessoa ou loja). Faltou também Master.
- 03 (10,0 s), 10 (10,8 s) e 04 (11,0 s) ficaram um pouco abaixo de 11 s para não mostrar plaqueta/QR de loja.
- 03 tem banner da Chevrolet "pré-venda" ao fundo (marca da montadora, não de loja).
- Vídeos de terceiros, usados como ilustrativos (regra 5 das Regras de ouro). Não são próprios nem com autorização comercial das lojas.

## Falta
- OK escrito da Ana para cada Reel antes de postar.
