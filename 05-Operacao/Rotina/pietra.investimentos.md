---
tipo: rotina
conta: "@pietra.investimentos"
atualizado: 2026-12-07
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
- **Ferramenta (só neste PC):** `10-Trabalho/2026-12-07-pietra-rotina-5/editar_rotina.py`. Copie a pasta para `10-Trabalho/AAAA-MM-DD-pietra-rotina/` e troque a lista `CASAS`. A conferência é o `conferir.py` da mesma pasta.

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
