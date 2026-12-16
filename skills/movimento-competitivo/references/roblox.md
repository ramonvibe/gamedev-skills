# Movimento competitivo no Roblox

Leia **só em projetos Roblox**. Fontes: nota 09 da pesquisa e Creator Docs conferidos em
02 e 04/12/2026. **✓** marca frases conferidas de novo; o ✓ vale só para a própria
frase. **Nada aqui foi executado no Studio.** Server Authority, aceleração e estados
estão em `player-movement`.

## Hitbox igual

- **✓** O preset **Consistent Gameplay** das Avatar Settings dá a todos a mesma altura e
  a mesma caixa de colisão. Hitbox igual é um requisito de justiça. **StarterCharacter
  não é afetado**, segundo o anúncio.
- O custo é a liberdade de avatar. A decisão é da pessoa.

## Autoridade

- Sem Server Authority, o cliente dono da física pode falsificar posição, atravessar
  paredes e disparar `Touched` que o servidor não viu. **Valide no servidor** o
  deslocamento por tick, a velocidade e os estados.
- Com Server Authority, a habilidade de movimento precisa rodar no código de simulação
  compartilhado para a previsão não puxar o jogador de volta.
- Precisão e spread por estado de movimento devem ser calculados no servidor a partir do
  estado que **ele** conhece.

## Feedback de tiro

- O atirador toca som e efeito na hora. **Dano e morte vêm do servidor**, por
  `RemoteEvent` confiável.
- Efeitos cosméticos frequentes cabem em `UnreliableRemoteEvent`. **✓** Mensagens acima
  de 1000 bytes são descartadas. **✓** Os dois tipos de remote têm cerca de 500
  requisições por segundo por cliente, divididas entre os remotes do mesmo tipo. **✓** A
  entrega não tem ordem garantida; use número de sequência.

## Fontes

[Avatar Settings](https://create.roblox.com/docs/studio/avatar-settings),
[network ownership](https://create.roblox.com/docs/physics/network-ownership) e
[UnreliableRemoteEvent](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent).
