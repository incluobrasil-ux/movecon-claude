# Reels educativo "Financiamento x Consórcio" (Rayane, 08/12/2026)

Pedido (Rayane, CRM, 08/12): Reels educativo em vídeo, 9:16, inspirado na estrutura do Reels de referência (instagram.com/reel/DLIoiHxud_V), com identidade própria azul e branco, texto por etapas, sem números, taxas ou promessas.
- Referência (ref/ref.mp4, baixada sem login; só consulta): comparativo "à vista x consórcio" em duas colunas, texto digitado aos poucos, ícone de casa, CTA no fim. Não copiamos números, cores (vermelho), fonte manuscrita nem o fundo de papel.
- Vídeo: editado/reels-educativo-financiamento-x-consorcio.mp4, 46 s, 1080x1920, música própria (gerar_musica.py) a -14 LUFS. Gerado por reels_educativo.py (quadros em PIL + ffmpeg).
- Cenas: gancho (0-6 s), comparativo em 4 linhas (6-26,5 s), consórcio em 4 passos (26,5-38,5 s), salvar/enviar/seguir + @ (38,5-46 s).
- Sem nome de pessoa na tela (regra de Compliance: só o @). Legenda em legenda.md.
- Aprovação: falta o OK do Samuel.

## Versão narrada (09/12/2026)
Pedido (Rayane): "invés de ser uma música de fundo eu quero narrado esse vídeo. Uma voz feminina narrando todas essas etapas".
- editado/reels-educativo-financiamento-x-consorcio-narrado.mp4, 71,3 s, só voz (sem música), -14,6 LUFS.
- Voz: edge-tts pt-BR-ThalitaMultilingualNeural, +6% de velocidade (narracao.py; falas e tempos em voz/).
- reels_narrado.py: mesma arte, com cada etapa entrando no momento da fala (linha do tempo calculada de voz/tempos.json; conferido com silencedetect).
