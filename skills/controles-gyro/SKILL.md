---
name: controles-gyro
description: >-
  Implementa e ajusta mira e câmera por giroscópio, em controle ou celular:
  calibração do bias, espaços local, world e player, integração por tempo real,
  ratcheting para reposicionar, smoothing e tightening contra tremor, aceleração,
  flick stick e soma com o stick ou o toque. Use quando o gyro deriva parado, ignora
  movimento lento, treme, depende de como se segura o aparelho ou briga com o stick,
  ou ao oferecer gyro como opção de mira. Use junto com game-controls. Serve para
  Roblox e outras engines. Não use para sticks, mouse, toque ou aim assist.
---

# Gyro

Gyro funciona melhor como um **mouse de velocidade angular**: calibre o bias, converta
os eixos no espaço certo, integre com o tempo real da amostra e **some** ao stick ou ao
toque. Quase toda a orientação publicada vem de um especialista (Jibb Smart, GyroWiki),
que também desenvolve essas ferramentas; não há comparação independente. Trate os
valores como exemplos e teste.

## Limites e caminho rápido

- Sticks → `controles-gamepad`; arrasto de câmera → `controles-toque`; ajuda de mira →
  `aim-assist`; mapeamento e reset → `game-controls`.
- Gyro sempre como **opção**, com controle alternativo completo.

## Sensação → técnicas

| Contexto e sensação | O que cria | O que quebra | Como testar |
|---|---|---|---|
| **Shooter: microajuste preciso** | Stick para giros grandes e gyro para corrigir, somados em graus; escala ajustável de 0 a pelo menos 10 em passos de 0,1 | Gyro desligado quando o stick se move (impede a soma) sem o jogador escolher | Tracking lento e flick com os dois ligados |
| **Mira natural: "apontar"** | Escala 1:1 (girar o controle gira a câmera no mesmo ângulo) como referência; sem filtro obrigatório | Smoothing longo que faz a mira "arrastar" | Apontar para alvos fixos e medir atraso percebido |
| **Postura livre: confiável deitado ou de lado** | Espaço player (controle separado) ou local (handheld), escolhido por teste | World space com erro de gravidade e jogador reclinado | Testar em pé, sentado, deitado e com a tela girada |
| **Controle sob o jogador: reposicionar sem perder a mira** | Ratcheting (botão que desliga o gyro **no press**), como levantar o mouse | Recentralizar a câmera ao religar; desligar no release | Reposicionar no meio do tracking |
| **Parado = parado** | Calibração com o aparelho apoiado, validada e refazível | Autocalibração que confunde mira lenta com repouso | Aparelho parado por 1 min; depois giro lento constante |

## Pipeline

```text
para cada amostra (t, omega_bruto):         # °/s; converta rad/s com 180/π
  dt = t - t_anterior                        # tempo do sensor, validado
  omega = omega_bruto - bias
  atualizar gravidade se o espaço precisar
  omega2 = converter para local, world ou player
  omega2 = smoothing_opcional(omega2, dt)    # só a parte lenta
  omega2 = tightening_opcional(omega2)
  se gyro_ativo: angulo_gyro += omega2 * sensibilidade * dt

no frame:
  angulo_total = angulo_gyro + angulo_stick + angulo_mouse_ou_toque
  aplicar uma vez; zerar o que foi consumido
```

## Regras centrais

- **Bias:** média de amostras com o aparelho **parado**, subtraída. 0,1°/s de bias com
  sensibilidade 4 deriva 24° por minuto. Permita recalibrar a qualquer momento.
- **Tempo da amostra:** trate primeira amostra, duplicatas, lacunas e retorno do sleep.
  Um `dt` enorme na volta vira a câmera; não invente rotação com a última velocidade.
- **Eixos:** gire cada eixo isoladamente e depois vire a tela. Ofereça inversão por
  eixo e roll no lugar de yaw.
- **Espaços:** local (simples, recomendado pelo autor para handhelds), world (preso à
  gravidade; erro de 10° na gravidade ≈ 17% de erro), player (pitch local e yaw por
  yaw+roll segundo a gravidade; o autor, criador do método, recomenda para controles
  separados). Escolha por postura e teste.
- **Smoothing atrasa; tightening reduz amplitude.** Smoothing em camadas: só abaixo de
  um limiar de velocidade, continuando a esvaziar o buffer com zero. Tightening: se
  `|ω| < T`, saída `ω·|ω|/T`. Os 5°/s do autor são de um caso 2D. Ordem: calibração →
  smoothing → tightening → aceleração e sensibilidade.
- **Filtros em tempo, não em frames.** "2% por frame" de correção de gravidade vira
  `tau` ≈ 0,83 s a 60 Hz e ≈ 0,20 s a 250 Hz. Use `alpha = 1 - exp(-dt/tau)`.
- **Ratchet:** desligue no press; ao religar, zere o tempo acumulado e não use o
  ângulo absoluto desde a pausa.
- **Reset:** pausa, recentralização, troca de orientação e perda de foco limpam
  velocidades, buffers e tempo do sensor, sem apagar uma calibração válida.
- **Aim assist com gyro:** o autor prefere não combinar (opinião). Se combinar, teste se
  a ajuda puxa contra a mão; reduza ou ofereça desligar.
- **Flick stick** (opção avançada): acima de ~0,9 de inclinação, o ângulo do stick vira
  a câmera para aquela direção em ~0,1 s; girar o stick inclinado gira a câmera
  diretamente. Some ao gyro. Valores do autor.

## Plataforma

Em **Roblox**, leia `references/roblox.md`: o celular expõe orientação, não velocidade
angular, e o gyro de gamepad não está confirmado.

## Armadilhas

- **Deriva parado.** Bias ruim ou calibração em movimento. Se só world/player deriva,
  investigue a gravidade.
- **Ignora movimento lento.** Autocalibração, tightening ou limiar alto.
- **Fica diagonal.** Eixos ou sinais trocados, rotação da tela, espaço errado.
- **Salta ao religar.** Ângulo absoluto ou `dt` acumulado desde a pausa.
- **Treme no zoom.** Escala final alta amplia o tremor: ajuste o filtro em ângulo do
  controle e confira a amplificação com o zoom.

## Conclusão

- [ ] Bias calibrado parado, validado e refazível.
- [ ] Integração por tempo real da amostra, com lacunas tratadas.
- [ ] Gyro somado em graus ao stick ou toque.
- [ ] Ratchet no press, sem salto ao religar.
- [ ] Espaço, filtros, inversão e escala ajustáveis; gyro desligável.
- [ ] Testado em posturas e orientações diferentes.
