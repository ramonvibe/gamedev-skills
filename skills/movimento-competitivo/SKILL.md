---
name: movimento-competitivo
description: >-
  Projeta movimento para shooters e jogos competitivos: estados de movimento ligados
  à precisão, strafe e counter-strafe, slide, velocidades por arma, legibilidade
  para o oponente, paridade entre dispositivos e decisões sobre técnicas emergentes
  como tap-strafe e bunny hop. Use ao ajustar PvP, quando jogadores acertam demais
  correndo, quando uma técnica de movimento parece injusta ou ilegível, ou ao decidir
  se mantém, limita ou remove uma tech. Use junto com player-movement. Serve para
  Roblox e outras engines. Não use para aim assist, netcode completo, pulos de
  precisão em obby ou traversal de exploração.
---

# Movimento competitivo

**Sensações-alvo: justiça e domínio.** No competitivo, o movimento é decidido **junto
com a precisão das armas e a rede**. Justo significa que o oponente consegue **ler e
responder** ao que aconteceu. Para pulo, aceleração e passo fixo, use `player-movement`.

## Limites e caminho rápido

- **Toda mudança aqui é equilíbrio.** Velocidade, precisão em movimento e techs mudam o
  meta. Informe o efeito. A decisão é da pessoa.
- **Não copie números.** Os únicos tempos encontrados são de um caso e foram medidos com
  FPS irregular.
- O servidor confirma os resultados. Movimento e precisão não podem depender só do
  cliente.

## Fluxo

### 1. Ligue movimento e precisão

Defina estados como correr, andar, agachar e parado, cada um com seu spread, e o
**tempo** entre eles.

- Um desenvolvedor da Riot escreveu que a maioria das armas de *VALORANT*, exceto
  shotguns, não deve ser confiável em movimento pleno. Andar ainda tem mais spread que
  parar, mas permite alguns tiros precisos a quem se move com método.
- No mesmo post, testes citados pela Riot mediram com counter-strafe: corrida até
  precisão de andar em 0,055 s, até a zona de precisão em 0,104 s e parada total em
  0,160 s. Com a tecla de andar, sem counter-strafe: 0,065, 0,110 e 0,170 s. O FPS era
  irregular, e a amostra não foi informada. **São exemplos, não metas.**
- **Desaceleração ativa mais rápida que a passiva** cria o counter-strafe como
  habilidade. A aceleração lateral deve ser curta o bastante para duelos legíveis e longa
  o bastante para que parar exija ação. Isso é uma inferência de design.
- Um patch de *VALORANT* aumentou o erro de rifles em movimento depois que uma zona de
  precisão permitia acertar "correndo".

### 2. Deixe o movimento legível

- A animação vista pelos outros deve mostrar a **velocidade real**, com hitbox e visual
  alinhados.
- Mudanças de direção instantâneas foram criticadas justamente pela falta de leitura.
- A rede muda a percepção: o alvo pode já ter parado na tela de quem atirou. Considere a
  vantagem de quem avança em uma esquina e o atraso visto pelos outros.

### 3. Decida sobre techs emergentes

Em 2021, a Respawn anunciou a remoção do tap-strafe em *Apex Legends* porque era
**inacessível, ilegível, sem resposta clara do oponente e ampliado por habilidades de
movimento**. Um designer reconheceu o valor como expressão de habilidade. A mudança
depois foi adiada por **efeitos colaterais inesperados**. Já a Riot transformou o
counter-strafe em habilidade esperada.

Para cada tech, pergunte:

1. O oponente e o espectador conseguem **ler** o que aconteceu?
2. Existe **resposta** a ela?
3. Funciona em **todos os dispositivos** suportados? Techs só possíveis no teclado criam
   um problema de justiça no crossplay.
4. Ela se **soma** a outras habilidades e gera velocidade multiplicativa?
5. O contexto é single-player ou speedrun, onde ela pode ser celebrada, ou competitivo?
6. Removê-la quebra outra parte do código de movimento?

**Meio-termo:** limite o ganho, dê animação e som próprios e ofereça outro input.

### 4. Meça

- Precisão por estado de movimento e abates em movimento pleno por arma.
- Uso de cada tech por faixa de habilidade, como o top 1% contra a mediana.
- Pergunte a quem morreu: "você entendeu o que o oponente fez?".

## Plataforma

Em **Roblox**, leia `references/roblox.md` antes de escrever código ou citar limites.
Em outra engine, confira autoridade, previsão e validação no servidor.

## Armadilhas

- **Jogadores acertam tudo correndo.** O tempo até a precisão é curto demais ou há uma
  zona que permite tiro em movimento. Meça cada estado.
- **Uma tech domina o meta.** Ela soma velocidade com outras habilidades. Limite o
  ganho antes de removê-la.
- **"Ele me acertou correndo."** Pode ser rede, não precisão. Compare o estado no
  servidor com o que o jogador viu.

## Conclusão

- [ ] Estados de movimento, spread e tempos de transição estão definidos e medidos.
- [ ] Parar exige ação, se o jogo quiser counter-strafe.
- [ ] Animação e hitbox mostram a velocidade real para os outros.
- [ ] Cada tech passou pelas seis perguntas.
- [ ] Movimento e precisão são validados no servidor.
- [ ] Mudanças foram apresentadas como decisões de equilíbrio.

**Lacunas:** sem velocidades oficiais de *VALORANT*, *Counter-Strike* ou *Apex*, sem
declarações de desenvolvedores sobre bunny hop e sem confirmação do estado atual do
tap-strafe.
