# Câmera no Roblox: base

Leia **só em projetos Roblox**. A pesquisa usa a documentação oficial de 25/11/2026, o
API dump 0.748 e anúncios do DevForum. As frases com **✓** foram conferidas de novo na
documentação ou no dump em 02/12/2026. **O ✓ vale só para a própria frase.** Nada aqui
foi executado no Studio.

**Sumário:** escolher a base · propriedades · ordem do frame · suavização · oclusão
padrão · mouse e ombro · streaming · VR · não confirmado · fontes

## Escolher a base

| Opção | Quando | Custo |
|---|---|---|
| **Custom padrão** | A câmera padrão atende, com poucos ajustes | Pouco controle sobre colisão, enquadramento e modos |
| **Custom + ajuste depois do update padrão** | Offset, shake ou pequenas mudanças | Depende de detalhes internos que podem mudar |
| **Scriptable** | Enquadramento próprio, lateral, top-down, fixa, lock-on forte | Você refaz toque, gamepad, preferências, oclusão e VR |
| **Fork do PlayerModule** | Precisa mudar o comportamento interno | Manutenção a cada atualização do Roblox |

- **✓ `CameraType`:** Fixed, Attach, Watch, Track, Follow, Custom, Scriptable e Orbital.
- A câmera Custom já traz toque, gamepad, preferências do jogador, oclusão e VR. Uma
  Scriptable precisa recriar isso.
- **✓ Em Scriptable, o Roblox não atualiza `Focus` sozinho.** Atualize `CFrame` e
  `Focus` a cada frame. **✓** `Focus` diz ao motor que área priorizar em iluminação e
  detalhes; luzes dinâmicas longe dele podem não aparecer.
- Para um fork novo, a pesquisa indica ativar `PlayerScriptsUseInputActionSystem` e
  desligar `CreateDefaultPlayerModule`. Evite funções internas como `GetControls()`. Não
  foi encontrada uma API pública para estender a câmera padrão.
- **✓ `Camera:Interpolate` está obsoleto.** Use TweenService em transições planejadas.

## Propriedades

- **✓ `FieldOfView` é vertical**, começa em **70°** e fica entre **1° e 120°**. **✓**
  `FieldOfViewMode` escolhe qual FOV continua igual quando a tela muda de tamanho. **✓**
  `DiagonalFieldOfView` e `MaxAxisFieldOfView` existem como alternativas.
- O FOV cobre a tela inteira, incluindo a área do notch. Confira HUD e mira em celulares.
- **✓ `NearPlaneZ` é só leitura**, varia por plataforma e fica entre −0,1 e −0,5 stud.
  Não dá para afastar o near plane para evitar paredes.
- **✓ `StarterPlayer`:** zoom mínimo 0,5 e máximo 400 studs; oclusão padrão **Zoom**;
  `CameraMode` Classic. **✓** Se o máximo for menor que o mínimo, ele sobe até o
  mínimo. O exemplo de zoom da documentação usa os valores invertidos, então não o
  copie.
- **✓ `Humanoid.CameraOffset`** é relativo ao **HumanoidRootPart**, não à câmera.
- **✓ `GetRenderCFrame()`** inclui o movimento da cabeça em VR. Use-o para saber de onde
  a imagem é desenhada.

## Ordem do frame

- **✓ `BindToRenderStep` roda no `PreRender`.** **✓** Prioridades: Input 100, Camera
  200, Character 300 e Last 2000. Uma câmera própria costuma usar Camera; ajustes
  depois da câmera padrão, Camera + 1.
- **Não acumule offsets.** A câmera padrão lê a orientação do frame anterior. Se um
  shake ficar no `CFrame`, ele volta para o cálculo seguinte. Remova o offset antes da
  próxima atualização ou aplique-o a partir de uma pose base guardada. Essa técnica vem
  da leitura de um espelho do código padrão e **pode mudar**.
- Mova a câmera **depois** do personagem, com a posição já interpolada. Teste FPS
  limitado e irregular.

## Suavização

- **✓ `TweenService:SmoothDamp`** simula uma mola crítica e aceita number, Vector2,
  Vector3 e CFrame. **✓** Guarde a velocidade devolvida e passe-a na próxima chamada sem
  alterá-la. **✓** `smoothTime` não garante chegar exatamente ao alvo; `maxSpeed` limita
  a velocidade; sem `dt`, ele usa o tempo do frame. **✓** Ele tem *Simulation Access*.
- **Reinicie a velocidade** em teleporte, troca de alvo e corte.
- Para uma exponencial, use `alpha = 1 - math.exp(-taxa * dt)`. **Um `Lerp` com alpha
  fixo por frame muda com o FPS.**
- `SmoothDamp` também supõe um alvo parado no passo. Com um alvo rápido, confira o
  atraso em FPS diferentes.

## Oclusão padrão

- **✓ `DevCameraOcclusionMode`** tem Zoom, que aproxima a câmera, e Invisicam, que deixa
  obstáculos transparentes. **✓** O modo vale para todos ao entrarem e não muda por
  jogador.
- Segundo a pesquisa, o guia usa limites diferentes de transparência: menos de 0,25 no
  Zoom e menos de 0,75 no Invisicam. Confira antes de montar a fase com isso.
- Segundo um espelho do código padrão, o Zoom usa o near plane e o FOV, respeita
  `CanCollide`, ignora água e exclui personagens de jogadores. A pesquisa não leu todo o
  algoritmo.
- **✓ `GetPartsObscuringTarget`** devolve partes em ordem qualquer e sem dados do
  impacto. Não serve sozinho para achar uma distância segura.
- **✓ `LocalTransparencyModifier`** vale só no cliente e multiplica a transparência. O
  controlador de transparência padrão escreve nele, então outro script pode disputar o
  mesmo valor.

## Mouse e ombro

- **✓ `DevEnableMouseLock`** decide se o jogador pode ligar o mouse lock com Shift. **✓**
  O jogador pode desligar essa opção nas configurações. O valor vem de
  `StarterPlayer.EnableMouseLockOption`.
- **✓ `UserInputService.MouseBehavior`** aceita Default, LockCenter e
  LockCurrentPosition. A pesquisa indica que a documentação recomenda essa propriedade,
  porque as APIs de Shift Lock caminham para a obsolescência.
- Segundo um espelho do código padrão, a sensibilidade de toque cai até 25% perto do
  pitch vertical.

## Streaming

- Frustum Streaming soma a área vista pela câmera ao streaming comum e pode aumentar o
  uso de memória e CPU. No modo automático, pode ligar com FOV estreito, movimento rápido
  ou câmera distante. É definido por jogador, no servidor.
- Para câmeras distantes, `AddReplicationFocus` e `RequestStreamAroundAsync` preparam a
  região. Use com moderação.
- **No cliente, raios e casts só encontram o que já foi carregado.** Uma colisão de
  câmera pode falhar em áreas ainda não carregadas.

## VR

- **✓ `HeadLocked`** começa ligado e junta o `CFrame` à cabeça do jogador. Mantenha-o
  ligado por conforto e latência.
- **✓ `VRTiltAndRollEnabled`** controla se a inclinação do `CFrame` vale em VR. A
  documentação recomenda manter o horizonte nivelado.
- Os scripts padrão têm vinheta, giro em passos e uma câmera fixa em terceira pessoa,
  escolhidos pelo jogador. **Uma câmera própria perde esses recursos.** Em VR, não use
  shake, roll ou FOV animado.

## Não confirmado

- Uma API pública e estável para estender a câmera padrão.
- O algoritmo completo da oclusão padrão, o número de casts e o custo atual.
- Os limites de transparência do Zoom e do Invisicam no guia atual. A página não abriu
  em 02/12/2026.
- Um FOV separado para braços em primeira pessoa.

## Fontes

- [Camera](https://create.roblox.com/docs/reference/engine/classes/Camera),
  [guia de câmera](https://create.roblox.com/docs/workspace/camera),
  [StarterPlayer](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer),
  [Player](https://create.roblox.com/docs/reference/engine/classes/Player),
  [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid) e
  [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart).
- [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService),
  [TweenService](https://create.roblox.com/docs/reference/engine/classes/TweenService) e
  [UserInputService](https://create.roblox.com/docs/reference/engine/classes/UserInputService).
- [Frustum Streaming](https://create.roblox.com/docs/workspace/streaming/frustum),
  [técnicas de streaming](https://create.roblox.com/docs/workspace/streaming/techniques) e
  [VR](https://create.roblox.com/docs/production/publishing/vr-guidelines).
- [Input Action System e PlayerModule](https://devforum.roblox.com/t/full-release-input-action-system-ias-newly-converted-player-scripts/4678416)
  e [espelho do código padrão](https://github.com/MaximumADHD/Roblox-Client-Tracker/tree/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule).
- [API dump 0.748](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json).
