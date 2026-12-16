---
name: controles-gamepad
description: >-
  Ajusta sticks e gatilhos de gamepad pela sensação: dead zones interna e externa,
  forma radial ou axial, curvas de resposta, diagonais, velocidade de giro da câmera
  em graus por segundo, aceleração, sensibilidade de mira e ADS, drift, calibração e
  retorno do stick ao soltar. Use quando o stick parecer duro, nervoso, lento, grudar
  nos eixos, não alcançar a velocidade máxima, virar sozinho ou mudar a direção ao
  soltar, ou ao criar as opções de controle. Use junto com game-controls. Serve para
  Roblox e outras engines. Não use para mouse, toque, gyro ou aim assist.
---

# Gamepad: sticks e gatilhos

Comece por **dead zone radial com rescale, dead zone externa e curva na magnitude**.
Nenhum valor fixo serve para todos os controles: centro, retorno e alcance variam
**entre unidades** (Microsoft, XInput). Antes de ajustar, descubra se o firmware, o
sistema, um remapper ou a engine já aplicaram parte do processamento.

## Limites e caminho rápido

- Ajuda de mira, fricção e magnetismo → `aim-assist`. Gyro do controle →
  `controles-gyro`. Mapeamento e latência → `game-controls`.
- Equações, curvas e testes estão em `references/sticks.md`.
- Mudar curva, aceleração ou velocidade muda o equilíbrio entre dispositivos em
  crossplay. Informe o efeito; a decisão é da pessoa.

## Sensação → técnicas

| Contexto e sensação | O que cria | O que quebra | Como testar |
|---|---|---|---|
| **Shooter: mira precisa** | Velocidade em °/s definida antes da curva; curva power ou blend que suaviza o centro; aceleração curta e separada; ADS com velocidade misturada em tempo real | Dead zone grande, rampa longa, curva trocada de uma vez ao entrar em ADS | Tracking, flick, reversão e 180° **sem** aim assist; erro angular e overshoot |
| **Shooter: giro rápido** | Faixa externa rápida (dual zone ou extra yaw na borda) | Quebra brusca de inclinação na curva; extra yaw com atraso longo | Tempo até 180° a partir do repouso |
| **Exploração 3ª pessoa: fluido** | Curva suave, velocidade moderada, inversão por eixo | Câmera que exige correção constante (em *Journey*, jogadores mexiam na câmera "muito e rápido") | Contar correções por minuto num percurso |
| **Twin-stick: mira responsiva** | Mira por direção com sensibilidade alta; modo preciso com sensibilidade bem menor; último ângulo válido ao soltar | Mira que pula ao soltar o stick (spring-back) | Gravar solturas rápidas em 8 direções |
| **Plataforma: direção confiável** | Radial com rescale; limite de módulo 1; defesa contra blowback só após soltar | Dead zone axial em 3D; personagem que vira ao parar | Parar de correr em várias direções e ver a orientação final |
| **Plataforma 3D de precisão** | Movimento em 8 direções e níveis em 45° (escolha de *Super Meat Boy 3D*) | Aplicar isso a exploração 3D livre | Pulo em diagonal × pulo alinhado |
| **Horror: peso sem frustração** | Peso no giro do personagem e na animação; input reconhecido na hora | Câmera lenta e dead zone grande como "tensão" (*Dead Space* aumentou o giro após focus tests) | Queixas de "duro" × "tenso" |
| **Corrida: controle fino** | Curva não linear opcional (a Microsoft cita cúbica em corrida); dead zone axial com rescale no volante | Curva por eixo em movimento 2D | Curvas suaves a velocidade constante |

## Fluxo

1. **Meça o valor bruto** de vários controles: repouso, várias solturas, círculos
   lentos nos dois sentidos.
2. **Uma dead zone por stick**, radial com rescale, com a menor zona interna que cubra
   o ruído e a externa no menor alcance confiável do perímetro.
3. **Velocidade máxima em °/s** (câmera) ou velocidade de movimento.
4. **Curva** na magnitude, depois da dead zone.
5. **Aceleração** em °/s², se houver.
6. **Assistência** por último, com `aim-assist`.

Mudar a ordem confunde defeito de hardware, velocidade e assistência.

## Regras centrais

- **Não empilhe dead zones.** Plataforma 0,24 com rescale + jogo 0,24 = o input só
  começa em **42,2%** do curso.
- **Curva na magnitude, não por eixo.** Expoente 2 por eixo muda (0,8; 0,4) de 26,6°
  para 14,0°.
- **Stick é velocidade:** `Δyaw = velocidade(t) × dt`, em °/s. "Sensibilidade 5" não
  diz nada sem °/s, curva, ADS e FOV.
- **Rampas em segundos e °/s²**, nunca por frame. Smoothing exponencial:
  `alpha = 1 - exp(-dt/tau)`.
- **Limite o vetor a 1** sem normalizar sempre: alguns controles informam até 1,26 na
  diagonal; normalizar sempre transforma leve inclinação em velocidade máxima.
- **Hysteresis só para ações digitais** feitas com stick (menus, gatilho como botão).
  Em movimento analógico ela cria salto.
- **Drift: corrija a fonte.** Ofereça calibração explícita e dead zone ajustável. Não
  autocalibre enquanto alguém pode estar segurando o stick.
- **Opções:** dead zone interna e externa, curva, sensibilidade por eixo, ADS separado,
  inversão por eixo, aceleração desligável. Mostre ao vivo.

## Plataforma

Em **Roblox**, leia `references/roblox.md`: o IAS já aplica dead zone e tem curva
própria para thumbsticks.

## Armadilhas

- **Stick salta ao sair do centro.** Radial sem rescale ou curva descontínua.
- **Pequenos movimentos não respondem.** Dead zones duplas ou curva forte demais.
- **Gruda nos eixos.** Dead zone axial ou snap em movimento 2D.
- **Não chega à velocidade máxima.** Dead zone externa abaixo do menor alcance.
- **Muda de direção ao soltar.** Spring-back: guarde o último ângulo válido acima de um
  limiar.
- **Câmera gira sozinha.** Drift, anti-dead zone do Steam Input ou remapper. Veja o
  valor bruto antes de aumentar a dead zone.
- **Curva boa, giro lento.** Velocidade máxima ou rampa, não a curva.

## Conclusão

- [ ] Há uma só dead zone por stick, radial com rescale, medida em vários controles.
- [ ] Curva contínua, crescente, com f(0)=0 e f(1)=1, aplicada à magnitude.
- [ ] Velocidades em °/s e rampas em segundos; giro igual a 30, 60 e 120 fps.
- [ ] Soltar o stick não muda a direção.
- [ ] Opções de dead zone, curva, sensibilidade e inversão existem ou foram recusadas
      pela pessoa.
