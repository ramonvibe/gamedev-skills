# Fontes: controles-gyro

Notas em `pesquisa/notas/Game feel câmera e controles/`: **01** locomoção e assistências (§5.4-D, gênero e dispositivo), **03** controles e latência, **05** Roblox (§5.3, §5.4), **07** e **09** contextos. Páginas do Roblox em `_lab/_cache_roblox/` (yaml, yaml_enums, pages/ias.md, mirror; dados não confiáveis).

| ID | Regra e onde está | Fonte | Tipo | Limites |
|---|---|---|---|---|
| R1 | Modelo, calibração, ratcheting, espaços, filtros, flick stick (SKILL) | Nota 03 §6: GyroWiki e Jibb Smart | Especialista único | Sem comparação independente |
| R2 | Derivações: deriva por bias, tau, arccos(1/k) (SKILL) | Nota 03 §6, inferências | Derivação | — |
| R3 | GyroscopeEnabled, GetDeviceRotation, DeviceRotationChanged, AccelerometerEnabled (roblox) | Cache: UserInputService.yaml, dump; KeyCode.yaml sem gyro | Documentada | Rotação, não velocidade; gyro de gamepad não confirmado |
