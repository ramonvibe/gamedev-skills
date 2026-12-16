---
name: juice-horror-tensao
description: >-
  Ajusta o feedback para terror e suspense: quando tirar juice, como manter a
  informação necessária de forma sutil, som espacial, UI no mundo, feedback do corpo
  do personagem, combate pesado sem empoderar, ritmo de tensão e alívio, sustos e
  acessibilidade sem depender só do áudio. Use quando o terror não assusta, o jogador
  se sente poderoso demais, o HUD quebra a imersão, os sustos cansam ou as mortes
  parecem injustas por falta de informação. Use junto com game-juice. Serve para
  Roblox e outras engines. Não use para IA de monstros, roteiro ou trilha completa.
---

# Juice de horror e tensão

No terror, o juice clássico (abundante, exagerado e festivo) trabalha **contra** a
tensão. Os exemplos publicados trocam o feedback por **som espacial, sinais no mundo e
incerteza**. A informação continua chegando, mas por canais que mantêm a imersão e a
dúvida. Para técnicas gerais, use `game-juice`.

## Limites e caminho rápido

- **Sutil não pode virar ilegível.** Se o jogador morre sem entender, o resultado é
  frustração, não medo.
- **Não dependa só do áudio.** Jogadores surdos ou com perda auditiva precisam de outra
  pista.
- Frequência de sustos e nível de horror podem mudar a classificação e o público do
  jogo. A decisão é da pessoa.
- Não há estudo controlado comparando muito e pouco juice no terror. As técnicas são de
  desenvolvedores e de inferência.

## Sensação → técnicas

| Sensação | O que cria | O que quebra |
|---|---|---|
| **Tensão:** antecipação sem resolução | Tirar festa, números e partículas de recompensa na exploração; som espacial indicando direção e distância; silêncio como sinal | HUD cheio de números; som alegre ao pegar itens |
| **Vulnerabilidade:** o oposto de poder | Feedback no corpo: respiração, batimento, mancar; impacto **pesado, mas não empoderador**, com inimigo que demora a cair | Juice de combate arcade |
| **Pavor:** imaginação | Monstro mais ouvido que visto; pistas indiretas | Monstro examinável de perto |
| **Susto:** pico | Contraste depois de longa sutileza | Sustos repetidos viram hábito |
| **Alívio:** depois do perigo | Momento calmo e sinal de segurança; achar munição traz alívio, não fanfarra | Sem pausa entre encontros |

**Evidência de desenvolvedores:**
- Em *Dead Space* (2008), a interface virou **parte do mundo**: vida na coluna do traje e
  menus holográficos, segundo o designer de UI Dino Ignacio na GDC 2013.
- O áudio de *Dead Space* usava **"fear emitters"**, marcadores invisíveis que aumentavam
  o medo ouvido com a proximidade. Quando o inimigo aparecia, a música de fundo
  importava pouco.
- Em *Dead Space 2*, o líder de som J White colocou vozes humanas **abaixo do limiar
  consciente** na mixagem, porque o ouvido reage a vozes mesmo sem percebê-las.
- Thomas Grip, da Frictional, diz que um monstro perde ameaça quando dá para examiná-lo
  de perto.

## Como testar

1. Entrevista depois da morte: "você sabia de onde vinha a ameaça?"
2. Tensão momento a momento: um controle deslizante durante o replay.
3. Áudio desligado com legendas e indicadores: a ameaça ainda é legível?
4. Se possível, medidas fisiológicas comparando versões, com consentimento.

## Plataforma

Em **Roblox**, leia `references/roblox.md`: a frequência de sustos afeta a
classificação de conteúdo e quem pode jogar.

## Armadilhas

- **O jogador se sente forte demais.** Feedback de combate exagerado. Corte festa e
  mantenha o peso.
- **Mortes "do nada".** Sutileza ilegível. Adicione uma pista sonora e uma visual.
- **Os sustos cansam.** Repetição. Espace e varie o contexto.
- **Um jogador surdo não sente a ameaça.** Tudo depende do som. Adicione legendas e
  pistas visuais diegéticas.

## Conclusão

- [ ] Juice festivo foi removido ou reduzido na exploração e no suspense.
- [ ] Toda informação necessária existe, de forma sutil, em pelo menos dois canais.
- [ ] Há ritmo de tensão e alívio, sem sustos repetidos.
- [ ] O efeito na classificação foi avaliado.
- [ ] Testes de legibilidade da ameaça foram feitos ou listados como pendentes.
