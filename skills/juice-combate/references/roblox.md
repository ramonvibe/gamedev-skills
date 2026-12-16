# Feedback de combate no Roblox

Leia **só em projetos Roblox**. Fontes: nota 09 da pesquisa e Creator Docs conferidos em
04/12/2026. **✓** marca frases conferidas de novo. **Nada aqui foi executado no Studio.**
Hit stop, shake e vibração no Roblox estão na `game-juice`.

## Quem toca o quê

Divisão recomendada pela pesquisa (inferência):

| Quem | Toca | Quando |
|---|---|---|
| **Atacante** | Som de golpe ou disparo, animação, pausa local, flash e vibração | Na hora, como previsão. Se o servidor recusar, **não desfaça o cosmético**; só não mostre o dano |
| **Servidor** | Valida alcance, cooldown, linha de visão e invencibilidade | Envia resultado (dano, kill, crítico) por `RemoteEvent` **confiável** |
| **Vítima** | Reação, vinheta, câmera e vibração | **Só com a confirmação.** Falso "fui atingido" frustra mais que atraso |
| **Observadores** | Só cosmético | Por `UnreliableRemoteEvent`, agrupado por frame |

- **✓** `UnreliableRemoteEvent` não garante entrega nem ordem. **✓** Mensagens acima de
  1000 bytes são descartadas. **✓** Os dois tipos de remote têm cerca de 500 pedidos
  por segundo por cliente, divididos entre os remotes do mesmo tipo.
- Mande ID do efeito e posição em pouco espaço, com número de sequência, e descarte
  mensagens velhas ou fora do alcance visual.
- **✓** Com Server Authority, a página de técnicas diz que a renderização precisa
  **desfazer** efeitos de eventos previstos que o servidor não confirmou.

## Hitboxes

Módulos de hitbox por raio ou shapecast existem com licença MIT, mas com pouca adoção.
Avalie antes de usar. Validação de golpe no servidor pertence ao design de combate.

## Fontes

[UnreliableRemoteEvent](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent),
[Remote events](https://create.roblox.com/docs/scripting/events/remote) e
[técnicas de Server Authority](https://create.roblox.com/docs/projects/server-authority/techniques).
