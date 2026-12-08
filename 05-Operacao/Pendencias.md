---
tipo: operacao
atualizado: 2026-11-26
---
# Pendências

O que depende de decisão de alguém. Quando resolver, mova a linha para [[Decisoes]] com as palavras exatas.

## Vídeo repetido entre contas (achado em 07/12/2026, rotina da @pietra.investimentos)
- [ ] O vídeo 02 do 3º lote da Pietra (`10-Trabalho/2026-12-07-pietra-rotina-3b/editados/02-casa-entrada-26300-parcela-2334.mp4`, anúncio 1148574117922840) usa a mesma casa que a @joyceliraah_ recebeu editada em 03/12 (`2026-12-03-imoveis-joyceliraah/editados/18-casa-cuiaba-mt-sem-valor.mp4`). O banco de brutos não ligava as duas. Samuel: decidir se ele pode ir ao ar na @pietra.investimentos ou se o Claude troca a casa.
- [ ] O banco de brutos (`banco_brutos.py`) não reconhece como usados os aprovados renomeados com a cidade (Joyce, 03/12) nem as cópias em `originais/` de outras contas. Ver a lição de 07/12 em [[Ja minerado]].

## URGENTE: valores errados no ar (achado em 19/11/2026, ao montar este cofre)
- [ ] Os vídeos de Hilux, SW4, Daily e Ducato da pasta "criativos" do PC dos bots são as versões **de antes** do seu ajuste de 14/11, 09h12 (Hilux 35 mil, SW4 40 mil, Daily 35 mil, Ducato 20 mil de entrada). O Reel da **SW4 postado hoje às 09h06 na @tanan_intermediacoes** tem o md5 `b7bf…`, que é da pasta `antes-entrada-0912`.
- [ ] As legendas do `fila.json` desses quatro mostram 62.400, 76.400, 44.600 e 54.400, e não os valores aprovados.
- Decidir: tirar ou corrigir o Reel da SW4 e trocar os arquivos e legendas dos quatro antes de postar.
- [x] Hashtags e "Vídeo ilustrativo": resolvido em 24/11 pelo [[Padrao minimo de edicao]] (5 hashtags e última linha "Parcelamento. Vídeo ilustrativo.").

## 7 Reels de casa da @ana.realiza para postar (aberta em 07/12/2026)
Pasta `10-Trabalho/2026-12-07-ana-10-casas/editados-v2/` (01, 02, 04, 05, 07, 08, 10), legendas em `legendas.md`. A Ana pediu "Postar".
- [ ] OK do Samuel nos valores (fora da tabela da Alpha; parcelas confirmadas pela Ana).
- [x] Postagem: a Ana posta pelo celular (07/12, noite: "Postar pelo celular").

## 15 Reels de casa da @ana.realiza (abertas em 04/12/2026)
Pasta `10-Trabalho/2026-12-04-imoveis-ana-maranata/` (LEIA-ME com a tabela).
- [ ] OK nos 15 editados, nos valores estimados e no triplo (regra da Rayane).
- [ ] Do 11 ao 15 (casas de corretor de R$ 350 a 695 mil), o triplo dá entrada de R$ 46 a 83 mil: manter ou tirar o triplo só desses?
- [ ] Praça da Ana, perfil do BitBrowser dela e quem aprova: nada disso está no cofre.

## Treinamento presencial do comercial (abertas em 20/11/2026)
Material em `08-Treinamento/`. Antes do dia:
- [ ] Mandar o padrão da parte inicial do perfil (pesquisas antigas) para trocar o bloco 2 de [[02-Parte 1 - Perfil nichado]].
- [ ] "Carro aberto" = carro em geral? (assumido assim nas fichas)
- [x] Retroescavadeira / máquina de obra: **entra** (Samuel, 27/11 ~18h40: "a alpha faz Máquina de obra (escavadeira, motoniveladora, esteira)").
- [ ] Testar os scripts de postagem num PC de vendedor antes do dia (ver "Técnicas").
- [ ] Nicho de cada vendedor e quem aprova as peças dele.
- [ ] **SDR depois do Grok:** quem responde o lead no CRM? O bot do Grok recebia pelo webhook e respondia pela API do CRM. No CRM em produção, o módulo `ai-agents` só faz triagem (AGT-01) e resumo diário (AGT-09), e a chave do "Meu Claude" é só de leitura. Falta ligar um SDR que leia as "Regras do meu SDR" de cada vendedor e responda pela API (e a chave da Anthropic no CRM).

## Perfil @samuelbritotanan, agro (aberta em 27/11/2026)
- [x] **Falha ao postar o educativo (27/11 21h40)** (resolvida: postado às 22h21 depois que a conta voltou): a conta voltou e o Samuel pediu "suba o educativo e o outro" (o educativo + o Reel 01, S550 2023). No "Compartilhar" do educativo, o Instagram mostrou "Não foi possível compartilhar seu post. Tente novamente." O post não saiu (perfil com 0 posts) e o vídeo passa na checagem (131 s, 720x1280, 40 MB). O Claude parou a conta e não clicou em "Tentar novamente". Corrigido no mesmo momento: o `postar/md5.txt` tinha `*` antes do nome e travaria a agenda de 28/11. Às ~21h50 o Samuel avisou que a conta bloqueou de novo: "vamos esperar". Tarefa de 28/11 **desativada**. Quando ele mandar retomar: ver a conta, conferir com `--check`, postar 1 só e só depois reagendar o resto.
- [x] **Verificação do Instagram** (resolvida pelo Samuel por volta das 21h30 de 27/11, "a conta voltou"): às 18h42 de 27/11 apareceu "Confirme que você é humano para usar seu perfil, samuelbritotanan" (BitBrowser perfil 2), no 9º story. O Claude parou, como manda a regra. O Samuel precisa fazer a verificação (app do celular ou janela do BitBrowser).
- [ ] (Educativo postado em 27/11 22h21; Reel 01 postado às 22h53, instagram.com/samuelbritotanan/reel/DgRHuaaCfXq/; agenda de 28/11 antecipada: começa às 01h35, um por hora, até ~13h35.) Depois da verificação: postar o educativo da fazenda (`postar/00-...`, o "um hoje" de 27/11) e conferir que a tarefa "MOVECON agro Reels 28-11" (05h50 de 28/11) tem o PC ligado e o BitBrowser da Incluo aberto. Às 20h35 de 27/11 a tela pedia o código de 6 dígitos por SMS.
- [ ] Ofertas do @samuelbritotanan: tirar da grade pelo app depois de cada post (regra de 27/11), deixando só o educativo na grade.
- [ ] Depois da verificação: postar os 2 stories que faltam (09 sorteio de 87 mil, 10 95 mil de crédito; `10-Trabalho/2026-11-27-agro-perfil-500k-1-5mi/perfil/stories/`) e montar os destaques "Meu time" (01) e "Clientes" (02 a 10). Em 27/11 já estavam no ar os stories 01 a 08.
- [ ] Link do WhatsApp na bio: só pelo app do celular.
- [ ] Nome do perfil: hoje "Samuel Consultor Financeiro". Sugestão para o perfil nichado ser achado na busca: "Samuel Tanan | Crédito Agro" (decisão do Samuel).

## Joyce Lira: @joyceliraconsultora (carro) e @joyceliraah_ (imóvel) (aberta em 02/12/2026)
- [x] **@ corrigido em 03/12:** o certo é @joyceliraconsultora, não @joyceliraah_. Os 25 Reels foram refeitos só com a troca do @ (ver [[Decisoes]], 03/12 13h25).
- [ ] **OK dos 25 Reels** de `10-Trabalho/2026-12-02-videos-joyceliraah/editados/` (md5 em `md5.txt`; folhas `folha-*.jpg`). Pontos para olhar, no `LEIA-ME.md`: pessoa ao fundo no 19 (0,3–1,5 s), retângulo claro na fusão do 20 (10,1–10,4 s), tampa meio transparente nas fusões do 18, placa escura no 22, Hilux 2012 desacelerada (24).
- [ ] **Postagem:** em qual perfil do BitBrowser fica a conta dela, quem aprova e o ritmo; legendas com a praça dela ("VCA" na bio) ainda não foram feitas.
- [ ] **Ferramenta `tampa_plaquetas.py`:** o Windows bloqueou às vezes o `numpy.random` (grão do preenchimento) e o `-shortest` corta o último quadro de alguns clipes; os ajudantes rodaram por invólucros em `tampados/_trabalho/`. Corrigir na ferramenta do cofre.
- [ ] **OK das 18 casas** de `10-Trabalho/2026-12-03-imoveis-joyceliraah/editados/` (@joyceliraah_, valores da tabela 4074). Confirmar: a tabela 4074 (hiper 1) para imóvel; o preço do 01 (o anúncio diz "de R$ 550.00 a R$ 595.000"; foi usado R$ 550.000); se os sobrados e as casas de 2 andares (11, 12, 13 e 16) entram, já que a Maranata só mostra térrea; o que fazer com as 3 sem preço (14, 17 e 18), que saíram sem valores.
- [ ] **Faltam 2 casas para 20:** usar 2 das reservas (R1 sobrado habitado em Lauro de Freitas/BA; R2 casa sem preço em Canela/RS; R3 começa no banheiro) ou minerar mais 2.

## Perfil @rayane_costaconsorcio (aberta em 03/12/2026)
- [ ] **OK dos 20 Reels de casa popular (pedido da Rayane, 05/12)** em `10-Trabalho/2026-12-05-rayane-tiktok-casas/editados/`: valores redondos da Rayane fora da tabela (R$ 18 a 30 mil de entrada, R$ 800 a 1.000 de parcela). Ver o `LEIA-ME.md`. Música entra pelo app.
- [ ] **OK dos 10 Reels de casa no formato v3 (Rayane, 07/12)** em `10-Trabalho/2026-12-07-rayane-10-casas/editados/` + `legendas.md`: 10 casas novas do banco (nenhuma conta usou), valores dela dentro da faixa de 06/12 (fora da tabela). O vídeo de referência que ela disse ter mandado não chegou: se for outro formato, refazer.
- [ ] **OK dos 11 carrosséis educativos (Rayane, 06/12)** em `10-Trabalho/2026-12-06-rayane-carrosseis/` (PNG por slide, PDF por carrossel e `legendas.md`). Sem valores em R$. Fotos de casas de terceiros, sem texto deles.
- [ ] **OK dos 6 Reels v3 (Rayane, 06/12 à noite)** em `10-Trabalho/2026-12-05-rayane-tiktok-casas/editados-v3/` + `legendas-v3.md`: mesmos vídeos e músicas da v2, com selo de valores do começo ao fim. Valores dela, fora da tabela: entrada de R$ 18.000 a R$ 30.000, parcelas de R$ 890 a R$ 1.300.
- [ ] **OK dos 10 roteiros e legendas (Rayane, 06/12)** em `10-Trabalho/2026-12-06-rayane-roteiros-tulio/Roteiros-Rayane-casas-populares.pdf`: valores da Rayane (entrada a partir de R$ 15.800, parcelas a partir de R$ 560), fora da tabela.
- [ ] **OK dos Reels v2 "menos texto, mais casa" (2º pedido da Rayane, 05/12)** em `10-Trabalho/2026-12-05-rayane-tiktok-casas/editados-v2/`: casa em tela cheia, só trechos sem texto deles, selo pequeno de valores, mesmos valores redondos da v1 (fora da tabela), com música. Ficaram 6 (01 a 06); a maioria dos vídeos tem legenda queimada, e 30, 160, x00 e y36 saíram na conferência no olho.
- [ ] **Links dos perfis de referência do TikTok** (@sayonnaraalcantara, @kailaneandradefa): sem login dá captcha. Se a Rayane mandar links de vídeos, dá para baixar com `tiktok_links.py`.
- [ ] **OK das 20 casas** de `10-Trabalho/2026-12-03-imoveis-rayane-maranata/editados/`: são os 20 vídeos mais vistos da Maranata, com o texto deles coberto e o nosso por cima (`editar_rayane.py`). Valor da casa estimado no olho, sempre por baixo (só a 08 tem preço real); conferir as estimativas em `valores-rayane.json` e o `LEIA-ME.md`. A busca de corretores (`...-joyceliraah-lote2/`) foi parada no meio, sem aprovadas.
- [x] **Pedido de usar os vídeos da própria Maranata (03/12, "pode pegar os videos de maranata mesmo mas algo que já não pegamos"): não feito.** Vai contra a Regra de ouro 5 ("nunca texto, marca, logo ou arte de terceiro") e a Parte B do [[Padrao minimo de edicao]] ("o que não usar: ... o vídeo deles"). Os vídeos deles têm título e valores gravados na imagem. Se o Samuel mudar a regra, registrar em [[Decisoes]]. **Resolvido em 03/12:** o Samuel mudou a regra 5 (ver [[Decisoes]]).
- [ ] **Quem é a Rayane:** praça, perfil do BitBrowser, quem aprova e o ritmo de postagem: sem dado no cofre.
- [ ] **Legenda e música:** legendas não feitas ("Vídeo ilustrativo" vai na legenda); os vídeos saem sem som, com a música em alta escolhida pelo app.

## Perfil @tananconsorcio (aberta em 27/11/2026)
- [ ] Link do WhatsApp na bio (https://wa.me/5577998392976): o Instagram só deixa pôr link pelo app do celular (conferido no computador e no modo celular do navegador em 27/11).
- [ ] Destaques fixados (Quem sou, Família, Contemplados): "Salvar story em Itens Arquivados" estava desligado e foi ligado em 27/11. Os 14 stories entram no arquivo quando expirarem (28/11, de 03h a 05h); depois disso dá para montar os destaques pelo computador. Para ter hoje: no app, abrir o story → Destacar.
- [ ] Reels de teste: trocar para perfil profissional (criador) e conferir se a opção aparece; até lá, Reel normal.
- [ ] 4 vídeos de prova social (depoimento, 18 dias, lance embutido, cota contemplada): story de vídeo só pelo app.
- [ ] Oferta de Black Friday (1ª parcela em 2027): confirmar com a Alpha por escrito antes de usar.
- [ ] **A conta caiu (28/11 11h22, aviso do Samuel: "o meu instagram caiu"):** ver no app o motivo e se dá para recorrer. Nada mais é postado nela; as 12 ofertas do "passo a passo" foram para a @samuelbritotanan. Se a conta voltar: tirar da grade as 21 ofertas postadas de 27/11 04h16 a 28/11 09h21 (links em `05-Operacao/registros/publicados-2026-11.md`); na grade ficam só os educativos.
- [ ] **A @samuelbritotanan também caiu (28/11, entre 11h45 e 12h35):** às 12h35 a agenda do agro e às 13h42 a postagem das ofertas acharam o perfil 2 do BitBrowser fora da conta, e o Instagram mostra "Profile não está disponível" para a @samuelbritotanan (print `10-Trabalho/2026-11-28-ofertas-perfil-2/ig-prints/02-2026-11-28T16-44-44-perfil-indisponivel.jpg`). As duas agendas pararam sozinhas e o Claude não entrou na conta. Ver no app o motivo e se dá para recorrer. Das 12 ofertas do "passo a passo", só a 01 saiu (11h44); as outras 11 e os Reels do agro que faltavam só voltam com novo pedido do Samuel. Antes de voltar a postar por script, decidir um ritmo mais lento: as duas contas caíram depois de horas seguidas com 1 post por hora, inclusive de madrugada.

## Perfil @samuel.planeja (aberta em 28/11/2026)
- [ ] **Reels de carro acima de R$ 400 mil (03/12/2026):** OK do Samuel na lista numerada (md5 em `10-Trabalho/2026-12-03-samuel-planeja-400k/editados/md5.txt`), na identidade nova e nas contas (`contas-hp1.csv`). Nada sobe antes do OK.
- [ ] **Ritmo da nova fila:** decidir quantos posts por dia. As duas contas que caíram em 28/11 vinham com 1 post por hora, inclusive de madrugada.
- [ ] **Lance e parcela (Alpha):** confirmar por escrito se o lance de 30% baixa a parcela (a conta usada, × 0,70) ou o prazo. Vem de 27/11 e continua aberto.
- [ ] **Mesma loja:** 5 dos 6 premium já tampados (Cayenne S, Cayenne Platinum, Cayenne Coupé, Defender 110 e Defender 90) foram filmados no mesmo showroom de cortina cinza; na fila eles vão intercalados com carros de outros lugares.
- [ ] **Link do WhatsApp na bio:** a bio diz "Me chama no WhatsApp 👇" mas não tem link, e as legendas dos carros dizem "Fala comigo no WhatsApp pelo link da bio". Só pelo app do celular.
- [ ] **Ofertas na grade:** tirar da grade pelo app depois de cada post (regra de 27/11); os educativos ficam na grade.
- [x] **(sem efeito desde 03/12: a conta agora só posta carro acima de R$ 400 mil e os posts antigos foram apagados)** **Educativos com o @ antigo na tela:** os 5 animados do @tananconsorcio ("@tananconsorcio" no vídeo e tela final "TANAN CONSÓRCIO") e o da fazenda ("@samuelbritotanan" e tela final "SAMUEL BRITO"). Não temos o projeto de origem dos 5 do @tananconsorcio (vieram prontos do Samuel). Samuel decide: mandar versões com @samuel.planeja, cobrir o @ e trocar a tela final, ou postar assim. Não trava mais os posts: desde 28/11 23h59 a fila segue sem educativo (pedidos do Samuel de 28/11 23h59 e 29/11 04h13).
- [x] **Faltam educativos para o par:** 12 carros + 14 máquinas = 26 vídeos, e há 7 educativos (1 pronto e 6 com o @ antigo). Resolvido em 29/11 04h13: "quero post a cada duas horas a partir de agorra sem educativos so post de carro" (Decisões 29/11 04h13).
- [x] **Máquinas do agro** (14 vídeos em `10-Trabalho/2026-11-27-agro-perfil-500k-1-5mi/postar/`): refeitas com @samuel.planeja em 28/11 (31 a 44 em `10-Trabalho/2026-11-28-conta-3-samuel-planeja/`). Entraram na fila em 29/11 04h26, no meio dos carros (Decisões 29/11 04h26).

## Música em alta pelo PC (aberta em 26/11/2026)
- [ ] Escolher o caminho da música em alta: **agendador** (Buffer ou Metricool, sem Meta Developers; testar 1 conta no plano grátis) ou **script** `ig_musica.py` (precisa de app no Meta Developers). Hoje a postagem é pelo BitBrowser, sem música.
- [ ] Contas como criador ou comercial; Páginas do Facebook ligadas; app e token (passo a passo em [[Musica em alta pela API]]).
- [ ] 1º teste sem publicar numa conta; depois decidir se posta só do PC do Samuel ou de cada vendedora.

## Decisão do Samuel (abertas em 19/11/2026)
- [ ] Liberar as levas 05, 06 e 07 do Marketplace (`_arquivo-grok/movecon/marketplace/rascunhos-2026-11-19/`).
- [ ] OK dos substitutos sem liberação: 016c, 009b e os das levas 05 a 07 (126b, 132b, 136b, 138b, 139b, 167b, 177b, 183b, 185b, 189b).
- [ ] 055 VW 5.140 com cesto aéreo (e qualquer caminhão com cesto aéreo): segurado.
- [ ] Vídeo do Classic: escolher v4 ou v4b (`_arquivo-grok/movecon/criativos/rascunhos/2026-11-18-classic-2016/`).
- [ ] Ano no anúncio: fabricação (como está hoje) ou modelo.
- [ ] @planejeseucredito e TikTok: voltam a postar?
- [ ] Tráfego pago: qual é a situação da campanha (último registro 26/10, conjunto Strada, R$ 40/dia)?
- [ ] Relatório diário de leads (Chefe de Gabinete) está pausado desde 24/10 e o cruzamento de leads por anúncio foi cancelado em 14/11. Volta? Com qual CRM (o atual ou o novo da equipe)?
- [ ] "Sem juros": a regra de 23/10 01h20 libera nas peças; a skill de locução antiga dizia "proibido em tudo". Este cofre segue a de 01h20. Confirmar.
- [ ] Volume do Marketplace: o estudo de 13/11 recomendava 1 anúncio novo por dia por conta; a ordem de 18/11 é 1 por hora por conta. Este cofre segue a ordem de 18/11 nas contas do Samuel e o degrau para vendedor novo. Confirmar para os vendedores.
- [ ] Aprovador de cada vendedor: o próprio vendedor ou o Samuel?
- [ ] **HP1 nos Reels x lance embutido (27/11):** o Samuel disse que o lance de 60% é 30% da própria carta + 30% do bolso. O `calc_valores.py --hp1` dos Reels usa embutido 0 (a carta cobre o bem inteiro e a pílula "Lance de R$ Y" = 30% da carta). Com 30% embutido, a carta precisa ser maior (os 70% que sobram têm que cobrir o bem) e o lance do bolso sobe. Ex.: bem de R$ 300 mil: hoje 2 cartas de R$ 153.014,06 e lance de R$ 91.808; com embutido, 3 cartas de R$ 147.549,27 e lance do bolso de R$ 132.794. Samuel decide se os Reels HP1 passam a usar `--lance 0.60 --embutido 0.30`.

## Valores fora de veículo (aberta em 24/11/2026)
- [ ] Imóvel e barco nos vídeos (trator e máquina resolvidos em 27/11: HP1, ver [[Decisoes]]): 18% / 0,9% como veículo, ou plano da tabela (crédito + entrada + parcela)? A ficha de imóvel diz só "média dos planos (22/10)". Até decidir, esses nichos não saem com valor. **03/12:** nas casas da Joyce, o Samuel escolheu "Plano da tabela da Alpha" (tabela 4074; ver [[Calculo de entrada e parcela]]). Barco segue em aberto.
- [ ] "Hiper 1 e 2" = tabelas MOVECON 1 e 2? (suposição de 22/10, nunca confirmada)

## Confirmar com a Alpha (bloqueiam respostas do atendimento)
- [ ] Lance livre de referência do plano de R$ 306 mil.
- [ ] Composição da 1ª parcela.
- [ ] Taxa de administração, fundo de reserva e seguro de cada plano.
- [ ] Índice e periodicidade de reajuste da carta.
- [ ] Lance parcelado: existe?
- [ ] Uso do crédito: seminovo, ano de fabricação, implemento, compra de particular.
- [ ] Regras de transferência e desistência.
- [ ] Assembleias: dia do mês e prazo para ofertar lance.

## Técnicas
- [ ] Confirmar o nome exato de cada perfil do BitBrowser (lista em [[Perfil-do-operador]]).
- [ ] Os scripts de postagem foram copiados para `07-Ferramentas/scripts/marketplace/` e `instagram/`, mas têm caminhos, portas e ids de aba fixos do PC dos bots (`C:\Users\Public\cdp-postador-1811\`). Antes de usar em outro PC, ajustar `ROOT`, `PRINTS` e a tabela `PROFILES`. O `finish.mjs` (usado na conta 4) não estava no cofre.
- [ ] `07-Ferramentas/scripts/checagem/checar-compliance.sh` é de outubro e ainda bloqueia frases que hoje são livres nas peças. Atualizar com as palavras de risco do Marketplace ([[Compliance]]).

## Pietra: parcela abaixo de R$ 1.000 com entrada de ~R$ 35 mil (08/12/2026)
- [ ] Pedido da Pietra (CRM, 08/12): "diminui os valores de parcela, continua com as entradas que estao otimas mas poe as parcelas nos valores abaixo de 1.000". Nenhuma tabela da Alpha dá essa combinação: na 4076, entrada de R$ 35.067 vem com parcela de R$ 3.113 (meia parcela R$ 1.556; depois do lance embutido R$ 2.179). Na menor carta de imóvel (4052, R$ 141.058,96), a 1ª parcela é R$ 14.273,62 e as demais R$ 1.219,18 (meia: R$ 609,59). **Samuel decide:** (a) manter os valores reais; (b) usar imóvel 4052 com meia parcela (entrada ~R$ 14 mil, parcela ~R$ 610), se a meia parcela vale para imóvel; (c) outra regra. Os 3 vídeos de `10-Trabalho/2026-12-08-pietra-rotina-3c` ficam como estão até a decisão.

## Barbara: publicar o carrossel "3 erros" no @barbarainvest.oficial (08/12/2026)
- [ ] Pedido da Barbara (CRM, 08/12): "Quero publicar esse post estático". O @barbarainvest.oficial não tem perfil no BitBrowser listado no [[Perfil-do-operador]] e falta o OK escrito do Samuel (aprovador). Orientada a postar pelo próprio celular depois do OK. Para o Claude postar: Samuel dar o OK e cadastrar a conta dela num perfil do BitBrowser. Arquivos: `10-Trabalho/2026-12-08-carrossel-barbara-erros-consorcio/estaticos/`.
