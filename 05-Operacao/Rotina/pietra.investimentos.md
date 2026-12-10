---
tipo: rotina
conta: "@pietra.investimentos"
atualizado: 2026-12-10
---
# Rotina da @pietra.investimentos

O Claude lê esta nota quando chega pelo CRM "Rotina @pietra.investimentos". O pedido do dia diz a quantidade e o que muda. O resto segue esta nota. Criada em 07/12/2026 a partir do último lote (v3 de 05/12) e do pedido da Pietra de 07/12 (ver [[Decisoes]]).

## A conta
- **Nicho:** casa nova, popular e média (térrea ou sobrado), no jeito da @representacaomaranata.
- **Praça na tela:** "Vitória da Conquista - BA" em todos (Samuel, 05/12).
- **Telefone na tela:** (77) 98125-5017 (Pietra, 07/12).
- **Postagem:** manual, pela Pietra. A música ela escolhe na hora, no app. O vídeo sai **sem som** (faixa de áudio muda).
- **Aprovação:** a Pietra não está no [[Perfil-do-operador]] como aprovadora. Vale o OK do Samuel, ou o registro em [[Decisoes]], antes de ir ao ar.

## Edição: o padrão do perfil
Igual à v3 de 05/12, mais o telefone e sem a quantidade de parcelas (07/12):
- Tour da casa, 20 a 45 s, 1080x1920. Uma tomada só ou até 3 com corte seco.
- **Sem** texto, logo, telefone, pessoa, reflexo de quem filma ou mão de terceiros em nenhum quadro.
- **Topo:** frase atrativa na cor do vídeo, em caixa branca, e faixa colorida "Vitória da Conquista - BA".
- **Meio-baixo:** "Entrada R$ X" e "Parcela R$ Y" em caixas brancas, com o valor na cor do vídeo. Logo abaixo, faixa colorida com o telefone e, embaixo dela, o @pietra.investimentos pequeno.
- Cada vídeo do lote tem uma cor (verde, azul, laranja, vermelho, roxo ou verde-água) e uma frase. Nenhuma se repete no lote. Frases: lista `FRASES` de `editar_v3.py`.
- **Edição mais trabalhada (Pietra, 08/12):** "comece a cortar os videos que pega de referencia.. edite, mexa, faça diferente do original [...] da um corte no meio, edita algo [...] todos os comandos". Daqui em diante, cada Reel junta **de 4 a 6 trechos curtos (3 a 6 s), em ordem diferente da do original** (ex.: abre num cômodo bonito e mostra a fachada no meio). Também usa zoom lento (de 100% para 108–112%), enquadramento diferente do original e um ajuste leve de cor. O tom e os valores seguem as regras acima. A conferência de mão, reflexo e texto vale para cada trecho. Isso é edição, não garantia de nada: o vídeo continua sendo de terceiros (ilustrativo, ver [[Compliance]]).
- **Modelo "cartão" (Pietra, 08/12, com print de um Reel de referência):** "acho mais bonito quando voce faz assim do que com essas bordas muito brancas, os proximos pode fazer mais ligado nesse! mas sempre com diversidade de cores". **Vale a partir do próximo lote e substitui as caixas brancas e os tons claros:**
  - frase em letra branca com contorno preto, sem caixa;
  - faixa da cidade na cor escura, com o alfinete;
  - cartão "CONDIÇÕES DE PAGAMENTO": faixa escura no alto, "ENTRADA DE" na metade branca e "PARCELAS DE" na metade colorida, com letra branca;
  - faixa do telefone na cor escura e o @ pequeno embaixo.
  Cada vídeo do lote usa uma cor diferente (verde, vinho, marinho, roxo, petróleo, terracota, rosa, grafite; `CORES_CARTAO`). Prévias e ferramenta em `10-Trabalho/2026-12-08-pietra-modelo-cartao/`.
  - **Cartão menor (Pietra, 09/12, para o próximo comando):** "quero que mostre mais detalhes da casa a condição acaba ficando muito grande quero que ela seja um destaque mas que não fique tão grande". No próximo lote:
    - o cartão "CONDIÇÕES DE PAGAMENTO" fica cerca de 30% menor (altura e letras), mais embaixo, perto do telefone, e continua em destaque, com cor e valor em negrito;
    - frase e faixa da cidade um pouco menores;
    - o centro da tela fica livre para a casa aparecer;
    - os trechos escolhidos mostram mais detalhes da casa (acabamento, cozinha, banheiro, área externa), não só paredes.
    Pietra respondeu: "não precisa por na tela os detalhes que tem da casa! apenas esses ajustes que você falou ja esta bom" (nada de lista de cômodos na tela). **Feito a partir do lote 3f de 09/12.** A ferramenta com o cartão menor é `10-Trabalho/2026-12-09-pietra-rotina-3f/editar_rotina.py`: use essa daqui em diante.
- **Ferramenta (só neste PC):** `10-Trabalho/2026-12-08-pietra-modelo-cartao/editar_rotina.py` (modelo cartão + edição nova; antes: `10-Trabalho/2026-12-08-pietra-rotina-3d/editar_rotina.py`) (edição nova; a antiga era `10-Trabalho/2026-12-07-pietra-rotina-5/editar_rotina.py`). Copie a pasta para `10-Trabalho/AAAA-MM-DD-pietra-rotina/` e troque a lista `CASAS`. A conferência é o `conferir.py` da mesma pasta.

## Valores: a escada da conta
Conta definida pelo Samuel em 05/12 ("é pra usar a base de valores de caminhão pra fzr esses"): Simulador do CRM, pesados, MOVECON 7 (tabela 4076), lance embutido de 30%, `contas_pesados.py`, sobre o **valor estimado da casa**, no olho e sempre por baixo. Na tela, "Entrada" é a 1ª parcela e "Parcela" é o valor da 2ª à 150ª. **A quantidade de parcelas não aparece**, nem na tela nem na legenda (Pietra, 07/12: "mantenha o designer assim mas RETIRE a quantidade de parcelas"). Ver [[Calculo de entrada e parcela]].

**Valores variados (Pietra, 07/12):** "siga esse mesmo ritmo de valores aí só mude mesmo os valores exatos". A tabela 4076 tem um degrau a cada ~R$ 11 mil de crédito. Estimativa redonda (130, 150, 170 mil...) cai sempre no mesmo degrau, e aí o número se repete entre vídeos. Por isso: **cada vídeo usa um degrau que ainda não saiu na conta.** Escolha a estimativa da casa dentro da faixa do degrau livre. Depois do lote, marque os degraus usados aqui.

| estimativa da casa | Entrada | Parcela | já saiu? |
|---|---|---|---|
| 120 a 122 mil | R$ 17.533 | R$ 1.556 | sim (07/12, 4º lote) |
| 123 a 130 mil | R$ 18.629 | R$ 1.654 | sim (05/12 e 07/12) |
| 131 a 137 mil | R$ 19.725 | R$ 1.751 | sim (07/12, 2º lote) |
| 138 a 145 mil | R$ 20.821 | R$ 1.848 | sim (05/12 e 07/12, 4º lote) |
| 146 a 153 mil | R$ 21.917 | R$ 1.945 | sim (05/12 e 07/12) |
| 154 a 160 mil | R$ 23.012 | R$ 2.043 | sim (07/12, 3º lote) |
| 161 a 168 mil | R$ 24.108 | R$ 2.140 | sim (07/12, 2º lote) |
| 169 a 175 mil | R$ 25.204 | R$ 2.237 | sim (05/12 e 07/12) |
| 176 a 183 mil | R$ 26.300 | R$ 2.334 | sim (07/12, 3º lote) |
| 184 a 191 mil | R$ 27.396 | R$ 2.432 | sim (07/12, 4º lote) |
| 192 a 198 mil | R$ 28.492 | R$ 2.529 | sim (07/12, 3º lote) |
| 199 a 206 mil | R$ 29.587 | R$ 2.626 | sim (05/12 e 07/12) |
| 207 a 214 mil | R$ 30.683 | R$ 2.724 | sim (07/12, 2º lote) |
| 215 a 221 mil | R$ 31.779 | R$ 2.821 | sim (05/12 e 07/12) |
| 222 a 229 mil | R$ 32.875 | R$ 2.918 | sim (07/12, 4º lote) |
| 230 a 237 mil | R$ 33.971 | R$ 3.015 | sim (07/12, 4º lote) |
| 238 a 244 mil | R$ 35.067 | R$ 3.113 | sim (08/12) |
| 245 a 252 mil | R$ 36.162 | R$ 3.210 | sim (08/12) |
| 253 a 260 mil | R$ 37.258 | R$ 3.307 | sim (08/12) |
| 261 a 267 mil | R$ 38.354 | R$ 3.404 | |
| 268 a 275 mil | R$ 39.450 | R$ 3.502 | |
| 276 a 283 mil | R$ 40.546 | R$ 3.599 | sim (05/12) |

Valores tirados de `cp.simular(valor, 80000, 0.3)` em 07/12 (1 carta, crédito de R$ 174.873 a R$ 404.394). R$ 350 mil deu R$ 50.408 / R$ 4.474 (já saiu, 05/12). "Já saiu" foi conferido em `valores-v3.json` (05/12) e nos `valores.json` das rotinas de 07/12. Num lote, um degrau diferente por vídeo, do mais barato ao mais caro, dando preferência aos que ainda não saíram. Quando todos tiverem saído, repita o que saiu há mais tempo.

## Parcela de no máximo R$ 1.400 (Pietra, 08/12/2026) — vale para os próximos lotes
Pietra (CRM, 08/12): "proximos videos: abaixar valores de parcelas deixar sempre no maximo ali 1.400 reais as parcelas estao ficando muito altas, ok?". Antes ela tinha pedido parcela abaixo de R$ 1.000 mantendo entradas de ~R$ 35 mil; isso nenhuma tabela dá (ver [[Pendencias]]).

Na tabela 4076 (pesados), a menor parcela é R$ 1.556. Com parcela até R$ 1.400, só as **tabelas de imóvel da Alpha** (180 meses, grupos S1005/S1007/A1008; o Samuel disse em 05/12 que todas as tabelas valem). Conta: **uma carta**, sem lance embutido, com crédito **igual ou maior que o valor estimado da casa** (casas de até ~R$ 186 mil). Entrada = 1ª parcela; Parcela = última coluna da tabela (as do meio diferem por centavos). Valores do `07-Ferramentas/tabelas/resumo-tabelas-alpha-2026-10-22.md`, arredondados ao real. Ficam de fora a MOVECON 1 e 2 (4074 e 4072: hiper, lance fixo).

**A confirmar com o Samuel:** trocar a base de pesados (4076, decisão dele em 05/12) por imóvel. Até ele responder, os lotes seguem esta tabela, porque é a única forma real de cumprir o teto da Pietra.

Cada vídeo usa uma linha que ainda não saiu; varie a tabela entre os vídeos do lote para as entradas não se repetirem.

| tabela | crédito da carta | Entrada | Parcela | já saiu? |
|---|---|---|---|---|
| 4068 (MOVECON 3) | R$ 141.058,96 | R$ 9.995 | R$ 1.053 | sim (09/12) |
| 4068 (MOVECON 3) | R$ 146.701,32 | R$ 10.395 | R$ 1.095 | sim (09/12) |
| 4068 (MOVECON 3) | R$ 152.343,68 | R$ 10.795 | R$ 1.137 | sim (10/12) |
| 4068 (MOVECON 3) | R$ 157.986,04 | R$ 11.194 | R$ 1.179 | sim (08/12) |
| 4068 (MOVECON 3) | R$ 163.628,39 | R$ 11.594 | R$ 1.221 | sim (09/12) |
| 4068 (MOVECON 3) | R$ 169.270,75 | R$ 11.994 | R$ 1.263 | sim (10/12) |
| 4068 (MOVECON 3) | R$ 174.913,11 | R$ 12.394 | R$ 1.306 | sim (08/12) |
| 4068 (MOVECON 3) | R$ 180.555,47 | R$ 12.794 | R$ 1.348 | |
| 4068 (MOVECON 3) | R$ 186.197,83 | R$ 13.193 | R$ 1.390 | |
| 4064 (MOVECON 4) | R$ 141.058,96 | R$ 10.677 | R$ 1.049 | sim (08/12) |
| 4064 (MOVECON 4) | R$ 152.343,68 | R$ 11.532 | R$ 1.133 | sim (09/12) |
| 4064 (MOVECON 4) | R$ 163.628,39 | R$ 12.386 | R$ 1.217 | sim (09/12) |
| 4064 (MOVECON 4) | R$ 174.913,11 | R$ 13.240 | R$ 1.301 | sim (08/12) |
| 4064 (MOVECON 4) | R$ 185.360,00 | R$ 14.031 | R$ 1.378 | sim (10/12) |
| 4060 (MOVECON 5) | R$ 146.701,32 | R$ 12.652 | R$ 1.082 | sim (10/12) |
| 4060 (MOVECON 5) | R$ 157.986,04 | R$ 13.625 | R$ 1.166 | sim (09/12) |
| 4060 (MOVECON 5) | R$ 169.270,75 | R$ 14.598 | R$ 1.249 | sim (08/12) |
| 4060 (MOVECON 5) | R$ 180.555,47 | R$ 15.571 | R$ 1.332 | sim (09/12) |
| 4060 (MOVECON 5) | R$ 186.197,83 | R$ 16.058 | R$ 1.374 | sim (08/12) |
| 4056 (MOVECON 6) | R$ 141.058,96 | R$ 12.889 | R$ 1.037 | sim (09/12) |
| 4056 (MOVECON 6) | R$ 152.343,68 | R$ 13.920 | R$ 1.120 | sim (10/12) |
| 4056 (MOVECON 6) | R$ 163.628,39 | R$ 14.951 | R$ 1.202 | sim (08/12) |
| 4056 (MOVECON 6) | R$ 174.913,11 | R$ 15.982 | R$ 1.285 | sim (09/12) |
| 4056 (MOVECON 6) | R$ 180.555,47 | R$ 16.497 | R$ 1.327 | sim (08/12) |
| 4056 (MOVECON 6) | R$ 185.360,00 | R$ 16.936 | R$ 1.362 | |
| 4052 (MOVECON 7) | R$ 141.058,96 | R$ 14.274 | R$ 1.219 | sim (09/12) |
| 4052 (MOVECON 7) | R$ 146.701,32 | R$ 14.845 | R$ 1.268 | sim (08/12) |
| 4052 (MOVECON 7) | R$ 152.343,68 | R$ 15.416 | R$ 1.317 | sim (09/12) |
| 4052 (MOVECON 7) | R$ 157.986,04 | R$ 15.986 | R$ 1.365 | |

## Legenda: padrão da conta
Modelo da própria Pietra (print mandado pelo CRM em 07/12, "use de exemplo os modelos anteriores"). Ele substitui o A5 nesta conta:
```
<emoji> <gancho de 1 linha sobre o que se vê na casa>

💰 Entrada de R$ X
📆 Parcelas de R$ Y

Funciona assim: pela carta de crédito, você dá a entrada e parcela o restante em valores que cabem no seu mês.

📍 Vitória da Conquista e região
📲 Quer saber como funciona? Me chama no WhatsApp pelo link da bio!

#casapropria #cartadecredito #financiamentoimobiliario #imoveis #vitoriadaconquista
Vídeo ilustrativo.
```
- Valores iguais aos da tela, sem centavos. A tela arredonda ao real, e escrever ",00" mudaria o número.
- No print vinha "Imagem ilustrativa."; em Reel use "Vídeo ilustrativo.".

## Passo a passo da rotina
1. `banco_brutos.py buscar --tema casa --livre --limpo 14` + `folha_capas.py` na lista. Escolha casas novas e simples no olho. **Confira também a pasta da v3** (`valores-v3.json`) e as rotinas anteriores: o banco não marcava as fontes da v3.
2. Confira se a casa não foi usada por outra conta: procure o número do anúncio e o nome do arquivo em todo `10-Trabalho/` e nos `aprovados.json` (o banco não pega aprovados renomeados nem cópias em `originais/`).
3. Para cada casa: OCR a cada 1 s (`peneira.py`) e tiras de quadros a cada 1,5 s (`tiras.py`) procurando pessoa, reflexo em vidro e espelho, e mão. A triagem antiga do banco só olha texto.
3. Valores pela escada, em degraus que ainda não saíram; frase e cor sem repetir no lote nem no lote anterior; render; `conferir.py`; folha; md5.
4. Entregue pelo chat: os originais e os editados, cada um com `[[anexo: ...]]`, mais as legendas no texto.
5. Registre em [[Ja minerado]], `selecao.json` na pasta do dia e `banco_brutos.py atualizar`.

## Dois tipos de pedido: casa e carro (Pietra, 09/12/2026)
Pietra: "A partir de agora iremos separar assim 'quero x quantidade de videos de casa' e 'x quantidade de vídeos de carro'".
- **"vídeos de casa"**: siga tudo o que está acima (modelo cartão menor, tabelas de imóvel, parcela de até R$ 1.400, @pietra.investimentos).
- **"vídeos de carro"**: são anúncios de picape ou carro para a **Haíra Veículos**. O modelo é o lote `10-Trabalho/2026-12-09-haira-veiculos/`, com a ferramenta `editar_haira.py` e o `lote.json`.
  - **Visual (até 10/12, lotes 01-17):** uma paleta por vídeo (rosa, azul, roxo, verde, lilás, laranja, goiaba, vermelho, verde-água...), sem repetir no lote. A chamada e o modelo entram em movimento, o cartão "CONDIÇÕES ESPECIAIS" sobe e há transições entre as cenas.
  - **Modelo simples (Pietra, 10/12, vale daqui em diante):** "nesse print tem um modelo no qual estou percebendo que tem viralizado mais, no designer mais simples, tambem podemos variar em colocar os valores na parte inferior em alguns e alterar as cores, mas manter algo mais limpo no designer". O print era um Reel da @raisa_consorcio (Civic Touring 2019). Ficou assim:
    - duas caixas brancas, "Entrada de R$ X" e "Parcelas de R$ Y", em letra preta grossa, com um colchete fino na cor do vídeo;
    - etiqueta preta com o carro (ex.: "Honda Civic Touring 2019") e etiqueta preta com @haira.veiculos;
    - chamada branca grossa "FALE DIRETO NO WHATSAPP" e "(77) 98125-5017";
    - em uns vídeos o bloco fica no alto (como no print), em outros embaixo; a cor do colchete muda a cada vídeo, e o valor pode vir na cor (estilos claro, cor e escuro);
    - sem cartão, faixa, chamada colorida nem animação; trechos com fundido curto.
    - Ferramenta: `10-Trabalho/2026-12-10-haira-simples/editar_simples.py lote.json`.
  - **Carros que ela quer ver (10/12):** Civic, Nivus, Range Rover, BYD, Fiat Toro, SW4 e Corolla (além das picapes).
  - **Rodapé fixo em todos os vídeos:** "Instagram: @haira.veiculos" e "WhatsApp: (77) 98125-5017". Ela escreveu "(77) 998125-5017"; o certo é com um 9 só ("vc fez o correto!").
  - **Valores:** "tem que seguir a mesma tabela que segue o perfil de raisa_consorcio". É a tabela Alpha 4659 (HP1). Entrada = 1ª parcela + lance da carta; parcela = cheia × (1 − lance). Use `2026-12-07-raisa-premium/contas_lance.py <lance> <preço>`, sobre o preço do anúncio real, e veja [[Reels premium Raisa]].
  - **Dados do carro:** ano, versão e motor só do anúncio de origem. Se faltar, deixe "a preencher".
  - **Sem placa, pessoa, mão ou logo/plaqueta de loja.**
  - **Duração (09/12, a partir do 2º lote):** "vídeos um pouco mais longos, cerca de 25,30,40 segundos". O 1º lote tinha de 7 a 12 s. Use fontes longas (30 s ou mais de carro limpo) ou junte 2 vídeos do mesmo carro.
  - **Entrega:** editados e originais em `[[anexo:]]`, mais a **legenda completa de cada vídeo** no chat ("Quero também que você me encaminha a legenda de cada um deles!").
  - **Legenda de carro (Pietra, 09/12):** "não gostei das legendas! irei te encaminhar um exemplo para seguir nos proximos [...] voce pode aprimorar e deixar melhor e mais atrativo". O modelo dela:
    ```
    Toyota Hilux SRX Plus 2024 | 2.8 Turbodiesel 4x4 Automática 🛻

    Entrada de R$ 70.239 + parcelas de R$ 3.757.

    Funciona assim: pela carta de crédito, você dá a entrada e parcela o restante em valores que cabem no seu mês.

    📍 Vitória da Conquista e região
    📲 Quer saber como funciona? Me chama no WhatsApp pelo link da bio!

    #seucarro #cartadecredito #carroproprio #veiculos #vitoriadaconquista
    Vídeo ilustrativo.
    ```
    Siga essa ordem. Pode melhorar assim:
    - abra com uma frase de gancho;
    - inclua 2 ou 3 destaques do carro, só os que estão no anúncio de origem;
    - nada de aviso jurídico longo, nada de "sem juros" e nada de promessa de contemplação;
    - as hashtags são as dela, mais 1 ou 2 do modelo;
    - termine com "Vídeo ilustrativo.".

## Lotes
| data | pasta | quantos | obs |
|---|---|---|---|
| 04/12 | `10-Trabalho/2026-12-04-imoveis-pietra-maranata/editados` | 15 | 1º estilo (tabela 4074 em triplo) |
| 05/12 | `.../editados-v2` e `.../editados-v3` | 15 | v2 com valores redondos; v3 com a escada dos caminhões (padrão atual) |
| 07/12 | `10-Trabalho/2026-12-07-pietra-rotina-5/editados` | 5 | v3 + telefone; 1ª rotina (ainda com "149x"; dali em diante, sem a quantidade) |
| 07/12 | `10-Trabalho/2026-12-07-pietra-rotina-3/editados` | 3 | sem a quantidade de parcelas; 1º lote com degraus novos (19.725, 24.108, 30.683). Pietra: "exatamente da maneira que eu gostaria": é o modelo a seguir |
| 07/12 | `10-Trabalho/2026-12-07-pietra-rotina-3b/editados` | 3 | mesmo modelo ("mais 3 videos. nessa mesma pegada ai"); degraus 23.012, 26.300, 28.492. **Atenção:** o 02 (1148574117922840) é a mesma casa que a @joyceliraah_ recebeu em 03/12 (ver [[Pendencias]]) |
| 07/12 | `10-Trabalho/2026-12-07-pietra-rotina-5b/editados` | 5 | mesmo modelo ("faz mais 5"); degraus 17.533, 20.821, 27.396, 32.875, 33.971. Na faixa de 120 a 237 mil, todos os degraus já saíram: o próximo lote repete os mais antigos (05/12) ou sobe para 35.067 em diante |
| 08/12 | `10-Trabalho/2026-12-08-pietra-rotina-3c/editados` | 3 | **cores em tons** (Pietra: "varie mais as cores [...] poe lilas, por exemplo, um rosa bebe"): tom claro no fundo da frase, da cidade e do telefone e tom forte da mesma cor nas letras e valores; lilás, rosa bebê, azul bebê. Degraus 35.067, 36.162, 37.258. Fontes de uma busca nova na Meta (08/12). Próximos lotes: variar os tons (ex.: verde-menta, pêssego, amarelo-claro, coral, lavanda), sem repetir o mesmo tom no lote |
| 08/12 | `10-Trabalho/2026-12-08-pietra-rotina-4/editados` | 4 | 1º lote com **parcela até R$ 1.400** (tabelas de imóvel): 14.598/1.249, 11.194/1.179, 16.497/1.327, 13.240/1.301. Tons verde-menta, pêssego, lavanda, coral |
| 08/12 | `10-Trabalho/2026-12-08-pietra-rotina-3d/editados` | 3 | 1º lote com a **edição nova** (5 trechos curtos em ordem trocada, zoom, enquadramento deslocado, cor). 12.394/1.306, 16.058/1.374, 14.845/1.268. Tons amarelo-manteiga, turquesa-claro, rosa-chá |
| 08/12 | `10-Trabalho/2026-12-08-pietra-rotina-2e/editados` | 2 | 1º lote no modelo cartão (roxo, petróleo) com a edição em trechos; 4064 10.677/1.049 e 4056 14.951/1.202 |
| 09/12 | `10-Trabalho/2026-12-09-pietra-rotina-5c/editados` | 5 | modelo cartão (verde, vinho, marinho, terracota, rosa) com a edição em trechos; 9.995/1.053, 12.386/1.217, 13.625/1.166, 15.416/1.317, 15.982/1.285 |
| 09/12 | `10-Trabalho/2026-12-09-pietra-rotina-3e/editados` | 3 | modelo cartão (roxo, petróleo, grafite); 12.889/1.037, 11.594/1.221, 15.571/1.332 |
| 09/12 | `10-Trabalho/2026-12-09-pietra-rotina-3f/editados` | 3 | 1º lote com o cartão menor (verde, vinho, marinho); 10.395/1.095, 11.532/1.133, 14.274/1.219 |
| 10/12 | `10-Trabalho/2026-12-10-pietra-rotina-5d/editados` | 5 | cartão menor (roxo, petróleo, terracota, rosa, grafite), 20 a 22 s; 12.652/1.082, 10.795/1.137, 13.920/1.120, 11.994/1.263, 14.031/1.378. Busca nova na Meta (casa nova com suíte, térrea decorada, residencial novo). Linhas livres que sobram: 4068 de 180.555,47 e 186.197,83; 4056 de 185.360,00; 4052 de 157.986,04. Depois delas, repetir as que saíram há mais tempo (08/12) |
