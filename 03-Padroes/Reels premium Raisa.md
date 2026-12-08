---
tipo: padrao
conta: "@raisa_consorcio"
atualizado: 2026-12-08
---
# Reels premium da Raisa (@raisa_consorcio)

**Gatilho:** quando a Raisa mandar **"volte a trabalhar"** (pela aba Meu Claude do CRM), comece um **lote novo de 10 Reels neste padrão**, sem pedir confirmação. Ela pediu isso em 07/12/2026: "Ao receber o comando 'volte a trabalhar' Quero que você inicie mais vídeos nesse padrão". Modelo aprovado ("Perfeito!"): `10-Trabalho/2026-12-07-raisa-premium/` (cópia em `06-Referencias/mineracao/2026-12-07-raisa-premium/`).

## Regras do lote (pedido dela de 07/12)
- **Chamada do rodapé: sempre "Chama no link da bio!!!"** em todos os vídeos (Raisa, 08/12/2026: "mude a chamada no final do vídeo para: “Chama no link da bio!!!” Em todos os próximos vídeos ( lembre disso )"). Substitui a regra antiga de variar a chamada. No lote: `"cta": ["Chama no link da bio!!!"]`.
- 10 vídeos, cada um com **carro e valores diferentes**. **Nunca repetir carro** já usado em lote dela: confira todas as linhas com `@raisa_consorcio` em [[Ja minerado]]. Também não repita entrada nem parcela de lotes anteriores (ver os `lote.json` de `10-Trabalho/*raisa*`).
- Marcas variadas e premium: BMW, Audi, Range Rover, Volvo, Jaecoo, BYD, Volkswagen, Mercedes, Porsche e outras. Porsche e Range Rover Sport não cabem nas faixas de valor; Mercedes só com vídeo limpo.
- **Entrada de R$ 40 a 90 mil e parcela de R$ 3 a 5 mil** (Raisa, 07/12/2026, depois do lote 3; antes era 40-60 mil e 2-4 mil). Tabela Alpha 4659 (HP1), lance de cerca de 10% a 25% da carta, o que leva a carros de ~R$ 210 mil a ~R$ 328 mil (2 cartas): entrada = 1ª parcela + lance; parcela = cheia × (1 − lance). Conta: `py -3 10-Trabalho/2026-12-07-raisa-premium/contas_lance.py <lance> <preço> ...` (rode na pasta dela, junto com `contas_bolso.py`). Preço de referência vem de anúncio real (nunca inventar).
- **Vídeo: 15 a 20 s** (Raisa, 07/12: "vídeos de 15 á 20 segundos mostrando mais o carro"), mostrando o carro inteiro e mais ângulos, exterior e parte de baixo do carro, closes de detalhe, sem música (`"musica": "app"`), boa qualidade.
- **Sem placa, sem pessoa, sem logo, fachada, plaqueta ou adesivo de loja** (Raisa, 07/12: "é muito importante que não apareça logo de concessionária, placas, muito cuidado com isso! Lembre disso nos próximos comandos"). Conferir quadro a quadro (folha a cada 0,5 s) antes de entregar (tampar com `tampa_plaquetas.py` ou cortar o trecho). A marca do próprio carro pode aparecer.
- Referência de estilo: TikTok @garagem75_br e @bamaqseminovos (sem login dão captcha).

## Visual
`py -3 07-Ferramentas/scripts/edicao/editar_reel_raisa.py lote.json --handle @raisa_consorcio` — nome do carro em serifa off-white com filete laranja, entrada em caixa off-white, parcelas em caixa preta com borda laranja, chamada em itálico no rodapé (campo `cta`, hoje fixa: "Chama no link da bio!!!").

## Entrega por vídeo
Modelo, ideia de cenas, entrada e parcelas, legenda pronta (com "Vídeo ilustrativo.", valores de simulação sujeitos a análise, contemplação por sorteio ou lance sem data garantida, taxa de administração) e hashtags. Gerar `ENTREGA.md` e `planilha.csv` (ver `entrega.py` do lote de 07/12). No chat: 10 editados + 10 originais em `[[anexo: ...]]`.

## Fluxo rápido
1. Banco primeiro: `banco_brutos.py buscar <modelo> --livre`; depois Meta (`brutos_meta.py`) e TikTok (`tiktok_discover.py`).
2. Cortar (`cortar.py`), tampar, conferir com `grade.py`, editar, conferir a folha de quadros.
3. Registrar em [[Ja minerado]], `banco_brutos.py atualizar`, commit e push.
