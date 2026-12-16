# Traversal no Roblox

Leia **só em projetos Roblox**. Fontes: nota 09 da pesquisa e Creator Docs conferidos em
02 e 04/12/2026. **✓** marca frases conferidas de novo; o ✓ vale só para a própria
frase. **Nada aqui foi executado no Studio.** Pulo, estados e Server Authority estão em
`player-movement`.

## Escalada nativa

- **✓** Humanoids sobem escadas de Parts ou de `TrussPart` a **70% da `WalkSpeed`**.
  Ajuste a velocidade de subida pela `WalkSpeed`.
- **✓** O evento `Climbing` nem sempre dispara com velocidade 0 quando a escalada para.
- **✓ `TrussPart`** precisa ter `2×2×n` studs, com `n` par até 512, e **não aceita Decal
  nem Texture**. Para uma escada com visual próprio, a documentação sugere uma TrussPart
  invisível junto da arte.
- Para desligar a escalada nativa, use `SetStateEnabled` no estado `Climbing` no cliente
  dono. Esse método não replica.

## Habilidades próprias

Não há fonte oficial nem módulo confiável de wall run, mantle ou slide. O que segue é
inferência:

- **Wall run:** detecte a parede com um raio lateral durante a queda livre. Aplique
  `LinearVelocity` no plano da parede, reduza a gravidade com uma `VectorForce` parcial e
  limite o tempo. Saia com um impulso para fora da parede.
- **Mantle:** um raio à frente na altura do peito e outro de cima para baixo acham a
  borda. Tire o controle, leve o HumanoidRootPart ao topo com `AlignPosition` ou tween e
  toque a animação. Desligue `Climbing` para não haver conflito.
- **Slide:** reduza o collider ou `HipHeight` e aplique uma `LinearVelocity` que diminui.
- **✓** `LinearVelocity` tem os modos Line, Plane e Vector. Remova constraints
  temporárias ao terminar a habilidade.

## Impulsos e rede

- **✓ `ApplyImpulse`:** se a peça é do servidor, só funciona chamado do servidor. Se o
  cliente é dono por posse automática, pode vir de qualquer lado. O personagem costuma
  ser do próprio jogador.
- O cliente dono da física pode falsificar posição. **Valide distância e tempo no
  servidor.**
- A Character Controller Library (CCL) tem sensores de escalada e água e aceita
  habilidades próprias. **✓** A página da CCL mostra aviso de beta. Trate tudo da CCL
  como beta até confirmar.

## Natação

- A natação nativa depende de água de Terrain. Água feita de Parts precisa de natação
  própria, com empuxo e troca de estado por zona.

## Fontes

[Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid),
[TrussPart](https://create.roblox.com/docs/reference/engine/classes/TrussPart),
[BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart),
[LinearVelocity](https://create.roblox.com/docs/reference/engine/classes/LinearVelocity)
e [CCL](https://create.roblox.com/docs/characters/character-controller-library).
