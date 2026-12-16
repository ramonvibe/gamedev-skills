# Juice no Roblox

Leia **só em projetos Roblox**. A pesquisa vai até 30/11/2026 e foi feita com a
documentação oficial de 25/11, o API dump 0.748 (17/11) e anúncios do DevForum. Itens
marcados com **✓** foram conferidos de novo na documentação ou no dump em 01/12/2026.
Antes de programar, confirme os recursos novos na documentação e no projeto.

**O código abaixo não foi executado no Studio.** Os números dele são exemplos para
testar, não recomendações do Roblox.

**Sumário:** antes de programar · onde executar · hit stop · shake · squash e poses ·
partículas e destaques · som · vibração · rede · conforto e regras · testes ·
não confirmado · fontes

## Antes de programar

Descubra no projeto:

- `Workspace.AuthorityMode`: **Automatic** ou **Server Authority (SA)**. O SA foi
  lançado em 09/07/2026 e é opcional. Ele depende da Next Generation Replication, que
  ainda está em beta. Simulações previstas pelo cliente podem **rodar de novo**.
- câmera padrão ou própria, e se outro script também altera a câmera;
- avatar R6 ou R15 e `AvatarJointUpgrade`;
- sistema de som: `Sound` ou os objetos novos, como `AudioPlayer`;
- dispositivos, opções de conforto, streaming e quem controla a física.

Não troque o modo de autoridade só por causa de um efeito. Isso afeta todo o jogo.

## Onde executar

| Trabalho | Onde |
|---|---|
| Som, partículas, flash e vibração | Cliente, fora da simulação |
| Efeito por cima da câmera padrão | `BindToRenderStep`: desfaça em `Camera - 1` e aplique em `Camera + 1` |
| Pose procedural fora do SA | `PreSimulation`, depois do Animator |
| Pose ou regra em SA | `BindToSimulation`, só com membros que tenham *Simulation Access* |
| Dano, posse, cooldown e recompensa | Servidor; em SA, calcule na simulação o que precisa ser previsto |

- `BindToRenderStep` recebe um **número**: use `Enum.RenderPriority.Camera.Value`.
  Input vale 100, Camera 200 e Character 300. A ordem entre prioridades iguais não é
  garantida.
- **✓ `BindToSimulation` usa 30 Hz por padrão.** Para movimento, escolha
  `Enum.StepFrequency.Hz60`. A prioridade padrão é 2000, e números menores rodam
  antes. O callback pode repetir na resimulação.
- Use `RunService:IsResimulating()` para evitar, por exemplo, sons duplicados. Mas uma
  correção pode criar um evento **novo e válido**. Combine isso com o ID do evento.
- Em SA, use `time()`, que acompanha o rollback, em vez de `os.clock()`. Guarde o
  estado que precisa voltar no tempo em atributos de instâncias previstas e altere-o
  só na simulação. Só os primeiros **64 atributos** de cada instância são replicados.
- A engine usa `dt`, e a taxa pode mudar. O cliente tem limite padrão de 60 FPS, e o
  Windows pode chegar a 240. Teste também abaixo de 60 FPS.

## Hit stop

Para um golpe comum, prefira uma pausa **só visual** no cliente. Nunca use
`task.wait()` para parar as regras, não ancore o personagem e não pause o servidor. Se
a pausa for uma regra, todos precisam seguir o mesmo estado autoritativo. Em SA, isso
acontece na simulação.

- `AnimationTrack:AdjustSpeed(0)` pausa a animação. `TimePosition` não replica. **✓ A
  propriedade `Speed` é somente leitura e não replica.** Isso não mostra se o efeito
  de `AdjustSpeed` aparece para outros jogadores. **Teste com dois clientes** ou use
  uma cópia visual local.
- **✓ `ParticleEmitter.TimeScale` vai de 0 a 1.** O valor 0 congela o emissor sem
  parar o resto do jogo.
- Marcadores de animação ajudam a sincronizar efeitos, mas **não devem decidir o dano**.

**Cliente, fora do SA. Não executado no Studio.** Esta versão usa sempre a pausa que
termina por último, então um golpe curto não encerra uma pausa maior:

```lua
--!strict
type Stop = { endsAt: number, speeds: { [AnimationTrack]: number } }
local MAX_STOP = 0.12 -- exemplo em segundos: ajuste no jogo
local active: { [Animator]: Stop } = {}

local function freeze(animator: Animator, stop: Stop)
	for _, track in animator:GetPlayingAnimationTracks() do
		if stop.speeds[track] == nil and track.Speed ~= 0 then
			stop.speeds[track] = track.Speed
			track:AdjustSpeed(0)
		end
	end
end

local function hitStop(animator: Animator, seconds: number)
	if not (seconds > 0) then -- também recusa NaN
		return
	end
	local endsAt = os.clock() + math.min(seconds, MAX_STOP)
	local current = active[animator]
	if current then
		current.endsAt = math.max(current.endsAt, endsAt)
		freeze(animator, current)
		return
	end

	local stop: Stop = { endsAt = endsAt, speeds = {} }
	active[animator] = stop
	freeze(animator, stop)
	task.spawn(function()
		while animator:IsDescendantOf(game) and os.clock() < stop.endsAt do
			task.wait()
		end
		active[animator] = nil
		for track, speed in stop.speeds do
			if track.IsPlaying and track.Speed == 0 then
				track:AdjustSpeed(speed)
			end
		end
	end)
end
```

- O fim depende do agendamento do frame, então a pausa pode durar um pouco mais.
- Vários golpes seguidos ainda podem renovar a pausa. Adicione um limite por janela.
- Se outro sistema mudar a velocidade para um valor diferente de 0 durante a pausa, o
  código mantém essa mudança. Se ele quiser deixar a animação em 0, precisa de um dono
  único. Isso também vale se uma animação nova começar durante a pausa.
- O corpo físico continua. Limite a distância até a pose e recupere em poucos frames.
- **✓ Em SA, `AnimationTrack:Play`, `Stop`, `AdjustSpeed` e `TimePosition` têm
  *Simulation Access*.** **✓** A página de técnicas de SA diz que o cliente pode tocar
  efeitos e sons de eventos previstos que o servidor nunca confirmou, e que a
  renderização precisa **desfazê-los**. Ela sugere guardar o estado na simulação e
  desenhar as mudanças em uma função de render.
- **Não use este código em SA.** Nele, guarde o estado previsto e busque as tracks de
  novo a cada passo. Há no máximo 8 tracks ativas por Animator. Não guarde
  `AnimationTrack` entre frames.

## Shake

No código interno analisado, a câmera padrão pode usar a pose do frame anterior. Se o
shake continuar nela, o ângulo pode **se afastar aos poucos da base**. O código abaixo
desfaz o efeito antes da câmera padrão e o aplica depois. Isso veio de um espelho da
comunidade, **não é um ponto de extensão oficial**. Teste de novo quando o PlayerModule
mudar. Se você controla a câmera, some o efeito direto na pose final.

**Cliente, câmera padrão. LocalScript em `StarterPlayerScripts`. Não executado no
Studio:**

```lua
--!strict
local GuiService = game:GetService("GuiService")
local RunService = game:GetService("RunService")
local VRService = game:GetService("VRService")

local shakeScale = 1 -- opção do jogo, de 0 a 1
local trauma = 0
local lastCamera: Camera? = nil
local base: CFrame? = nil
local written: CFrame? = nil

local function addTrauma(amount: number)
	local a = math.clamp(amount, 0, 1)
	trauma = 1 - (1 - trauma) * (1 - a)
end

RunService:BindToRenderStep("JuiceShakeRestore", Enum.RenderPriority.Camera.Value - 1, function()
	if lastCamera and base and written and lastCamera.CFrame:FuzzyEq(written, 1e-4) then
		lastCamera.CFrame = base -- só desfaz se ninguém mudou a câmera
	end
	lastCamera, base, written = nil, nil, nil
end)

RunService:BindToRenderStep("JuiceShakeApply", Enum.RenderPriority.Camera.Value + 1, function(dt: number)
	trauma = math.max(0, trauma - 1.8 * dt)
	local scale = if GuiService.ReducedMotionEnabled or VRService.VREnabled then 0 else shakeScale
	local camera = workspace.CurrentCamera
	if not camera or trauma == 0 or scale <= 0 then
		return
	end

	local t = os.clock() * 11.3
	local power = trauma * trauma * scale
	-- Coordenadas fracionárias: math.noise vale 0 quando todas são inteiras.
	local pitch = math.noise(17.31, t, 0.37) * math.rad(1.2) * power
	local yaw = math.noise(43.73, t, 0.71) * math.rad(1.2) * power
	lastCamera, base = camera, camera.CFrame
	camera.CFrame = camera.CFrame * CFrame.Angles(pitch, yaw, 0)
	written = camera.CFrame
end)
```

- Ligue `addTrauma` e `shakeScale` aos seus sistemas. O exemplo tem um só tipo de
  trauma; crie tetos separados se tiros e explosões disputarem o limite.
- **Use a pose sem shake para mirar**, em um módulo que guarde `base`. Se outro script
  alterar a câmera depois desse, junte tudo em um só sistema.
- Reduza a amplitude com zoom. O exemplo só gira a câmera, então não a move através da
  parede. Se somar deslocamento, confira a colisão da pose final.
- Teste um minuto de shake com a câmera parada e meça o desvio. Repita com mouse,
  toque, gamepad, troca de câmera, morte e uma câmera que segue o alvo.
- `TweenService` serve para curvas com início e fim definidos. Para alvos que mudam,
  use uma mola ou o `SmoothDamp` do serviço. Duas animações não devem controlar a mesma
  propriedade.

## Squash e poses

- `BasePart.Size` pode mudar colisão e massa. `Model:ScaleTo()` também muda juntas,
  forças, velocidades, emissores e distâncias de som. **Nenhum dos dois é um squash só
  visual.**
- Use um clone visual sem colisão, toque ou queries. Preserve a raiz, a hurtbox e os
  colliders. Não mude `HipHeight` para fazer o efeito.
- `Transform` é um `CFrame`: move e gira, mas **não achata**. Para achatar, use partes
  visuais, `SpecialMesh.Scale` quando compatível ou `EditableMesh`, depois de avaliar
  custo e permissões. Teste o `SpecialMesh` em cada tipo de avatar e malha. Mover bones
  só imita parte da deformação.
- A fase 2 do **Avatar Joint Upgrade** está sendo liberada desde 27/05/2026 e troca
  `Motor6D` por `AnimationConstraint` em R15. R6 não muda. Há uma opção temporária para
  não usar, e o Roblox pretende tornar a mudança obrigatória no fim de 2026. **Confira
  as juntas do projeto em vez de supor `Motor6D`.**
- Em `AnimationConstraint`, `Part0`, `Part1`, `C0` e `C1` são somente leitura. Não
  escreva nelas nem em `RigAttachment.CFrame`.
- Fora do SA, multiplique `Transform` em `PreSimulation`. Se
  `Animator.EvaluationThrottled` for verdadeiro, não some o efeito de novo sobre a pose
  anterior. `Bone.Transform` e `Motor6D.Transform` não replicam.

## Partículas e destaques

- **✓ `Emit()` usa 16 por padrão e `Rate` começa em 20.** O guia limita `Rate` a 400/s
  por emissor, ou **100/s no mobile**, e `Lifetime` a 20 s. Flipbooks vão até 30 FPS.
  No mobile, o limite de partículas na tela também é bem menor.
- `Emit` pede partículas, mas **não garante quantas cada aparelho mostra**. Não foi
  encontrada uma regra oficial sobre a redução de `Emit` em baixa qualidade. O trabalho
  anunciado em 05/11 sobre `Rate` não responde isso. Para sinais essenciais, use também
  uma forma simples, um `Beam` ou decal e som. Nunca ligue regras do jogo a partículas.
- Desligar um emissor mantém as partículas vivas; `Clear()` as remove. Em um teleporte,
  desligue e limpe o `Trail` para ele não ligar os dois lugares.
- **✓ Cada cliente mostra até 255 `Highlight`s.** Os extras são ignorados sem aviso, e
  **os desativados também contam**. Destrua os que não usa mais. O primeiro pode custar
  até 1 ms de GPU no mobile. Use-os em poucos alvos, não em cada projétil.
- Reutilize emissores e limite os bursts por região. Reduza primeiro tamanho,
  transparência sobreposta e duração. Teste a leitura no nível gráfico 1.

## Som

- O Roblox chama `Sound` de legado, mas isso **não significa obsoleto**. Use-o se
  atender ao projeto. Use `AudioPlayer`, `AudioEmitter`, `AudioListener` e `Wire` se
  precisar de rotas, agendamento ou uma cadeia de efeitos. Não toque o mesmo evento nos
  dois sistemas.
- `Sound.Volume` vai de 0 a 10 e começa em 0,5. `AudioPlayer.Volume` e
  `AudioFader.Volume` também vão até 10, mas começam em 1. Os padrões de distância são
  diferentes. **Ajuste a mixagem de novo ao trocar de sistema.**
- `AudioPlayer:Play(atTime)` usa `SoundService:GetMixerTime()`, em segundos. Esse
  relógio é **diferente em cada máquina** e não mede o atraso de Bluetooth, sistema ou
  alto-falante. Agende em cada cliente e ofereça calibração em jogos de ritmo.
- Use `ContentProvider:PreloadAsync()` para poucos sons importantes e confira se algum
  falhou. `SoundService:PlayLocalSound()` serve para cópias locais ocasionais.
- Som preso a um objeto 3D para se esse objeto sair pelo streaming.
- Reutilize sons e limite vozes por tipo. Não foi encontrado um limite geral de vozes.
  Mudar `PlaybackSpeed` altera tom e duração juntos.

## Vibração

- **✓ Use `HapticEffect`; `HapticService` está obsoleto.** Os tipos são `Custom`,
  `UIHover`, `UIClick` (padrão), `UINotification`, `GameplayExplosion` e
  `GameplayCollision`.
- O Roblox cita suporte em muitos iPhones, Pixels e Galaxys, além de controles Xbox,
  PlayStation e Quest Touch. Os motores variam. Os motores grandes esquerdo e direito
  do gamepad não funcionam no PC. Não foi encontrada uma forma de consultar o suporte.
- **✓ Em ondas `Custom`, o tempo é em milissegundos e a força vai de 0 a 1.** **✓**
  `GetWaveformKeys` só funciona com `Type = Custom`. A documentação não diz se
  `SetWaveformKeys` exige essa ordem; defina o tipo antes, por cautela. `Position` e
  `Radius` afetam os motores usados. O raio padrão é 3.
- `Ended` não dispara em efeitos com `Looped` nem depois de `Stop()`. **Não dependa dele
  para limpar.** Ao pausar, morrer, sair ou perder o foco, chame `Stop()`.

**Cliente. Não executado no Studio.** Imagem e som tocam **sempre**, com ou sem motor:

```lua
--!strict
local impactHaptic = Instance.new("HapticEffect")
impactHaptic.Type = Enum.HapticEffectType.Custom
impactHaptic:SetWaveformKeys({
	FloatCurveKey.new(0, 0.9, Enum.KeyInterpolationMode.Linear),
	FloatCurveKey.new(55, 0.35, Enum.KeyInterpolationMode.Linear),
	FloatCurveKey.new(110, 0, Enum.KeyInterpolationMode.Linear),
}) -- tempos em milissegundos
impactHaptic.Parent = workspace

local function playImpact(showImpact: () -> (), playSound: () -> (), hapticsEnabled: boolean)
	showImpact() -- use uma versão sem flash quando a opção pedir
	playSound()
	if hapticsEnabled then
		impactHaptic:Stop()
		impactHaptic:Play()
	end
end
```

Ofereça sua própria opção para desligar a vibração. A documentação antiga diz que o
`HapticService` seguia a preferência do jogador, mas não foi confirmado se o
`HapticEffect` faz o mesmo.

## Rede

1. No input aceito, mostre na hora o movimento, o *whoosh* e o recuo local.
2. No contato previsto, mostre no máximo um efeito **neutro e reversível**.
3. Depois da confirmação, mostre dano, hit marker definitivo, morte ou recompensa. Se
   for recusado, tire só a parte prevista, sem trancos.

- **✓ `RemoteEvent` e `UnreliableRemoteEvent` aceitam cerca de 500 pedidos por segundo
  por cliente.** O limite é **dividido entre todos os eventos do mesmo tipo**, não por
  instância.
- Use `RemoteEvent` para ataque, confirmação e morte. Use `UnreliableRemoteEvent` só
  para efeitos que possam se perder: ele não garante ordem nem entrega. **✓ Mensagens
  acima de 1.000 bytes são descartadas.**
- O servidor precisa validar tipo, NaN, permissão, estado, cooldown, alvo, distância e
  linha de visão. Limite os pedidos **antes** de repassar um efeito para outros
  clientes. As posições também podem vir do cliente que controla a física, então
  valide o movimento. Este guia **não traz validação de golpes nem compensação de
  latência**.
- Use o ID do ataque para juntar previsão e confirmação e para evitar efeitos
  repetidos. O cliente aceita cada ID uma vez e remove os pendentes após um tempo. Só
  isso não impede o **servidor** de processar um pedido repetido.
- Em SA, ponha os acertos importantes na simulação. Um funcionário informou que
  remotes ficam cerca de **40–50 ms** fora da linha do tempo sincronizada (09/07/2026).
  Não os use para ordenar estados simulados.
- Em SA, houve um relato de atraso no input com 100 ms ou mais de ping, que piorava com
  mais jogadores. O Roblox disse que estava investigando (29/07/2026), e não foi
  encontrada uma correção confirmada. **Teste com o servidor cheio** antes de escolher
  o modo para um jogo competitivo.

## Conforto e regras

- **✓ Use `GuiService.ReducedMotionEnabled`.** Ela é somente leitura e mostra se o
  jogador quer movimento reduzido **ou removido**. Comece com shake, roll, mudança de
  FOV e grandes transições em zero. Reaja a mudanças com
  `GetPropertyChangedSignal("ReducedMotionEnabled")`.
- Ofereça opções próprias para shake, flash, FOV e vibração. **Movimento reduzido não é
  proteção contra flashes.** Siga também `conforto.md`.
- Não mova a visão do jogador em VR para criar shake. Use som, objetos e vibração.
- O guia de consoles desaconselha vibração constante ou em excesso.
- Não foi encontrada uma regra específica sobre fotossensibilidade nos arquivos
  pesquisados dos Creator Docs. **Isso não quer dizer que flashes sejam permitidos ou
  seguros.** Os Community Standards e as regras de cada loja não foram lidos por
  inteiro. Confira-os, junto com a classificação de conteúdo, antes de publicar.

## Testes

| No Studio | Em aparelhos reais, com pessoas |
|---|---|
| Retorno da câmera e das animações, pausas sobrepostas, morte e respawn | Impacto, cansaço e conforto |
| 30, 60 e 120 FPS, quando possível, e níveis gráficos de 1 a 21 | GPU, calor e brilho |
| Dois ou mais clientes, recusas, repetições e rede ruim | Servidor publicado e cheio |
| Eventos, carregamento, streaming e volume do som | Bluetooth, alto-falantes e latência |
| Chamadas, parada e alternativas da vibração | Motores e intensidade |

- O **MicroProfiler** também funciona no cliente publicado. No celular, faça uma
  sessão de **10 a 15 minutos** para ver queda de desempenho por calor.
- O **Performance Simulator** simula nível gráfico e memória, **não a velocidade da CPU
  ou GPU**. O **Device Simulator** ajuda com layout e controles, mas não substitui um
  aparelho. Não foi confirmado se o **Controller Emulator** reproduz os motores de
  vibração, então não o use para aprová-los.
- O **Network Simulator** acrescenta problemas à conexão real. O perfil padrão já soma
  **8 ms em cada direção**: zere tudo para medir a base e clique em **Apply** ao mudar.
  As fontes discordam se ele ainda está em beta, então confira no Studio.
- Em SA, confira resimulações em uma rede instável e compare Hz30 e Hz60. Deve sobrar
  **um único** efeito, sem som preso ou animação parada. `Ctrl+Shift+F6` (`Cmd` no Mac)
  abre o visualizador. Servidor abaixo de **59 FPS** não está acompanhando a simulação.
- Para medir do input à tela, filme o botão e o monitor com uma câmera rápida. Ping e
  horários no Luau não medem esse caminho.
- Não peça a pessoas sensíveis que testem flashes.

## Não confirmado

- Se `AdjustSpeed` aparece para outros clientes em cada tipo de personagem.
- Quantas partículas de `Emit` aparecem em baixa qualidade e o limite total por cliente.
- Se `HapticEffect` segue a preferência de vibração e em quais modelos falha.
- Se `SpecialMesh` funciona como squash em todos os avatares e malhas.
- *Simulation Access* de cada API. Confira a página do membro antes de usá-lo em SA.
- Latência total de som e de input em cada aparelho.
- Mudanças das semanas de 23 e 30/11/2026: as notas semanais retornaram 404.

## Fontes

- **Execução e SA:** [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService), [RenderPriority](https://create.roblox.com/docs/reference/engine/enums/RenderPriority), [Server Authority](https://create.roblox.com/docs/projects/server-authority), [técnicas](https://create.roblox.com/docs/projects/server-authority/techniques), [lançamento e respostas da equipe](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993), [relato de atraso](https://devforum.roblox.com/t/server-authority-input-delay-scales-with-player-count-at-high-ping/4763481) e [limites de FPS](https://create.roblox.com/docs/performance-optimization/identify)
- **Animação e câmera:** [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack), [Animator](https://create.roblox.com/docs/reference/engine/classes/Animator), [AnimationConstraint](https://create.roblox.com/docs/reference/engine/classes/AnimationConstraint), [Avatar Joint Upgrade](https://devforum.roblox.com/t/avatar-joint-upgrade-aju-phase-2-rollout-updated-migration-recommendations/4656414), [TweenService](https://create.roblox.com/docs/reference/engine/classes/TweenService), [Model](https://create.roblox.com/docs/reference/engine/classes/Model), [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart) e [espelho da câmera padrão](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule/CameraModule/BaseCamera.lua) (comunidade)
- **Efeitos:** [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter), [guia de partículas](https://create.roblox.com/docs/effects/particle-emitters), [Trail](https://create.roblox.com/docs/reference/engine/classes/Trail), [Highlight](https://create.roblox.com/docs/reference/engine/classes/Highlight) e [mudanças de qualidade](https://devforum.roblox.com/t/increasing-the-minimum-draw-distance-to-500-studs-and-other-auto-quality-level-improvements/4977292)
- **Som e vibração:** [Sound](https://create.roblox.com/docs/reference/engine/classes/Sound), [áudio](https://create.roblox.com/docs/audio), [AudioPlayer](https://create.roblox.com/docs/reference/engine/classes/AudioPlayer), [SoundService](https://create.roblox.com/docs/reference/engine/classes/SoundService), [ContentProvider](https://create.roblox.com/docs/reference/engine/classes/ContentProvider), [streaming](https://create.roblox.com/docs/workspace/streaming/techniques), [HapticEffect](https://create.roblox.com/docs/reference/engine/classes/HapticEffect) e [HapticService](https://create.roblox.com/docs/reference/engine/classes/HapticService)
- **Rede:** [RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent), [UnreliableRemoteEvent](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent) e [limite entre cliente e servidor](https://create.roblox.com/docs/scripting/security/client-server-boundary)
- **Conforto, regras e testes:** [GuiService](https://create.roblox.com/docs/reference/engine/classes/GuiService), [acessibilidade](https://create.roblox.com/docs/production/publishing/accessibility), [consoles](https://create.roblox.com/docs/production/publishing/console-guidelines), [classificação](https://create.roblox.com/docs/production/promotion/content-ratings), [Community Standards](https://about.roblox.com/community-standards) (não lido por inteiro), [testes em aparelhos](https://create.roblox.com/docs/performance-optimization/test-on-hardware), [Network Simulator](https://create.roblox.com/docs/studio/network-simulator), [Controller Emulator](https://create.roblox.com/docs/studio/controller-emulator), [Device Simulator](https://devforum.roblox.com/t/full-release-new-device-simulator-toolbar-and-network-simulator/4861695) e [Performance Simulator](https://devforum.roblox.com/t/test-graphics-and-memory-on-lower-end-devices-with-the-performance-simulator/4979313)
