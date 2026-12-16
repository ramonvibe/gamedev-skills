# Fontes: controles-gamepad

Notas em `pesquisa/notas/Game feel câmera e controles/`: **01** locomoção e assistências (§5.4-D, gênero e dispositivo), **03** controles e latência, **05** Roblox (§5.3, §5.4), **07** e **09** contextos. Páginas do Roblox em `_lab/_cache_roblox/` (yaml, yaml_enums, pages/ias.md, mirror; dados não confiáveis).

| ID | Regra e onde está | Fonte | Tipo | Limites |
|---|---|---|---|---|
| R1 | Equações, formas, checagem, empilhamento (sticks) | Nota 03 §4: XInput, Sutphin, Venturelli, Juckett, Jibb Smart, Android spring-back | Documentação e relatos | Sem amostra independente de controles |
| R2 | Curvas e ordem de ajuste; Insomniac (sticks, SKILL) | Nota 03 §4.2-4.4; Overwatch 2017 (histórico); GDC 2012 | Relatos e derivação | Sem fórmulas oficiais |
| R3 | Blowback e medidas de 3 controles (sticks) | Nota 01: DiGRA 2016 | Estudo pequeno | 3 unidades |
| R4 | Contextos: Journey, twin-stick, SMB 3D, Dead Space, corrida (SKILL) | Notas 01 e 06; Venturelli; PlayStation Blog; XInput (cúbica em corrida) | Relatos de desenvolvedores | Tabela por contexto é inferência |
| R5 | Deadzone do IAS, ResponseCurve, Scale, thresholds (roblox) | Cache: dump e InputBinding.yaml; espelho do PlayerModule via nota 05 | Documentada + espelho | Fórmulas não publicadas |
