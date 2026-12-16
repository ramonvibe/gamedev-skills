---
name: game-juice
description: >-
  Planeja, implementa, ajusta e diagnostica o impacto e o feedback das ações de
  um jogo (juice): hit stop, screen shake, squash and stretch, recoil visual,
  flashes, trails, partículas, som e vibração. Use quando um golpe, tiro, pulo,
  coleta ou acerto parecer fraco, sem peso ou sem graça, quando pedirem mais
  impacto, polish ou "juicy", ou quando os efeitos cansarem, causarem enjoo,
  esconderem a ação, saírem de sincronia ou mudarem com o FPS. Serve para
  Roblox e outras engines. Não use para dano e frame data, atraso de controle
  sem relação com efeitos, física do pulo, câmera que treme sem querer, produzir
  VFX ou sons do zero, nem para a acessibilidade do jogo inteiro. Para combate,
  recompensas, UI e compras, horror e tensão, ou falha e morte, use também a skill
  especializada.
---

# Game Juice

O jogador precisa entender **o que causou o quê** e sentir o impacto no tom do
jogo. Mais efeitos nem sempre ajudam. Em um estudo com 1.699 pessoas em um action
RPG, aumentar o feedback por igual, sem depender de acertar, reduziu a sensação de
competência. Feedback ligado ao acerto a aumentou. Uma explicação possível, não
testada isoladamente, é que o brilho dos golpes escondia os acertos.

## Limites e caminho rápido

- **Ajuste pequeno:** encontre o evento certo, mude uma camada, confira o resultado
  no jogo e verifique conforto e retorno ao normal. Não refaça o sistema inteiro.
- **Verifique a causa antes de aumentar:** se o input demora, o evento está errado,
  a hitbox não bate com a imagem ou a pose é ruim, corrija isso primeiro.
- **Hit stop, knockback e recoil da mira podem mudar as regras.** Trate como
  mecânica o que muda tempo, posição ou mira. Antes, informe o efeito em DPS,
  vantagem, cancels, i-frames e exposição. A decisão é da pessoa.
- Estilo, exagero e tom também são decisões da pessoa. Se não estiverem definidos e
  mudarem o resultado, proponha 2 ou 3 direções realmente diferentes.
- As regras do projeto prevalecem sobre os **padrões** desta skill, mas não sobre
  conforto e segurança. **Não existe valor ideal universal.** Todo número precisa
  de unidade, contexto e teste no jogo.

## Fluxo

### 1. Entenda o evento

Veja o jogo rodando, se puder. Descubra o estilo, a câmera, a rede, os dispositivos
e o relógio da simulação. Para cada evento, defina:

| Campo | Decide |
|---|---|
| **Importância:** muda uma decisão ou o estado? | Intensidade máxima |
| **Urgência:** é preciso agir agora? | Prioridade e contraste |
| **Frequência:** quantas vezes por minuto, no pior caso? | Duração, variação e limite |
| **Autoria:** eu fiz, sofri ou só vi? | Quem recebe cada efeito |
| **Certeza:** é previsto ou confirmado? | O que já pode aparecer |
| **Resultado:** acerto, bloqueio, erro, dano ou aviso? | Forma e tipo do sinal |
| **É essencial?** | Dois canais e proteção contra cortes |

Importância e urgência são diferentes. Subir de nível é importante, mas pode
esperar. Um passo atrás do jogador pode ser baixo e ainda assim urgente.

### 2. Crie a hierarquia

- Diferencie eventos por **forma, direção, ritmo, espectro, posição e material**
  antes de aumentar tamanho e volume.
- Use poucos níveis, como confirmação, contato, contato forte e marco. Deixe espaço
  para os maiores: se o golpe comum usa tudo, o chefe não tem como parecer mais forte.
- **Separe tentar, acertar e receber a confirmação.** O input pode responder na
  hora, mas o sinal de acerto depende do acerto. Bloqueio, acerto e erro precisam
  ser reconhecíveis.
- Nem toda camada cresce com o evento. Um momento maior pode ter menos partículas,
  uma pose mais clara ou um instante de silêncio.
- Em eventos repetidos, reduza primeiro brilho, cauda, detritos e shake. Preserve a
  confirmação. Ao agrupar acertos, mantenha o total e os resultados que importam.

### 3. Organize as camadas no tempo

`t0` é o contato que o jogador percebe, não sempre o frame em que o código roda.

| Fase | Use para | Erro comum |
|---|---|---|
| **Antecipação** | Pose, direção, peso e preparação do som | Atrasar o controle para parecer pesado |
| **Contato** (`t0`) | Pose clara, forma no ponto certo, início do som e pulso | Cada camada começar em um evento diferente |
| **Reação** | O alvo cede, resiste ou bloqueia; a câmera se acalma | Reagir igual a acerto e bloqueio |
| **Depois** | Recuperação, marca, poeira, cauda ou silêncio | Esconder a próxima decisão |

- Use **um evento de contato** com ID, instante, posição, normal, direção, material,
  força, autor, alvo e resultado. Todas as camadas reagem a ele. Se um efeito
  acionar o outro em sequência, os atrasos se somam.
- O **início** das camadas do contato deve parecer um só momento. Os **picos** podem
  variar: som agora, pico da câmera depois e poeira por mais tempo.
- **Contato previsível** (marcador de animação, ritmo): envie cada canal antes, de
  acordo com a latência medida: `t_envio = t0 - L_canal`.
- **Contato imprevisível** (hitscan, física): acione tudo no mesmo tick e reduza a
  latência. Não atrase o canal rápido para esperar o lento sem medir e testar.

### 4. Implemente uma parte pequena

Faça **um evento comum e um importante** antes de ampliar. Leia só o necessário:

| Se envolver | Leia |
|---|---|
| Pausa no contato, câmera lenta, multi-hit ou hit stop online | `references/hit-stop.md` |
| Screen shake, kick, recoil de câmera ou mira | `references/camera-shake.md` |
| Squash and stretch, easing, molas, knockback, flash, trail ou partículas | `references/visual.md` |
| Som, sincronia, vibração ou gatilhos adaptativos | `references/som-haptica.md` |
| **Flash, movimento de tela ou vibração**, novos ou alterados | `references/conforto.md` |
| Problema sem causa clara, medição ou comparação de versões | `references/diagnostico.md` |
| Dúvida sobre o que os estudos mostram | `references/evidencias.md` |

Regras que valem para todas as camadas:

- **Tempo:** use segundos ou ticks fixos da simulação, não frames desenhados. Uma
  contagem de frames desenhados dura metade do tempo em 120 FPS que em 60 FPS.
- **Regra separada da apresentação:** deforme ou balance um nó visual, sem alterar
  colisores, mira ou posição real por acidente. Se a mudança for mecânica, deixe
  isso claro e balanceie.
- **Sobreposição:** defina o que acontece com 1, 5 e 20 eventos iguais. Use o maior
  valor, um limite ou agrupamento. Evite somas sem limite.
- **Estado:** guarde a base separada dos efeitos. Pausar, morrer, trocar de câmera,
  perder o foco ou desconectar não pode deixar câmera, pausa ou vibração presas.
- **Online:** nunca pare o mundo oficial por um golpe comum. A previsão pode mostrar
  um efeito leve e reversível. Morte, recompensa e sinais que mudam decisões
  esperam a confirmação. Use o ID para não repetir efeitos.
- **Conforto:** o padrão precisa ser confortável. Permita reduzir ou desligar shake,
  flashes, movimento e vibração separadamente. **0% é zero.** Informação essencial
  precisa de **dois canais disponíveis** no aparelho. Cor e brilho são um só canal:
  o visual.

### 5. Adapte ao contexto e à sensação

Cada contexto muda as técnicas e a sensação pedida. Use a skill especializada, se
existir:

| Contexto | Skill | Sensação principal |
|---|---|---|
| Golpes, tiros, magias, dano recebido, kills e chefes | `juice-combate` | Poder, peso e justiça |
| Coleta, raridade, loot, level up, simulator e tycoon | `juice-recompensas` | Satisfação, surpresa e progresso, sem enganar |
| Botões, menus, compras, erros e notificações | `juice-ui-compras` | Clareza e confiança |
| Terror, suspense e exploração tensa | `juice-horror-tensao` | Tensão e vulnerabilidade |
| Morte, derrota, game over e respawn | `juice-falha-morte` | "Foi culpa minha", e mais uma tentativa |

**Perfis de sensação.** Cada sensação é um perfil de quanto, quando, onde e por qual
canal, não um efeito isolado. A tabela é inferência da pesquisa; só poder e justiça
têm apoio direto em estudos ou desenvolvedores.

| Sensação | Alavancas | Risco | Teste |
|---|---|---|---|
| **Poder** | Resposta grande ao **acerto**, reação forte do alvo, camada exclusiva de kill | Oclusão; tudo vira poder | Competência e frame congelado |
| **Peso** | Antecipação, impacto com pausa, recuperação, som grave, força pela massa ou altura | Controle lento | Ordenar objetos pelo peso percebido e medir o atraso do input |
| **Satisfação** | Fim claro, ação ligada ao contador, som "redondo" | Cansaço com a repetição | Sessão longa: "o que irritou?" |
| **Surpresa** | Evento raro com camada inédita e significado; não aleatório puro | Hábito; manipulação com dinheiro | "Momento favorito" e quantos pulam a animação |
| **Tensão** | Menos juice, som espacial, incerteza, sinais no mundo | Ilegível vira frustração | "Sabia de onde vinha?" |
| **Calma** | Pouca amplitude, ritmo lento, sem shake | Tédio | Relaxamento relatado e duração da sessão |
| **Urgência** | Ritmo que acelera, cor de alerta, contador | Ansiedade; **pressão de compra é proibida** | Erros sob pressão e estresse relatado |
| **Justiça** | Aviso antes do perigo, causa da morte clara, volta rápida | Sutileza ou ruído escondendo o aviso | "Por que morreu?" e novas tentativas |

- **Escalada:** cresça em canais, duração e camadas exclusivas, não só em intensidade.
  Guarde o pico para os marcos.
- **Variação:** separe **microvariação** (tom, amostras, rotação), que evita cansaço,
  de **variação com significado** (outro efeito, outra coisa aconteceu). No estudo de
  1.699 pessoas, variação aleatória não aumentou a curiosidade.
- **Orçamento:** defina por contexto quantos canais e qual intensidade máxima. Em um
  estudo com 3.018 pessoas, níveis médios e altos de juice foram melhores que os
  extremos.

**Contextos sem skill própria, com pouca evidência:**

- **Movimento:** o feedback serve primeiro para **ler o estado** (posso dar dash? estou
  no chão?). *Celeste* mostra os dashes disponíveis pela cor do cabelo, mas um dev indie
  achou que a cor do personagem passava despercebida sem contraste. Pouso proporcional
  à altura dá peso; pousos comuns devem ser quase silenciosos. Speed lines, FOV e blur só
  acima de um limite e ajustáveis, como pede a XAG 117. Antecipação visual nunca atrasa a
  física.
- **Destruição:** mostre **o que quebra** antes do golpe e **o que mudou** depois. Use
  estágios de rachadura, som por material e detritos que assentam ou somem. Detritos
  não podem esconder inimigos. A pesquisa não achou postmortems nem estudos.

Para outros gêneros:

| Contexto | Priorize | O exagero atrapalha quando |
|---|---|---|
| Plataforma de precisão | Resposta, bordas e estado do movimento | Deformação parece mudar a colisão |
| Puzzle | Causa, regra, cadeia e erro | A cascata esconde a peça ou atrasa a jogada |
| Narrativa ou jogo calmo | Gesto, ritmo e significado | A recompensa festiva não combina com a cena |
| Realista ou simulação | Massa, material, atrito e reação local | O truque aparece mais que o contato |
| Ritmo | Relógio do áudio, julgamento e calibração | A pausa global tira o jogo da música |
| VR | Câmera estável e reação no mundo | Shake ou movimento imposto mexe com a visão |

Peso não exige shake forte. Pose, arco, reação, som, material e a decisão antes do
golpe também comunicam peso.

## Plataforma

Identifique a engine, a versão e os dispositivos. Em **Roblox**, leia
`references/roblox.md` antes de escrever código ou citar limites. Em outra engine,
use este núcleo e confira APIs, unidades, ordem de execução e limites na
documentação oficial. Não adapte código do Roblox por suposição. O pseudocódigo
desta skill não foi testado em uma engine.

## Armadilhas

- **Tudo parece forte e nada se destaca.** A intensidade já chegou ao máximo.
  Reduza o evento comum, diferencie pelo tipo de sinal e compare os dois em sequência.
- **O jogo trava ao acertar um grupo.** As pausas estão se somando. Use a maior, uma
  por ataque ou um limite de tempo parado. Teste 1, 5 e 20 alvos e multi-hit.
- **A câmera não volta ao lugar.** A pose com shake virou a nova base. Guarde a base
  separada e meça a diferença no fim.
- **A mira não bate com o tiro.** O shake move a imagem, mas não o tiro. Projete a
  mira real ou reduza o shake com zoom. Meça o erro em vários FOVs.
- **Um aviso some em lutas cheias.** Efeitos decorativos ocuparam as vagas. Reserve
  espaço para os essenciais e registre por que cada efeito foi descartado.
- **O efeito parece certo no teste, mas cansa depois.** Teste repetição e sessão
  longa, não só um golpe isolado.

## Conclusão

Verifique o que se aplica e mostre a evidência:

- [ ] O contato fica claro em um único frame, **mudo**, sem vibração e sem cor. Os
      resultados que precisam ser diferentes podem ser reconhecidos.
- [ ] Os tempos continuam iguais em 30, 60 e 120 FPS, dentro da precisão do tick.
- [ ] O input antes, durante e no último tick da pausa segue a regra definida.
- [ ] Com 1, 5 e 20 eventos, o sinal essencial continua presente e há limite.
- [ ] A câmera, as escalas, os relógios e a vibração voltam ao normal após pausa,
      morte, troca de cena e desconexão.
- [ ] As opções em 0% desligam os efeitos, e o jogo continua compreensível.
- [ ] Flashes foram avaliados na imagem final. Passar em um limite **não** torna o
      jogo "seguro para epilepsia".
- [ ] O pior caso foi medido no aparelho mais fraco previsto, com tempos de frame.
- [ ] Mudanças nas regras foram listadas e aprovadas.

Separe: **funciona**, **faz o previsto**, **é claro** e **causa a sensação
pretendida**. Só jogadores podem confirmar a última. Se não puder rodar o jogo, ver
a imagem ou ouvir o som, diga quais itens faltam. Se uma mudança não melhorar em
duas tentativas, volte à última versão boa e investigue a causa.
