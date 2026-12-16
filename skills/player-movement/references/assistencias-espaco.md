# Cantos, bordas e atração até um alvo

Onde não houver um jogo citado, trate como recomendação de engenharia. **Aim assist**
pertence aos controles; aqui, atração significa mover ou girar o personagem.

**Sumário:** tipos de ajuda · correção segura · 3D · hitboxes favoráveis · tipos de
atração · escolher o alvo · mover até o alvo · quando prejudica · online · testes

## Tipos de ajuda

| Tipo | Corrige | Risco principal |
|---|---|---|
| **Canto do teto** (corner correction) | Cabeça presa na quina durante a subida | Entrar onde não deveria |
| **Borda** (ledge correction) | Pés um pouco abaixo da borda | Virar um mantle gratuito ou cancelar a queda |
| **Dash** | Dash preso em uma quina | Mudar rota, distância ou alvo |
| **Canto em top-down** | Personagem preso em uma quina | Desviar para um perigo |
| **Degrau** (step offset) | Pequena altura no chão | Subir no ar ou em algo que não é chão |
| **Agarrar ou subir na borda** (ledge grab/mantle) | Uma borda escolhida, com mudança de estado | Pegar a borda sem querer e tirar o controle |

Não misture tipos só porque todos movem o personagem. Eles têm intenções e limites
diferentes.

## Correção segura

1. Faça o movimento normal com colisão contínua. Só continue depois de uma **colisão
   elegível**.
2. Confirme a intenção: direção, velocidade, estado, velocidade mínima e tipo de
   superfície. Defina o que fazer com o input neutro.
3. Teste posições da menor para a maior, dentro de um limite no mundo. **Verifique o
   caminho e o destino com o volume inteiro.** Testar só o destino permite atravessar
   paredes finas. No teto, *Celeste* testa só o destino de ajustes de até 4 px; isso
   pode ter pouco risco na escala e geometria dele, mas não em outro jogo.
4. Em um empate, use a intenção ou uma regra fixa, e não a ordem dos colisores. Se os
   dois lados forem iguais e não houver intenção, não corrigir pode ser mais justo.
5. Mova a colisão **uma vez**, preserve só o movimento desejado e atualize chão,
   plataformas e perigos. Registre motivo e distância. Suavize apenas o visual.
6. Limite a **soma por ação**, não só por tick. Quatro pixels a cada tick viram um
   trilho. Considere um cooldown ou exija sair do contato.

Em outro jogo, compare a correção com a largura da hitbox, a espessura da parede, o
menor vão e os pixels **na câmera real**. Os 4 px de *Celeste* são de uma imagem lógica
de 320×180, não uma regra.

**Exemplos de *Celeste*, conforme o código publicado:**

- **Teto, na subida:** de 1 a 4 px para o lado e 1 px para cima. A velocidade horizontal
  limita os lados; sem ela, testa a esquerda antes da direita.
- **Dash horizontal:** com `vy = 0`, até 4 px na vertical, testando 1 px à frente. No
  chão, se o personagem couber agachado, ele se abaixa.
- **Dash para baixo iniciado no ar:** até 4 px para o lado, conforme a velocidade.
- **Plataforma atravessável no dash horizontal:** até 6 px para chegar ao topo. Perto do
  chão, há outro ajuste com verificação de 3 px.
- **Levantar sob um teto, parado:** procura espaço a até 4 px e desliza a 50 px/s.
- Nos primeiros 0,05 s da sustentação do pulo, uma batida no teto sem correção não
  encerra a altura variável.

Em jogos **top-down**, observações de *Zelda* (NES) descrevem o alinhamento gradual a
uma meia-grade de 8×8 px enquanto o personagem anda. *A Link to the Past* usa quinas
arredondadas, que desviam o personagem em 45°. É uma análise externa antiga, sem a
velocidade exata do alinhamento no NES.

## Em 3D

- Use um volume varrido ou vários testes, o plano da borda e a normal do topo. A quina
  **vista** pela câmera pode não estar alinhada ao movimento.
- Limite separadamente a distância lateral, a altura e o avanço.
- Um **mantle** muda de estado: exija parede, topo andável, espaço livre, altura e
  intenção, e defina como sair dele.
- Não foram encontrados valores confiáveis de correção de canto em um jogo 3D.

## Hitboxes favoráveis

Às vezes, a colisão correta é melhor do que mover o personagem:

- O visual pode ser maior que a hitbox. Um quase acerto parece mais justo que uma
  punição sem contato visível.
- Em *Canabalt*, a hitbox do personagem (12×14 px em um sprite de 24×24) fica mais para
  trás. Isso ajuda perto de caixas e bordas. Os obstáculos têm só 2 px de altura, e os
  prédios se estendem 8 px além da arte. Cada ajuste resolve um erro diferente.
- Uma revisão relata que as hitboxes letais de *Disc Room* ligam após até 50 ms. É uma
  fonte secundária sobre o jogo.
- Meça no mundo e na **tela**. Essas regras também mudam o equilíbrio em PvP.

## Tipos de atração

| Efeito | O que muda | Bom para | Risco |
|---|---|---|---|
| **Escolher o alvo** | Só a seleção | Borda, interação ou golpe | Alvo errado |
| **Aceitar mais longe** | Distância ou janela, sem mover | Wall jump, agarrar ou interagir | Funciona longe demais |
| **Snap** | Posição ou direção em um passo | Encaixe pequeno e próximo | Teleporte ou câmera brusca |
| **Atração ou warping** | Movimento durante um tempo | Avanço do golpe, borda ou trilho | Perda de controle ou alcance escondido |

Diga qual efeito está usando: "magnetismo" também pode significar frear a mira, mover a
câmera ou desviar um tiro.

Em *Psychonauts 2*, um pulo que sai de certos estados procura postes ou bordas por
distância e ângulo. Com um alvo válido, calcula uma parábola e desliga o controle no ar
por pouco tempo. No pulo vertical até um poste, a busca acompanha a câmera e fica mais
tolerante em ângulos difíceis. Assim, também corrige erro de **percepção**.

Em *Celeste*, o autor descreve até 2 px de folga no wall jump e lembra de cerca de 5 px
no super wall jump. O código publicado usa uma sonda de 3 px nos dois. Com posições
inteiras, 3 px detectam uma folga de até 2 px. **Os 5 px continuam sem explicação.**

## Escolher o alvo

1. **Remova** os que estão bloqueados, inalcançáveis, perigosos, fora da tela, fora do
   alcance ou contra o input.
2. **Pontue** distância normalizada, ângulo até a intenção (input, velocidade ou câmera,
   conforme a ação), tempo até o contato, continuidade e prioridade.
3. Use **histerese** para não alternar alvos. Um input forte em outra direção deve poder
   trocar.
4. Se os dois melhores estão próximos, mas em lados opostos, **ajude menos**.

## Mover até o alvo

- Confira o **caminho inteiro** e o espaço de chegada. Ver o alvo não significa que dá
  para chegar até ele.
- Limite posição, ângulo, velocidade, aceleração e duração. Converta taxas por segundo
  para limites por tick.
- Reduza a ajuda se o jogador resiste. Só trave o alvo se a ação deixar isso claro.
  Cancele em morte, teleporte, bloqueio ou saída do limite.
- Em um golpe, inclua **movimento + hitbox** no alcance e no equilíbrio. Pare na
  distância de contato, não no centro do alvo.
- Guarde em cada ataque as condições de uso. Segundo a cobertura da GDC 2021, os ataques
  de *The Last of Us Part II* têm condições de alcance, direção e caminho livre. A
  timeline marca o contato, quando o ataque segue o alvo e a invencibilidade.
- **Virar também é uma ajuda.** Segundo um resumo da palestra, em *Dead Cells*, após
  pular por cima de um inimigo, um ataque feito antes da virada pode virar para ele. Use
  essa ideia só quando a intenção for clara e um input contrário puder vencer.
- Deixe uma única etapa decidir entre snap, correção e atração a cada tick, com limite
  **total**. Depois, recalcule os contatos.

## Quando prejudica

Perigos ao lado, puzzles, stealth, portas, plataformas móveis, rotas secretas, espaços
apertados, PvP, aliados entre inimigos, escolha tática de alvo, recuo e desafios em que
medir a quina é a habilidade. Marque as exceções na geometria ou no contexto, em vez de
espalhá-las pelo código do personagem. A ajuda pode mudar por dispositivo, mas seja
transparente em modos competitivos.

## Online

O servidor deve confirmar alvo, tick, distância, bloqueios e tempo. Nunca aceite sem
verificação uma posição corrigida pelo cliente. Reconcilie o movimento previsto e teste
atraso, perda e alvo que muda.

## Testes

- Varie a posição dentro e fora do limite, os dois lados, as velocidades e o input
  neutro, a favor e contra.
- Inclua teto baixo, perigo, parede fina, objeto móvel e mudanças de FPS.
- Para atração, use alvos móveis, sobrepostos, atrás da parede, pequenos, distantes e
  mudando de prioridade. Compare sem ajuda, só seleção, só movimento e tudo.
- Confirme: nenhuma correção fora do limite; volume sem sobreposição; mesma entrada,
  mesma decisão; soma dentro do limite; velocidade, dash e cargas corretos.
- Mostre também as **tentativas recusadas** no debug. A posição final sozinha esconde a
  causa.
- Meça alvo errado, movimento e giro adicionados, controle perdido, cancelamentos e
  ações contra o input. Pergunte se o jogador percebeu a ajuda, se ela foi justa e se
  conseguiu escolher outro alvo.
