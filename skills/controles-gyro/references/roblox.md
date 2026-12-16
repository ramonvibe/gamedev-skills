# Gyro no Roblox

Leia **só em projetos Roblox**. Fontes: Creator Docs e API dump conferidos em
04/12/2026 (**✓**). **Nada aqui foi executado no Studio nem em aparelho.**

## O que existe

- **✓ `UserInputService.GyroscopeEnabled`** diz se o aparelho tem giroscópio (a doc
  cita a maioria dos celulares).
- **✓ `UserInputService:GetDeviceRotation()`** devolve um `InputObject` e um `CFrame`
  com a **rotação atual** do aparelho. **✓ `DeviceRotationChanged`** dispara quando o
  aparelho gira.
- **✓** `AccelerometerEnabled` existe para gravidade.
- A lista de `KeyCode` consultada **não tem input de giroscópio** para o IAS.
- **Gyro de gamepad não foi confirmado** em nenhuma página lida.

## O que muda em relação ao pipeline

O Roblox entrega **orientação**, não velocidade angular. Calcule a rotação entre duas
leituras:

```lua
-- Não executado. Rotação relativa entre leituras, convertida em yaw/pitch locais.
local UserInputService = game:GetService("UserInputService")
local anterior: CFrame? = nil

local function passoGyro(): (number, number)
	local _, atual = UserInputService:GetDeviceRotation()
	if anterior == nil then
		anterior = atual
		return 0, 0
	end
	local delta = (anterior :: CFrame):ToObjectSpace(atual) -- rotação desde a última leitura
	anterior = atual
	local rx, ry, _ = delta:ToEulerAnglesYXZ()
	return math.deg(ry), math.deg(rx) -- yaw, pitch em graus; confira sinais no aparelho
end
```

- Isso já é deslocamento: aplique a sensibilidade **sem `dt`**.
- Os eixos mudam com a orientação da tela (paisagem para a esquerda ou para a direita).
  Gire cada eixo isoladamente no aparelho antes de expor inversão.
- Calibração de bias não se aplica do mesmo jeito: se a orientação deriva parada,
  meça a deriva por segundo e subtraia, com opção de recalibrar.
- Na perda de foco (`WindowFocusReleased`) e ao voltar, zere `anterior`, para não
  aplicar de uma vez toda a rotação feita fora do jogo.
- Combine com o arrasto de câmera de `controles-toque`, somando os graus.

## Lacunas

- Taxa de amostragem, filtros e eixos por modelo de aparelho.
- Se `GetDeviceRotation` já vem fundida com acelerômetro (afeta a deriva).
- Disponibilidade no PC e no console.
