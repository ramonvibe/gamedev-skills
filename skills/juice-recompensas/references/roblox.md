# Recompensas no Roblox: técnica e regras

Leia **só em projetos Roblox**. Fontes: Creator Docs conferidos em 04/12/2026. **✓**
marca frases conferidas. **Nada aqui foi executado no Studio.** Regras mudam: confira as
páginas antes de lançar.

## Itens aleatórios pagos

- **✓** As regras valem também para compras indiretas, como chaves, tokens de reroll ou
  moeda comprados com Robux.
- **✓** Sistemas de pity, luck boosts e rate-up contam como modificadores de chance.
- **✓** Mostre as chances em **porcentagem**, somando **exatamente 100%**. Com muitas
  casas decimais, arredonde e mostre um aviso.
- **✓** Em listas longas, um pop-up com a palavra "Info" ou "Details" serve. **Um ícone
  (i) sozinho não basta.**
- **✓** Recompensas aleatórias **não pagas**, como um baú aberto com uma chave achada,
  não exigem divulgação.
- **✓** Use `PolicyService:GetPolicyInfoForPlayerAsync()`. Com
  `ArePaidRandomItemsRestricted = true`, o jogador não pode usar geradores pagos, e o
  jogo precisa aplicar um dos tratamentos listados na página.

## Apresentação

- **✓** Descontos precisam ser **genuínos** (não "sempre em promoção") e **justos** (sem
  janelas curtas para pressionar).
- **✓** Não diga que algo está acabando se não estiver. Não use contagem regressiva
  falsa ou que reinicia.
- **✓** Para menores, troque "GET IT NOW" por "View Item", "LAST CHANCE, ACT NOW" por
  "See Price" e "BUY BEFORE IT'S GONE!" por "Open Shop".
- Inferência da pesquisa: animações de quase-ganho e brilho que distorcem a chance
  percebida em resultados pagos batem com a regra de nunca enganar, confundir ou
  pressionar. Não há regra explícita sobre quase-ganho.

## Público por idade

- **✓** Contas Roblox Kids aceitam conteúdo Minimal ou Mild. Roblox Select aceita até
  Moderate (9+). **✓** A avaliação para esse público exige 100 jogadas únicas de
  jogadores muito engajados nos últimos 60 dias.
- Para menores, ponha a festa no progresso e na coleção, não no gasto.

## Técnica

- **Moeda voando ao contador:** converta a posição com `Camera:WorldToViewportPoint`,
  anime uma imagem na UI e só então aumente o número.
- **O servidor credita a moeda.** O contador local reconcilia com o valor replicado,
  sem mostrar um número que depois volta.
- Módulos de mola para UI com licença MIT existem, como ripple e spr.

## Fontes

[Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items),
[Monetization](https://create.roblox.com/docs/production/monetization),
[Kids and Select](https://create.roblox.com/docs/production/publishing/kids-and-select) e
[PolicyService](https://create.roblox.com/docs/reference/engine/classes/PolicyService).
