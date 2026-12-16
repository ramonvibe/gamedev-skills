---
name: movimento-traversal
description: >-
  Projeta e ajusta traversal: escalada, mantle, ledge grab, wall run, slide,
  balanço em corda ou teia e planar, com stamina, assistências de aderência, câmera
  de antecipação e métricas de fase. Use ao criar parkour, escalada livre, wall run
  ou glide, quando jogadores não confiam na parede, não usam a habilidade, falham ao
  agarrar bordas, enjoam durante a traversal ou quando a liberdade de movimento
  quebra a fase. Use junto com player-movement, que traz pulo, gravidade e passo
  fixo. Serve para Roblox e outras engines. Não use para pulos de precisão em obby,
  movimento competitivo de shooter, esquiva de combate ou veículos.
---

# Movimento de traversal

**Sensações-alvo: liberdade, fluxo e velocidade.** Traversal funciona quando o jogador
**quer** usá-la, **confia** nela e entende seus **limites**. Esta skill cuida do que é
próprio da traversal. Para pulo, gravidade e passo fixo, use `player-movement`.

## Limites e caminho rápido

- **Cada habilidade cria métricas de fase:** altura máxima de mantle, comprimento de
  wall run, distância de planeio por altura perdida e segundos de escalada. Informe o
  que muda. A decisão é da pessoa.
- **Liberdade total muda o level design.** Adam Robinson-Yu, de *A Short Hike*, diz que
  é difícil fazer fases interessantes quando o jogador pode voar para qualquer lugar.
  Com escalada ou voo livre, a fase passa a usar pontos de interesse visíveis, e não só
  caminhos.
- **Movimento da visão sem input pode causar enjoo.** Teste conforto em primeira pessoa.

## As cinco partes

Um padrão comum nas fontes, organizado como inferência:

| Parte | Pergunta | Exemplos documentados |
|---|---|---|
| **Gatilho** | Como começa? | Contexto automático ou um botão; *Marvel's Spider-Man* inicia e completa o balanço com **um só botão** |
| **Aderência** | O que ajuda a ficar? | No primeiro protótipo de *Titanfall*, a parede **puxava** o jogador |
| **Recompensa** | Por que usar? | *Titanfall*: wall run dá **mais velocidade** que o chão |
| **Limite** | Quando acaba? | Stamina em *Breath of the Wild* e *A Short Hike*; gravidade gradual no wall run |
| **Leitura** | Como o jogador prevê? | Câmera e animação **antes** da mudança de estado |

## Fluxo

### 1. Dê um motivo

A equipe de *Titanfall* perguntou: por que correr na parede se dá para dar a volta? A
resposta foi **velocidade**. Pular da parede dá mais impulso, e o slide dá um pequeno
impulso inicial. Segundo um artigo, as acrobacias chegam a cerca de 48 km/h, mais que o
dobro do sprint. Depois de um teste técnico de *Titanfall 2*, a Respawn disse que deixaria
o wall run mais rápido e o encadeamento mais fácil para preservar o momentum.

**Teste:** o jogador escolhe a traversal quando o chão também serve? Se não, falta
recompensa.

### 2. Construa a confiança

- **"É difícil treinar as pessoas a confiar na parede, porque parece que você vai
  cair."** A Respawn resolveu isso com level design: trechos de treino e wall run
  obrigatório no início da campanha de *Titanfall 2*.
- **Aderência:** comece puxando para a superfície e adicione gravidade **gradual**, como
  na evolução do wall run de *Titanfall*. Snap para bordas e alinhamento ao ponto de
  balanço seguem a mesma ideia. **Nunca puxe contra o input.**
- **Detecção:** distinguir rampa de parede e ignorar laterais de degraus é difícil.
  *Titanfall 2* mudou o início do wall run perto do topo da parede para o jogador não
  cair por cima dela.
- **Superfícies precisam de linguagem visual.** Algo que parece escalável e não é, ou o
  contrário, quebra a confiança.

### 3. Defina o limite e a falha

- Stamina limita a escalada. Em *Breath of the Wild*, ao acabar a stamina, o jogador
  pode **deslizar parede abaixo** em vez de cair. Uma versão que deixava descansar
  cravando a arma na parede foi cortada.
- **Falha suave** é um padrão útil em exploração. Mostre a stamina perto do personagem.
- Em *A Short Hike*, penas aumentam a stamina, e chegar ao topo com menos que o esperado
  é possível, só mais difícil.

### 4. Antecipe com câmera e animação

- Em *Titanfall*, a câmera começa a **inclinar já no pulo em direção à parede**, antes
  do wall run, e inclina para longe da parede durante a corrida.
- O bob de pouso escala com a altura da queda. **Mas mover a visão sem input pode causar
  enjoo:** a equipe viu náusea com bob e retícula fixa. Ofereça redução.
- "Pensamos em como cada coisa vai parecer quando você fizer." Animação é parte da
  leitura, não enfeite.

### 5. Itere em uma área de teste

O wall run de *Titanfall* foi prototipado por dias, com algumas centenas de iterações.
*Marvel's Spider-Man* levou cerca de três anos para acertar o balanço. **Reserve tempo e
uma área de teste**, com todas as superfícies e alturas.

Miyamoto passou cerca de uma hora só escalando árvores em um protótipo de *Breath of the
Wild*. A equipe percebeu que escalar podia ser tão divertido quanto lutar.

## Plataforma

Em **Roblox**, leia `references/roblox.md` antes de escrever código ou citar limites.
Em outra engine, confira casts, estados e animação na documentação oficial.

## Armadilhas

- **Ninguém usa o wall run.** Falta recompensa ou confiança. Meça escolha e falhas.
- **O jogador aperta perto da borda e nada acontece.** Registre esses "erros de
  intenção" em um mapa de calor e ajuste a detecção ou a leitura.
- **O personagem sobe no topo da parede e cai do outro lado.** O início perto do topo
  precisa de regra própria.
- **A traversal enjoa.** Câmera girando sozinha ou bob forte. Reduza e ofereça opções.
- **A fase perdeu o sentido.** A liberdade pulou os caminhos. Use pontos de interesse ou
  limites de stamina.

## Conclusão

- [ ] Cada habilidade tem gatilho, aderência, recompensa, limite e leitura definidos.
- [ ] As métricas de fase de cada habilidade estão registradas.
- [ ] Jogadores escolhem a traversal sem ser forçados, ou o motivo foi listado.
- [ ] Erros de intenção perto de bordas foram medidos.
- [ ] Superfícies usáveis e não usáveis têm aparência consistente.
- [ ] Conforto foi testado com questionário e opções de redução.

**Lacunas:** a pesquisa não abriu as palestras de *Marvel's Spider-Man* e de *Breath of
the Wild* nem achou fontes primárias sobre mantle e ledge grab com valores. Separe
**funciona**, **faz o previsto**, **é claro** e **dá a sensação de liberdade**; só
jogadores confirmam a última.
