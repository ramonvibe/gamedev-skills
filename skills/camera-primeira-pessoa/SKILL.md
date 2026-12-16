---
name: camera-primeira-pessoa
description: >-
  Ajusta câmeras em primeira pessoa pelo gênero e pela sensação: horror,
  shooter competitivo, exploração ou immersive sim e parkour. Cobre FOV e tela,
  viewmodel, head bob, sway, roll, pouso, corpo visível, olhar para trás, mira e
  conforto em movimento rápido. Use ao criar ou corrigir um FPS, um horror em primeira
  pessoa ou parkour, quando a câmera enjoa, atrapalha a mira, parece "sem corpo" ou não
  passa tensão. Use junto com camera-base. Serve para Roblox e outras engines. Não use
  para terceira pessoa, aim assist, recoil da arma, screen shake de impacto ou VR.
---

# Câmera em primeira pessoa

Em primeira pessoa, o gênero decide **quanto movimento de câmera o jogador não
comandou**. Horror e parkour usam o corpo para presença e vulnerabilidade. O competitivo
trata a câmera como **instrumento de medição** e corta o que atrapalha a leitura. Para
suavização, ordem do frame, conforto geral e diagnóstico, use `camera-base`.

## Limites e caminho rápido

- **Pergunte primeiro:** a câmera comunica o estado do corpo (horror, parkour) ou mede
  o mundo (competitivo)? Corte as camadas que contradizem a resposta.
- **Não existe FOV certo para todos.** FOV, proporção e camadas mudam conforto e PvP.
  Informe o efeito. A decisão é da pessoa.
- Toda camada automática precisa de opção para desligar. Não prometa evitar enjoo.

## Sensação → técnicas

Valores relativos, não números. A tabela é inferência da pesquisa, salvo onde há fonte.

| Camada | Horror e tensão | Competitivo e justiça | Exploração e imersão | Parkour e velocidade |
|---|---|---|---|---|
| **Head bob** | Sutil, ligado a cansaço ou medo | Mínimo ou nenhum | Sutil | Evite; simule os olhos, não a cabeça |
| **Roll e tilt** | Lean manual; roll só em eventos | Nenhum automático | Lean manual | Pequeno e curto no wall run |
| **Pouso** | Marcado: peso vira vulnerabilidade | Pequeno, sem mexer na mira | Moderado | Curto; não atrasa o próximo input |
| **Corpo visível** | Mãos ou lanterna para ancorar | Viewmodel compacto | Mãos para interagir | Corpo inteiro e ponto de fixação |
| **FOV** | Mais estreito restringe a visão; teste enjoo | Fixo e igual, ou slider com teto | Médio | Mais largo; aumento curto na velocidade |
| **Olhar ao redor** | Olhar para trás pode custar tempo | Instantâneo, sem aceleração imposta | Livre | Livre; a animação pode guiar o olhar |

**O que cria cada sensação, segundo as fontes:**

- **Parkour:** em *Mirror's Edge*, a DICE removeu o head bob mostrado na GDC, passou a
  simular **os olhos**, alargou o FOV e colocou um **ponto central** opcional para fixar
  o olhar, inspirado em bailarinas. A arte "suja" do início também causava enjoo em alta
  velocidade e ajudou a levar a uma arte mais limpa. Nenhum número foi publicado.
- **Horror:** Thomas Grip, da Frictional, começa pelo tipo de horror desejado e deixa a
  imaginação trabalhar. Para ele, um monstro perde ameaça quando dá para examiná-lo de
  perto. Um produtor do remake de *Resident Evil 2* lembra que, na primeira pessoa, você
  vê o zumbi, mas não a si mesmo; isso pesa quando a sensação é a **luta corpo a corpo**.
- **Competitivo:** guias atribuem a *VALORANT* um FOV fixo de 103° e letterbox em
  ultrawide. *PUBG* criou servidores só em primeira pessoa porque parte dos jogadores
  achava injusto espiar cantos em terceira pessoa. São fontes secundárias; não há texto
  da Riot explicando a regra.

**O que quebra:** horror com câmera tão restrita que vira frustração de navegação;
competitivo com recoil visual que esconde o alvo; parkour com câmera presa a um osso
animado; exploração com FOV estreito em salas pequenas, que dá claustrofobia sem querer.

**Como testar:** compare A/B entre grupos diferentes, para evitar aprendizado.
- Horror: medo de 1 a 7 por trecho, pausas e vezes que o jogador olha para trás.
- Competitivo: tempo até detectar um inimigo por configuração e "morri sem ver".
- Parkour: questionário de enjoo e erros de pulo com e sem cada camada.

## Fluxo

1. **Escolha o perfil** da tabela e escreva a sensação e o que a quebraria.
2. **Defina FOV e tela.** Leia `references/fov-viewmodel.md` para FOV horizontal e
   vertical, proporções, viewmodel e camadas.
3. **Adicione uma camada por vez:** bob, sway, roll e pouso. Cada uma precisa de motivo
   na tabela e de opção para desligar.
4. **Teste o pior caso:** a sala menor, a maior velocidade, o pouso mais alto e a mira
   mais longa.

## Plataforma

Em **Roblox**, leia `references/roblox.md` antes de escrever código. Em outra engine,
confira FOV vertical ou horizontal, câmera separada para o viewmodel e ordem do frame.

## Armadilhas

- **A mira treme ao andar.** O bob mexe a câmera de mira. Mova só o viewmodel ou reduza
  o bob ao mirar.
- **Jogadores enjoam só no parkour.** A câmera segue um osso animado ou gira sem input.
  Simule os olhos e reduza roll e bob.
- **O horror não assusta.** O monstro fica visível tempo demais. Esconda e revele por
  som, sombra e cortes curtos.
- **Ultrawide vence partidas.** O FOV horizontal cresce com a proporção. Limite a
  proporção ou normalize o FOV horizontal.

## Conclusão

- [ ] O perfil e a sensação foram escritos, com o que a quebraria.
- [ ] Cada camada tem motivo, valor registrado e opção para desligar.
- [ ] FOV e viewmodel funcionam em cada proporção suportada.
- [ ] A mira usa a pose final e não sofre com bob, sway ou pouso.
- [ ] A sensação foi testada com pessoas, ou o teste ficou pendente.

**Lacunas:** não há números de bob, tilt ou pouso por gênero publicados por estúdios.
Nenhum estudo comparou primeira e terceira pessoa medindo medo em horror.
