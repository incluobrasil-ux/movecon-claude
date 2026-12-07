# 10 Reels de casa para a @rayane_costaconsorcio (07/12/2026)

**Pedido (Rayane, pelo CRM, 07/12 ~10h30):** analisar o vídeo de referência que foi melhor no perfil dela e fazer mais 10 no mesmo estilo, um vídeo por casa, com casas, imagens e valores diferentes, textos curtos, azul e branco discreto, sem nome, logo, marca ou informação de terceiros.

**O vídeo de referência não chegou ao PC:** o pedido veio sem anexo (`.crm-claude-contas/rayane/conector.log` não tem download, e não existe pasta `recebidos`). Os vídeos seguem o formato da **v3 de 06/12** (`../2026-12-05-rayane-tiktok-casas/editados-v3/`), o último que ela aprovou ("ficaram ótimos"). Se a referência for outro formato, é só reenviar.

## Formato (igual à v3)
- Casa em tela cheia, 5 ou 6 tomadas de 4,4 s com movimento lento, transição suave de 0,6 s. **Cada vídeo tem frase de abertura, música e transição próprias:** fade, smoothleft ou smoothup, uma por vídeo, e 4 trilhas que se revezam.
- Frase curta no topo (0,3 a 3,4 s). Selo azul-marinho translúcido com ENTRADA e PARCELAS num canto de baixo, **do primeiro quadro até o encerramento** (lado alternado).
- Encerramento nos últimos 4 s: "SUA CASA PRÓPRIA!", os valores, "Consulte as condições." e o ícone do Instagram com o @rayane_costaconsorcio.
- Música própria (`../2026-12-05-rayane-tiktok-casas/musicas/`), -14 LUFS. 1080x1920, 30 fps.

## Casas (todas do banco, nenhuma conta usou; conferido no `banco-brutos.csv` e na rotina da Pietra de hoje)
| nº | casa | origem | frase | entrada | parcelas |
|---|---|---|---|---|---|
| 01 | c00 térrea simples, quintal de terra | Meta 1667990224809999 | Saia do aluguel! | 18.000 | 890 |
| 02 | c06 garagem coberta, cozinha com armários | Meta 1414750037115869 | Olha essa casa! | 19.000 | 920 |
| 03 | c21 casa nova, Londrina (Colúmbia) | banco 25/11 `05-casa-londrina-pr-450mil` | Seu lar começa aqui! | 20.000 | 950 |
| 04 | c08 paredes cor areia, quintal com grama | Meta 1125506359830969 | Que tal morar assim? | 21.500 | 980 |
| 05 | c19 parede azul, bancada marmorizada | banco 25/11 `02-casa-londrina-pr-399mil` | Casa nova, vida nova! | 22.500 | 1.000 |
| 06 | c03 térrea com portão, porcelanato | Meta 2652037665245283 | Pronta pra chamar de sua? | 24.000 | 1.050 |
| 07 | c18 cozinha com LED, portão preto | banco 25/11 `01-casa-muriae-mg-350mil` | Do jeito que você sonhou! | 25.000 | 1.100 |
| 08 | c07 fachada moderna cinza | Meta 1054485180883402 | Sua casa nova te espera! | 26.500 | 1.150 |
| 09 | c05 casa branca, quintal gramado | Meta 1115262616789406 | Planeje sua casa própria! | 28.000 | 1.200 |
| 10 | c20 sobrado com deck | banco 25/11 `11-sobrado-zona-norte-londrina-pr-403mil` | Espaço para a família toda! | 30.000 | 1.300 |

As 6 da Meta são da busca de 03/12 feita para a Joyce (`../2026-12-03-imoveis-joyceliraah/candidatos/`), mas ficaram fora das 18 aprovadas dela e nunca foram editadas; a Pietra usou outras 5 dessa mesma pasta hoje.

Reservas já lidas: c04 (sobrados em condomínio), c09 (térrea cinza; tem pessoa no começo e logo no fim) e c17 (porcelanato marmorizado). Para trocar uma casa: `py -3 montar_selecao.py c20=c04` e depois `py -3 editar.py 10`.

## Conferência
- Texto de terceiros: OCR a 1 quadro/s (`mapa_texto.py` → `mapa-texto.json`) + `EVITA` em `montar_selecao.py` para o que o OCR não pega.
- No olho: quadros a cada 1,1 s dentro dos trechos (`folha_trechos.py` → `_tiras/conferir-*.jpg`). Saíram trechos com mão de quem filma (08: 17-20, 22-30, 34-37, 38-41, 46-50, 54-58 e 62-65 s; 04: 44-49 s), sobra de "Casa na Região Norte" (10: até 7,8 s) e bagunça embaixo da escada (10: 21-27 s). Descartadas na tira (texto ou logo o vídeo todo, alto padrão ou baixa resolução): c01, c02, c10, c11, c12, c13, c14, c15 e c16.
- Depois do 1º render, conferência densa a 3 quadros/s (`folha_densa.py` → `_tiras/densa-*.jpg`) e quadro cheio. Ela achou:
  - no **08**, uma placa "VENDE" com telefone na janela da fachada. Ela foi **desfocada** no trecho 2,0-5,0 s (`delogo`, caixa conferida a cada 0,2 s);
  - também no 08, mão de quem filma aos 5,1-6,2 s, 7,3 s, 13 s, 44 s e 60 s. O c07 ficou com 5 trechos escolhidos à mão (`MANUAL`), 18,2 s;
  - no **07**, um carro de rua entrando pelo portão aos 43 s (saiu);
  - no **06**, um clarão de luz aos 51 s (saiu);
  - no **10**, closes de vaso sanitário aos 52-56 s (saíram).
- Frases de 2 linhas equilibradas (sem palavra sozinha embaixo): vídeos 06 a 10 remontados.

## Valores
Os valores são da Rayane: a faixa que ela deu em 06/12 (entrada de R$ 18.000 a R$ 30.000, parcelas de R$ 890 a R$ 1.300), um par por vídeo, subindo com o tamanho da casa. **Estão fora da tabela da Alpha e aguardam o OK do Samuel** (a Rayane não está registrada como aprovadora).

Originais (não publicar): `originais/cNN-<id>-NAO-PUBLICAR.mp4`. Legendas: `legendas.md`.
