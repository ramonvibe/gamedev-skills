---
name: movimento-plataforma-3d
description: >-
  Ajusta pulos de precisão em 3D, obbies e percursos de obstáculos para que cada
  queda pareça culpa do jogador, não do jogo. Cobre leitura de profundidade (sombra
  embaixo do personagem e dos alvos), câmera durante o pulo, arcos previsíveis,
  momentum visível, ajuda discreta no pouso, métricas de vão e testes de erros de
  profundidade. Use quando jogadores caírem antes ou depois da plataforma, disserem
  que o pulo é injusto, errarem plataformas pequenas ou móveis, ou ao criar um obby
  ou fase de plataforma 3D. Use junto com player-movement, que traz pulo, gravidade,
  coyote time e buffer. Serve para Roblox e outras engines. Não use para plataforma
  2D, traversal com escalada ou wall run, combate, câmera geral ou montar a fase
  inteira.
---

# Movimento de plataforma 3D

**Sensação-alvo: precisão justa.** Depois de cair, o jogador deve pensar "eu errei", não
"o jogo me enganou". Em 3D, o principal inimigo dessa sensação é a **profundidade**: a
silhueta não mostra onde o personagem vai pousar. Esta skill cuida do que muda em 3D.
Para equações de pulo, coyote, buffer e passo fixo, use `player-movement`.

## Limites e caminho rápido

- **Comece pela leitura, depois mexa na física.** A maioria das quedas "injustas" em 3D
  pode vir de sombra, câmera ou colisão diferente do visual. Teste isso antes de mudar
  gravidade ou velocidade.
- **Altura, distância e vãos são métricas de fase.** Informe o que uma mudança quebra.
  A decisão é da pessoa.
- **Ajuda não substitui leitura.** Se a sombra falta, adicionar magnetismo esconde o
  problema.
- **Não existe valor universal.** A pesquisa não achou números publicados de jogos 3D
  para velocidade, pulo, ajuda no pouso ou ângulo de câmera.

## Fluxo

### 1. Diagnostique o tipo de erro

Grave as quedas e classifique cada uma:

| Erro | Sinal | Causa provável |
|---|---|---|
| **Profundidade** | Cai antes ou depois do alvo | Sombra, câmera, FOV ou arco imprevisível |
| **Lateral** | Cai para o lado | Direção relativa à câmera, stick, giro ou câmera girando no ar |
| **Momentum** | Vai longe ou curto demais sem motivo visível | Velocidade herdada, plataforma móvel ou corrida escondida |
| **Colisão** | Pousa no visual e cai, ou para no ar | Colisão maior ou menor que a arte, borda arredondada |

Depois de cada queda, pergunte **"por que você caiu?"** e separe "eu errei" de "o jogo
me enganou". Muitos erros de profundidade apontam para leitura; muitos laterais, para
controle ou câmera. Essa leitura é uma hipótese a confirmar.

### 2. Garanta a leitura

1. **Sombra embaixo.** A Nintendo descreve como regra das séries 3D de Mario: tudo que
   está no ar tem uma sombra logo abaixo. Olhando a sombra de uma moeda ou bloco, o
   jogador sabe onde pular. Em *Super Mario 3D Land*, a sombra do jogador cai exatamente
   sobre os inimigos para facilitar pisar neles, e o jogo funciona com o 3D desligado.
2. **Faça a sombra por raio para baixo**, sem depender da luz. Mantenha-a visível em
   chão escuro. Mudar tamanho ou opacidade com a altura pode mostrar a altitude.
3. **Sombra realista e sombra circular juntas** criam duas sombras. Decida qual mostra o
   pouso. Uma tese compara as duas, mas a pesquisa leu só o resumo. **Não há prova de que
   a circular seja sempre melhor.**
4. **Alvos também precisam de sombra:** plataformas móveis, coletáveis e inimigos. O
   jogador alinha sombra com sombra.
5. **Em multiplayer**, destaque a sombra do próprio jogador sobre as dos outros.
6. Outras opções: um círculo no chão com uma linha até ele, como em *Super Meat Boy 3D*,
   que também usa oito direções e fases alinhadas a 45° para facilitar a previsão. Foi a
   escolha para um jogo de precisão, não uma regra geral.

### 3. Estabilize a câmera do pulo

- **Não gire a câmera sozinha no ar.** Com controle relativo à câmera, o giro muda a
  direção do movimento no meio do pulo.
- Em pulos longos, incline levemente para baixo para mostrar o destino. Nunca esconda a
  área de pouso.
- Para cada trecho difícil, compare câmera fixa e livre. Use a skill da câmera em
  terceira pessoa para colisão e enquadramento.

### 4. Deixe o arco previsível

- Use **altura e distância máximas fixas** por tipo de pulo e exponha-as nas métricas
  da fase. Altura variável pelo botão é boa; variação escondida não.
- **Se correr aumenta o alcance, a regra deve ser visível:** animação, poeira ou som de
  corrida plena. Velocidade herdada de plataforma móvel precisa de uma pista.
- **Faça a colisão acompanhar a arte.** Arredondamentos e bordas invisíveis precisam de
  uma regra clara.
- Construa vãos com base em um valor conhecido. Os vãos obrigatórios **não podem
  depender** da ajuda.

### 5. Adicione ajuda discreta

Só depois da leitura, e para um erro observado:

- **Borda:** alguns centímetros de tolerância em plataformas pequenas.
- **Atração no ar:** leve, em direção ao centro de uma plataforma estreita, **só se o
  input já apontar para lá**. Nunca contra o input.
- Coyote e buffer seguem `player-movement`. Registre cada ajuda aceita ou recusada.

Estas regras de ajuda são recomendações de design; a pesquisa não achou uma palestra
sobre ajuda no pouso em 3D.

## Obby e percursos de obstáculos

**O caos deve vir dos obstáculos, não da física do personagem.** Em uma corrida ou
eliminação, a sensação "foi culpa minha" exige obstáculos com ciclo visível e aviso
antes do perigo. Física imprevisível do próprio personagem quebra a confiança. Mantenha
o mesmo pulo em todo o percurso, a não ser que uma mudança seja anunciada.

## Plataforma

Em **Roblox**, leia `references/roblox.md` antes de escrever código ou citar limites.
Em outra engine, confira sombras, raios e a orientação do controle na documentação.

## Armadilhas

- **"O pulo é injusto", mas a física está certa.** A sombra some sob outras sombras ou
  em chão escuro. Teste com a sombra de pouso ligada e desligada.
- **Erros laterais aparecem só em pulos longos.** A câmera gira no ar e muda a direção.
  Trave o giro automático durante o pulo.
- **O jogador pousa na arte e cai.** A colisão é menor que o visual. Mostre a colisão no
  debug e ajuste uma das duas.
- **Pulos de plataformas móveis vão longe demais.** A velocidade da plataforma entrou sem
  pista. Mostre-a ou limite-a.

## Conclusão

- [ ] Quedas foram classificadas em profundidade, lateral, momentum e colisão.
- [ ] Todo objeto relevante no ar tem uma sombra de pouso legível.
- [ ] A câmera não gira sozinha no ar e mostra o pouso.
- [ ] Alturas e distâncias máximas estão nas métricas, e os vãos não dependem de ajuda.
- [ ] Colisão e arte coincidem nas bordas.
- [ ] Testes A/B com sombra ligada e desligada, e com câmera fixa e livre, foram feitos
      ou listados como pendentes.
- [ ] Jogadores responderam "por que você caiu?", com respostas classificadas.

Separe: **funciona**, **faz o previsto**, **é claro** e **parece justo**. Só jogadores
confirmam a última.
