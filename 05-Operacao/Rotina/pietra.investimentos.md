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

| valor estimado | Entrada | Parcela |
|---|---|---|
| R$ 130 mil | R$ 18.629 | R$ 1.654 |
| R$ 140 mil | R$ 20.821 | R$ 1.848 |
| R$ 150 mil | R$ 21.917 | R$ 1.945 |
| R$ 170 mil | R$ 25.204 | R$ 2.237 |
| R$ 190 mil | R$ 27.396 | R$ 2.432 |
| R$ 200 mil | R$ 29.587 | R$ 2.626 |
| R$ 220 mil | R$ 31.779 | R$ 2.821 |
| R$ 230 mil | R$ 33.971 | R$ 3.015 |
| R$ 280 mil | R$ 40.546 | R$ 3.599 |
| R$ 350 mil | R$ 50.408 | R$ 4.474 |

Valores tirados de `cp.simular(valor, 80000, 0.3)` em 07/12. Num lote, use um degrau diferente por vídeo, do mais barato ao mais caro.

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
2. Para cada casa: OCR a cada 1 s (`peneira.py`) e tiras de quadros a cada 1,5 s (`tiras.py`) procurando pessoa, reflexo em vidro e espelho, e mão. A triagem antiga do banco só olha texto.
3. Valores pela escada; frase e cor sem repetir; render; `conferir.py`; folha; md5.
4. Entregue pelo chat: os originais e os editados, cada um com `[[anexo: ...]]`, mais as legendas no texto.
5. Registre em [[Ja minerado]], `selecao.json` na pasta do dia e `banco_brutos.py atualizar`.

## Lotes
| data | pasta | quantos | obs |
|---|---|---|---|
| 04/12 | `10-Trabalho/2026-12-04-imoveis-pietra-maranata/editados` | 15 | 1º estilo (tabela 4074 em triplo) |
| 05/12 | `.../editados-v2` e `.../editados-v3` | 15 | v2 com valores redondos; v3 com a escada dos caminhões (padrão atual) |
| 07/12 | `10-Trabalho/2026-12-07-pietra-rotina-5/editados` | 5 | v3 + telefone; 1ª rotina (ainda com "149x"; dali em diante, sem a quantidade) |
