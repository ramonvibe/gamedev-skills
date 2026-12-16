---
name: camera-lock-on
description: >-
  Projeta lock-on e câmeras de alvo pelo subgênero e pela sensação: duelo de
  soulslike, character action contra grupos e action-RPG com monstros grandes. Cobre
  escolher, trocar, manter e soltar alvos, enquadrar alvo e jogador, alvo muito perto,
  chefes gigantes, voo, grupos, pontos de mira por parte, modo de foco sem trava e
  movimento em strafe. Use ao criar um sistema de lock-on, quando a câmera perde o
  chefe, atravessa o chão, "respira" no zoom, troca de alvo errado ou não passa ameaça
  e escala. Use junto com camera-base. Serve para Roblox e outras engines. Não use para
  aim assist de tiro, câmera livre em terceira pessoa ou cutscenes.
---

# Câmera de lock-on

O lock-on comunica **ameaça e escala** pelo que mantém no quadro e pelo que deixa sair.
Para suavização, conforto e diagnóstico, use `camera-base`. Seleção, troca, estados e
enquadramento estão em `references/lock-on.md`.

## Limites e caminho rápido

- **Câmera travada não garante acerto.** Separe alvo da câmera, alvo do ataque e
  sugestão de mira.
- Mudar o lock-on muda a dificuldade do combate. Informe o efeito. A decisão é da
  pessoa.
- **Deixe o jogador escolher** entre lock-on e câmera livre contra alvos grandes.
  Jogadores de *Dark Souls III* desligam o lock-on para aparar melhor alguns chefes.

## Sensação → técnicas

As regras por subgênero são inferência da pesquisa; não há fonte primária da
FromSoftware nem da PlatinumGames.

| Subgênero e sensação | Enquadramento | Rotação | Troca de alvo | Contra alvos grandes |
|---|---|---|---|---|
| **Soulslike:** duelo, peso e punição | Mais baixa e mais perto do eixo jogador → alvo | Amortecida, para o ataque "chegar" na tela | Deliberada | Pitch sobe com o tamanho; lock-on pode ser pior que câmera livre |
| **Character action:** estilo contra grupos | Distância média e grupo no quadro | Rápida | Rápida; prioriza o próximo atacante | Igual aos grupos |
| **Action-RPG de monstros:** caçar partes | Afasta pela distância ao monstro, não a cada golpe | Suave | Por partes | Mira em partes, como cabeça, pernas ou feridas; foco que orienta sem travar |

**O que comunica ameaça e escala:**
1. **Tamanho na tela:** o alvo ocupa mais quadro quando se aproxima para atacar.
2. **Ângulo:** pitch baixo olhando para cima sugere potência. Em um estudo fora de jogos,
   uma câmera baixa fez a mesma pessoa parecer mais alta, com efeito pequeno.
3. **O que fica fora do quadro:** avise ataques que vêm de fora.
4. **Ritmo:** uma câmera que reage um pouco atrasada ao avanço do chefe vende massa;
   reagir na hora vende leveza. Em *Shadow of the Colossus*, um colosso que nadava na
   velocidade do herói "parecia fraco", e a ideia caiu.

**Fontes de desenvolvedores:** em *Monster Hunter Wilds*, o Focus mode "não é uma câmera
de lock-on": ele destaca feridas para mirar golpes. A Capcom ouviu em testes que era
difícil saber quais ataques funcionavam. Um devlog indie relata a câmera de lock-on
descendo abaixo do chão perto de um chefe, porque o mesmo rig servia a inimigos comuns e
chefes.

**O que quebra:** mirar o centro de um modelo enorme, com só as pernas na tela; câmera
atravessando o chão; zoom que "respira" a cada golpe; giro rápido demais quando o chefe
salta por cima.

**Como testar:** grave lutas e conte "não vi o golpe", perdas do alvo e trocas erradas.
Pergunte o tamanho percebido do chefe e se a derrota foi justa, de 1 a 7. Compare
lock-on e câmera livre contra o maior chefe.

## Fluxo

1. **Escolha o subgênero** e escreva a sensação e o que a quebraria.
2. **Monte estados, escolha, troca e saída** com `references/lock-on.md`.
3. **Defina pontos de mira** por inimigo: centro, partes ou pontos que mudam com a
   distância. Chefes precisam de regra própria.
4. **Teste o pior caso:** alvo colado, salto por cima, voo, grupo grande, chão
   irregular e paredes.

## Plataforma

Em **Roblox**, leia `references/roblox.md` antes de escrever código. Em outra engine,
confira quem controla a rotação do personagem e como o input se torna movimento.

## Armadilhas

- **A câmera desce abaixo do chão perto do chefe.** O pitch segue um ponto alto demais.
  Limite o pitch e mova o ponto de mira com a distância.
- **Só as pernas aparecem.** O ponto de mira é o centro do modelo. Use partes ou suba o
  ponto com o tamanho.
- **O zoom respira.** Distância e grupo disputam o tamanho na tela. Dê um dono a esse
  tamanho.
- **O strafe gira sem controle quando o alvo está colado.** A direção ao alvo muda rápido
  demais. Limite a taxa de giro e use uma regra de alvo muito próximo.

## Conclusão

- [ ] O subgênero e a sensação foram escritos.
- [ ] Estados, escolha, troca e saída funcionam com input de todos os dispositivos.
- [ ] Chefes grandes têm pontos de mira e limites de pitch próprios.
- [ ] Lock-on e câmera livre foram comparados contra o maior chefe.
- [ ] A sensação foi testada com pessoas, ou o teste ficou pendente.

**Lacunas:** não há números primários de pitch ou distância por tamanho de chefe.
