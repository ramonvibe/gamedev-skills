# Top-down e isométrica no Roblox

Leia **só em projetos Roblox**, junto com `references/roblox.md` da skill `camera-base`,
se existir. Fontes: Creator Docs, API dump e um espelho comunitário do código padrão do
PlayerModule (commit `bd07b7fa`, 01/12/2026), conferidos em 04/12/2026. **✓** marca
frases conferidas na documentação ou no dump; **[espelho]** marca leituras do código
interno, que pode mudar sem aviso. **Nada aqui foi executado no Studio.**

## Câmera

- **✓ A projeção ortográfica é beta do Studio, e jogos publicados ainda não podem
  usá-la.** Não há data de liberação.
- **✓** O tutorial oficial de isométrica soma o mesmo deslocamento nos três eixos, liga
  a função em `Enum.RenderPriority.Camera.Value + 1` e sugere **FOV 20** com mais
  distância para achatar a imagem.
- Para pitch e yaw fixos ou em passos de 90°, uma câmera `Scriptable` própria também
  serve.

## Movimento segue a câmera

- **[espelho]** O ControlModule padrão converte o input em direção de mundo pelo
  `CFrame` **atual** da câmera. Se a câmera muda, a direção muda junto.
- **[espelho]** O código está em transição: `ControlModule:Enable()` e `Disable()` avisam
  que serão removidos, e a alternativa citada no próprio aviso é
  `require("@rbx/PlayerModule").ControlModule.Enabled`. A troca depende de uma flag cujo
  valor não é público. **Confira a documentação atual antes de escolher como desligar o
  movimento padrão.**

Em top-down, isso é útil: o movimento diagonal na tela sai do yaw da câmera. Confira
depois de cada rotação.

## Cursor, oclusão e streaming

- **Clique para mover:** `Camera:ViewportPointToRay` + raycast.
- **Oclusão:** deixe tetos e paredes transparentes com `LocalTransparencyModifier`, por
  tags ou zonas, em vez de raios a cada frame. A colisão padrão da câmera não ajuda aqui.
- **Streaming:** com a câmera longe do personagem, use Frustum Streaming ou
  `RequestStreamAroundAsync`.

## Fontes

[Camera](https://create.roblox.com/docs/workspace/camera) e
[tutorial de câmera](https://create.roblox.com/docs/tutorials/use-case-tutorials/input-and-camera/control-the-users-camera).
