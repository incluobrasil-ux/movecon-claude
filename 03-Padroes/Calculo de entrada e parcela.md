---
tipo: padrao
atualizado: 2026-12-05
---
# Cálculo de entrada e parcela

**Nunca calcule de cabeça.** Use a calculadora:
```
py -3 07-Ferramentas/scripts/calc_valores.py <valor do bem>          (Marketplace)
py -3 07-Ferramentas/scripts/calc_valores.py <valor do bem> --reel   (vídeos)
```
Grave o resultado no `calculo.md` da pasta do bem.

## Marketplace (regra em vigor desde 12–13/11/2026)
1. **Valor do bem** = preço do anúncio real de onde vieram as fotos (link na `fonte.txt`). Nunca inventar nem arredondar.
2. **Entrada** = 20% do valor, arredondada para cima, sem centavos. Ex.: R$ 66.900 → ENTRADA DE R$ 13.380.
3. **Parcela** = coluna "9ª a 150ª" da tabela **4076** (MOVECON 7 Pesados, 150 meses, grupo U2011), na **menor linha cujo crédito seja pelo menos o dobro do valor do bem**. Se nenhuma linha chega ao dobro, usa a última (linha 26, R$ 3.890,84).
4. **Campo de preço do classificado = a entrada.**
5. No texto: "Entrada de R$ X" e "Parcelas de R$ Y", **sem o número de parcelas** e sem somar lance.

Conferência (valores reais das levas de 19/11):
| Bem | Valor | Entrada | Parcela | Linha |
|---|---|---|---|---|
| Cronos 2023 | R$ 66.900 | R$ 13.380 | R$ 1.459,06 | 1 |
| Tracker 2022 | R$ 92.900 | R$ 18.580 | R$ 1.653,61 | 3 |
| Hilux 2020 | R$ 168.000 | R$ 33.600 | R$ 3.015,40 | 17 |
| FH 460 2012 | R$ 285.000 | R$ 57.000 | R$ 3.890,84 | 26 (teto) |

Todo bem até cerca de R$ 81.971 cai na linha 1 (R$ 1.459,06).

Origem: "MOVECON 7 com carta = 2x o valor do bem" (12/11, 22h41); entrada de 20% (13/11, 11h43). Tabela em `07-Ferramentas/tabelas/tabela4076.json`; transcrição de todas as tabelas da Alpha em `07-Ferramentas/tabelas/resumo-tabelas-alpha-2026-10-22.md`. As tabelas valem independente do "válida até" impresso (24/10). **Todas as tabelas valem**, inclusive 4051, 4052, 4168 e 4169 (Samuel, 05/12/2026; caiu a regra de 22/10 que as tirava).

## Tabelas do Simulador do CRM (05/12/2026)
PDFs originais: `Documents\MOVECON-backup-2026-11-19\movecon\tabelas\2026-10-22\Tabelas de vendas\` (01. Imóveis, 02. Pesados, 03. Automóveis). Valores em `apps/web/src/features/simulacao/tabelas.ts`, gerado por `07-Ferramentas/scripts/gerar_tabelas.py`.

| Tipo | Hiper 1 | M2 | M3 | M4 | M5 | M6 | M7 | Prazo | Cartas |
|---|---|---|---|---|---|---|---|---|---|
| Automóvel (0030/0031 = 30%, A0032/U2010 = 50%) | 4659 | 4554 | 4543 | 4541 | 4539 | 4509 | 4508 | 80 meses | R$ 43.718,30 a R$ 163.943,64 |
| Pesados (S2003 = 30%, U2011 = 50%) | 4504 | 4420 | 4414 | 4169 | 4167 | 4078 | 4076 | 150 meses | R$ 163.943,64 a R$ 437.183,03 |
| Imóvel (S1007 = 30%, A1008/S1005 = 50%) | 4074 | 4072 | 4068 | 4064 | 4060 | 4056 | 4052 | 180 meses | R$ 141.058,96 a R$ 789.930,18 (a 4072 só vai até R$ 276.475,56) |

Fora do Simulador (outra família de grupos, sem grupo de 50%): imóvel 1004 (4073, 4071, 4067, 4063, 4059, 4055, 4051) e pesados S2002 (4423, 4417, 4214, 4168, 4079, 4077, 4075). Todas estão transcritas no resumo.

## Vídeos e Reels (regra em vigor desde 14/11/2026, 08h40)
- **Bruto sem preço no anúncio (25/11/2026):** identifique o modelo, estime o ano pelo vídeo e use a **média de mercado (FIPE)** desse modelo e ano. Não precisa ser o preço exato. Marque "valor médio estimado" na planilha.
- **Entrada ≈ 18% do valor do bem. Parcela ≈ 0,9% do valor do bem.** Sem tabela e sem número de meses.
- Exceções aprovadas uma a uma ficam em [[Decisoes]] (ex.: 14/11 09h13: Hilux 35 mil, SW4 40 mil, Ducato 20 mil, Daily 35 mil de entrada).
- Regras antigas substituídas: "1ª + 50% lance" (12/11), "20% do bem" (13/11 06h51), "parcela 30% abaixo da tabela" (13/11 15h01).

## Teste HP1 no perfil do Samuel (27/11/2026)
- Tabela **4659** (MOVECON 1, hiper 1, 80 meses), em `07-Ferramentas/tabelas/tabela4659.json`.
- `py -3 07-Ferramentas/scripts/calc_valores.py <valor do bem> --hp1` → pílulas "1ª parcela de R$ X" e "Lance de R$ Y".
- A maior carta é R$ 163.943,64: junta o menor número de cartas iguais que cobre o bem, na menor linha que fecha a conta.
- Grupos **0030 e 0031** (lance de 30%). 1ª parcela = cartas x "Pcls 1 a 1". **Lance do bolso = 30% da carta somada** (correção do Samuel, 27/11/2026).
- Na tela, arredondado ao real; o valor exato fica na planilha.
- Exemplo: bem de R$ 300 mil = 2 cartas de R$ 153.014,06 (R$ 306.028,12); 1ª parcela de R$ 11.635; lance de R$ 91.808.

### Demais parcelas depois do lance (modelo "passo a passo", 27/11/2026)
- 1ª parcela e lance: os mesmos do `--hp1` (tabela 4659, lance do bolso de 30% da carta somada).
- **Demais parcelas depois do lance = (7 × parcela da 2ª à 8ª + 72 × parcela da 9ª à 80ª − lance) ÷ 79**, com as cartas somadas. Mantém os 80 meses e baixa o valor das parcelas.
- Ex.: bem de R$ 249.990 = 2 cartas de R$ 125.690,12; 1ª parcela de R$ 9.557; lance de R$ 75.414; demais de R$ 4.000 sem lance e de **R$ 3.046 depois do lance**.
- **A confirmar com a Alpha:** se o lance abate o valor das parcelas (esta conta) ou o prazo.

### Máquinas (27/11/2026)
Trator, colheitadeira, pulverizador, plantadeira e máquina de obra nos Reels: **HP1**, com `--hp1` (decisão do Samuel, 27/11 ~19h30). Perfil agro @samuelbritotanan: legenda com "Atendimento em todo o Brasil" e #agro.

## @samuel.planeja: carros acima de R$ 400 mil (03/12/2026, ver [[Decisoes]])
- Pedido do Samuel: "vamos só postar carro acima de 400.000 com a tabela perfeita hp1 e valor de lance pra contemplar".
- **Corrigido pelo Samuel em 03/12/2026, à noite** (print do Simulador do CRM, Hiper 1: "esse é o valor correto"). É a conta do Simulador com **lance embutido de 30%** (`escolherCartas` com embutido 0,3):
  1. tabela **4659** (Hiper 1, grupos 0030 e 0031, 80 meses);
  2. cartas: o menor número de cartas iguais em que **cartas × crédito × 0,70** cobre o carro (a maior carta é R$ 163.943,64), na menor linha que fecha;
  3. **1ª parcela** = cartas × "Pcls 1 a 1" (sempre cheia);
  4. **lance** = 30% do crédito somado, **da própria carta** (não do bolso). Sobram 70% para o carro;
  5. **parcela cheia** = cartas × "9ª a 80ª"; **meia parcela** = metade disso (botão Meia parcela do Simulador);
  6. **depois do lance** = parcela (cheia ou meia) × 0,70.
- **Prazo na tela e na legenda** (Samuel, 03/12/2026, "cheia em 40 e meia em 80 essa é a lógica", confirmado depois do aviso de que a tabela é de 80 meses): parcela cheia "40 meses", meia parcela "80 meses".
- No cartão: valor do carro ("valor médio do carro (FIPE)" quando o anúncio não tem preço), 1ª parcela, lance (30% da carta), cheia · 40 meses, meia · 80 meses, depois do lance cheia e meia.
- Exemplo: Cayenne S de R$ 820 mil = 8 cartas de R$ 147.549,27 (R$ 1.180.394,16; sobram R$ 826.275,91); 1ª R$ 44.876,00; lance R$ 354.118,25; cheia R$ 18.784,56; meia R$ 9.392,28; depois do lance R$ 13.149,19 / R$ 6.574,60.
- A versão de antes (lance do bolso, cartas cobrindo o carro inteiro) ficou superada.
- Conta: `py -3 10-Trabalho/2026-12-03-samuel-planeja-400k/contas_hp1.py <valor>`; tabela de conferência em `contas-hp1.csv` da mesma pasta.

## Carros do @andrehenriqueconsultoria (04/12/2026, ver [[Decisoes]])
- Valores do PDF do Samuel ("tabela_veiculos.pdf") **corrigidos pela tabela 4167** (MOVECON 5 Pesados S2003/U2011, 150 meses): **"Entrada de R$ X"** = 1ª parcela; **"Parcelas de R$ Y"** = 2ª à 11ª.
- Número do PDF que não existe na 4167: vale a linha mais próxima. O Dolphin Mini ficou na linha 1 (a entrada do PDF era da tabela 4539).
- Valores por vídeo: `10-Trabalho/2026-12-04-brutos-andrehenrique/valores-4167.json`. Substitui, para este perfil, a conta do Hiper 1 com embutido de 30%.

## Caminhões da @barbarainvest.oficial (04/12/2026, ver [[Decisoes]])
- Conta do **Simulador do CRM, pesados** (família S2003/U2011), com **lance embutido de 30%** e dinheiro do cliente de R$ 80 mil: a maior MOVECON cuja 1ª parcela cabe em R$ 80 mil (na prática, MOVECON 7 = tabela 4076 até cerca de R$ 550 mil).
- Na tela: **"Entrada de R$ X"** (= 1ª parcela) e **"149x de R$ Y"** (2ª à 150ª). Esta é a exceção ao "sem número de meses" dos Reels, pedida pela vendedora (público de caminhoneiro autônomo quer saber quantas parcelas são).
- Caminhão sem preço no anúncio: média FIPE do modelo e ano, como nos outros Reels.
- Conta: `py -3 10-Trabalho/2026-12-04-caminhoes-barbarainvest/contas_pesados.py <valor>` (lê as tabelas do CRM, `apps/web/src/features/simulacao/tabelas.ts`).

## Imóvel nos Reels (03/12/2026, perfil de imóvel da Joyce, ver [[Decisoes]])
- O Samuel escolheu "Plano da tabela da Alpha" para as casas. Tabela usada: **4074** (MOVECON 1 = hiper 1 de imóvel, grupos S1005/S1007/A1008, 180 meses), a de entrada mais baixa. **A escolha da 4074 é do Claude: confirmar.**
- Linha: a menor carta que cobre o valor do anúncio. Acima de R$ 789.930,18 (a maior carta), junta N cartas iguais, como no HP1.
- **"Entrada de R$ X" = N × 1ª parcela; "Parcelas de R$ Y" = metade de N × parcela da 2ª à 19ª** ("poe todas parcelas pela metade", 03/12). Arredondado ao real. Até quando vale a redução: a confirmar.
- Anúncio sem preço: a casa sai sem valores (não há FIPE de imóvel).
- **Casas da @rayane_costaconsorcio (03/12/2026, vídeos da Maranata, ver [[Decisoes]]):** valor da casa estimado no olho, sempre por baixo (ordem do Samuel); **triplo de tudo** ("poe o tiplio de todos valores entrada parcela e crerdito"): crédito = 3 cartas iguais; Entrada = 3 × a 1ª parcela; Parcela = 3 × a metade da 2ª à 19ª.
- Conta: `10-Trabalho/2026-12-03-imoveis-joyceliraah/editar_casas_joyce.py`.

## Planos de alto ticket (funil BMW e máquinas; status "a confirmar com a Alpha")
| Crédito | 1ª parcela | Demais | Lance do bolso | Lance livre |
|---|---|---|---|---|
| R$ 306 mil | R$ 16.620,70 | 120x R$ 3.478,40 ou 60x R$ 6.956,80 | — | R$ 120.225,34 |
| R$ 696 mil | R$ 37.812,18 | 79x R$ 7.704,86 | R$ 248.647,85 | R$ 273.512,64 |
| R$ 902 mil | R$ 49.031,20 | 79x R$ 9.990,72 | R$ 322.422,49 | R$ 354.664,74 |
Todos com 30% de lance embutido. Os planos de 696 e 902 não aparecem em nenhum PDF da Alpha transcrito: confirmar antes de usar.
