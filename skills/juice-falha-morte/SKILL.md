---
name: juice-falha-morte
description: >-
  Ajusta o feedback de falha, morte, derrota e respawn para que o jogador entenda a
  causa e queira tentar de novo. Cobre o momento da causa, tempo até voltar a jogar,
  progresso parcial, tom sem humilhação, mortes que devem pesar em roguelikes e
  permadeath, e o que nunca mostrar depois da derrota. Use quando morrer frustra
  demais, o jogador não sabe por que morreu, as pessoas desistem após morrer, a
  animação de morte cansa ou aparece oferta depois da derrota. Use junto com
  game-juice. Serve para Roblox e outras engines. Não use para dificuldade, checkpoints
  ou economia.
---

# Juice de falha e morte

Edmund McMillen, de *Super Meat Boy*: a frustração vem da penalidade, e sem sistema de
vidas "a penalidade é quanto tempo leva para voltar a jogar". O renascimento é quase
instantâneo, e a ação nunca para. O objetivo era ser "difícil, mas não injusto". O
feedback de morte precisa **explicar a causa** e **devolver o controle**. Para técnicas
gerais, use `game-juice`.

## Limites e caminho rápido

- Quanto a morte pesa (perda de itens, permadeath) é decisão de design da pessoa.
- **Nunca mostre a loja depois da derrota** para vender vantagem. A ACM, da Holanda,
  chama isso de pressão indevida e proibida.

## Sensação → técnicas

| Sensação | O que cria | O que quebra |
|---|---|---|
| **Justiça:** "foi culpa minha" | Um instante curto de **causa**: destaque no perigo e pausa no golpe; tolerância de input como em *Celeste* | Causa fora da tela ou escondida |
| **Determinação:** "mais uma" | Volta ao controle proporcional à frequência de mortes; progresso parcial, como distância alcançada e melhor tentativa | Animação longa e não pulável em trecho difícil |
| **Peso:** a morte importa | Sequência mais longa e solene em jogos com perda alta, ainda com causa legível e caminho de volta claro | Usar o peso em mortes frequentes |
| **Respeito** | Tom sem deboche; pular a animação depois da primeira vez | Som de "fail" jocoso repetido 100 vezes; festa do inimigo |

- *Super Meat Boy* termina a fase com um replay de **todas** as tentativas ao mesmo
  tempo, o que transforma as mortes em um tipo de recompensa.
- Maddy Thorson descreve em *Celeste & Forgiveness* técnicas de tolerância, como coyote
  time, buffer e correção de cantos, que aceitam a intenção do jogador.
- Kao e colegas citam um estudo em que elogio e competência se correlacionaram
  **negativamente** com jogar de novo, resultado que eles chamam de intrigante. Não
  exagere no consolo.
- Em *Candy Crush*, quase-vitórias excitaram mais que derrotas comuns. Não fabrique
  quase-vitórias para vender novas tentativas pagas.

## Como testar

1. Telemetria: tempo da morte até o próximo input, abandono logo após morrer e
   tentativas por trecho.
2. Pergunte "por que você morreu?". Se o jogador não sabe, o feedback falhou.
3. Compare respawn rápido e lento medindo novas tentativas e frustração relatada.

## Plataforma

Em **Roblox**, siga as regras de loja da plataforma: não use contagem regressiva falsa
nem pressão para comprar depois da derrota. Em jogos com renascimento padrão, meça o
tempo real até o controle voltar.

## Armadilhas

- **Desistência após morrer.** Volta lenta. Encurte o caminho até o controle.
- **"Morri do nada."** A causa não aparece. Destaque o perigo no instante da morte.
- **A morte virou piada sem querer.** O tom repetido humilha. Varie ou suavize.

## Conclusão

- [ ] A causa de cada morte fica clara em um instante.
- [ ] O tempo até o controle combina com a frequência de mortes.
- [ ] Nenhuma oferta ou loja aparece depois da derrota.
- [ ] A animação de morte pode ser pulada após a primeira vez.
- [ ] Os testes de causa e de abandono foram feitos ou listados como pendentes.

**Lacunas:** não há números primários de tempo de respawn de *Super Meat Boy* ou
*Celeste*.
