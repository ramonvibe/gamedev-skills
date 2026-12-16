---
name: game-controls
description: >-
  Projeta, ajusta e diagnostica controles de jogo: mapeamento de ações, botões
  contextuais, tap, hold, double tap, toggle e chords, latência do input até a tela,
  amostragem de eventos, fixed timestep, SOCD, input preso, troca de dispositivo e
  prompts, remapping e testes com jogadores. Use quando o controle parecer atrasado,
  pesado, impreciso ou "roubado", quando um botão falhar, disparar duas vezes ou ficar
  preso, quando os prompts piscarem ou ao desenhar o esquema de controles. Serve para
  Roblox e outras engines. Para sticks, mouse, toque, gyro ou aim assist, use também a
  especialização. Não use para física do personagem, câmera, juice, netcode completo
  nem acessibilidade do jogo inteiro.
---

# Controles de jogo

O jogador sente a **cadeia inteira**: dedo → dispositivo → amostragem → decisão do jogo
→ movimento → imagem. Uma pose rápida pode esconder um movimento que começa tarde, e um
número baixo de latência não salva uma primeira resposta invisível. Diagnostique por
etapa antes de mexer em valores.

## Limites e caminho rápido

- **Dispositivo:** sticks e gatilhos → `controles-gamepad`; mouse e teclado →
  `controles-mouse-teclado`; tela de toque → `controles-toque`; giroscópio →
  `controles-gyro`; ajuda de mira ou de alvo → `aim-assist`.
- **Fora daqui:** aceleração, pulo, coyote e buffer de movimento (`player-movement`);
  câmera (`camera-base`); feedback de impacto (`game-juice`).
- Não há limiar universal de latência nem janela validada para tap e hold. Os números
  abaixo são de estudos com tarefas específicas. Meça no seu jogo.
- Mudar latência, janelas, SOCD ou assistência muda o equilíbrio. Em PvP, a decisão é
  da pessoa; informe o efeito.

## Sensação → técnicas

| Sensação pedida | O que cria | O que quebra | Como testar |
|---|---|---|---|
| **Imediato** | Ação no press, primeiro movimento legível no mesmo frame, som e pose locais | Ação no release, tap/hold ambíguo, `wait`, remote no caminho crítico, fila de frames | Flash de debug × ação real; log press → primeira pose |
| **Preciso** | Resposta proporcional e reproduzível; mesma mão → mesmo resultado em qualquer FPS | Smoothing escondido, `dt` aplicado ao mouse, dead zones empilhadas, rampa longa | Replay do mesmo gesto a 30/60/120 fps; erro angular e overshoot |
| **Pesado, mas justo** | Peso no **resultado** (antecipação telegrafada, recuperação), com o input reconhecido cedo | Peso feito com latência ou input perdido | O jogador sabe dizer se o jogo ouviu o botão? |
| **Vulnerável (horror)** | Custo e limites na mecânica: munição, interação lenta, situação | Controle ruim e câmera atrasada como fonte do medo | Focus test: queixas de "controle duro" × "tenso" |
| **Fluido** | Botões contextuais estáveis, ações encadeáveis, buffer curto e visível | Contexto que troca no meio, prompt antigo, ação errada | Log de candidatos e alvo no prompt, no press e na execução |
| **Sob controle** | Nada acontece sem input; reset limpo em pausa e foco | Input preso, ação disparada ao voltar, assistência que puxa contra a mão | Matriz de interrupções (ver diagnóstico) |
| **Confortável** | Pouca repetição e poucos holds longos; remapping; opções | Mash constante, chord difícil, hold obrigatório longo | Sessão do tamanho real, com registro de desconforto |

Em *Dead Space*, a equipe começou limitando o movimento ao estilo de *Resident Evil 4*,
recebeu queixas em focus tests e aumentou giro e corrida. A atmosfera bastou para o medo.
**Vulnerabilidade pode ser meta; input ruim não é a única forma de criá-la.**

## Fluxo

1. **Ações primeiro.** Liste ações pelo sentido ("Atacar", não "botão X") e a matriz de
   simultaneidade: o que precisa acontecer ao mesmo tempo, com que urgência e
   frequência. Leia `references/mapeamento.md`.
2. **Escolha o padrão de cada ação** (press, tap/hold, double tap, toggle, chord) pelo
   custo de latência e de erro.
3. **Amostre sem perder nada.** Separe estado de transições, consuma cada transição uma
   vez e tenha um `reset_input(motivo)`. Leia `references/amostragem.md`.
4. **Meça a latência por etapa** e reduza na ordem indicada. Leia
   `references/latencia.md`.
5. **Ajuste por dispositivo** com a especialização correspondente.
6. **Diagnostique por sintoma** com `references/diagnostico.md`.
7. **Teste com jogadores** só depois de corrigir os erros objetivos.

## Regras centrais

- **Reconheça cedo, resolva depois.** Separe reconhecimento (o botão mudou), início da
  ação (o personagem respondeu) e resultado (dano confirmado). Som e pose podem vir já;
  o resultado pode esperar a simulação ou o servidor. Feedback não deve sugerir um
  sucesso que ainda não aconteceu.
- **Release e ambiguidade custam tempo.** Se tap e hold dividem um botão, o tap só é
  conhecido no release ou no fim da janela. Dê ao tap uma ação aditiva imediata ou use
  outro botão.
- **Todos os dispositivos funcionam ao mesmo tempo.** A troca de ícones é uma decisão
  separada, com hysteresis e ação intencional (clique ou botão).
- **Reset sem ação.** Perda de foco, pausa, morte, menu, desconexão e troca de contexto
  encerram holds como *cancelado*, sem disparar tap, tiro ou confirmação. Na volta,
  assuma o estado mantido sem criar novo press, ou espere neutro.
- **Remapping** é parte do esquema: detecte conflitos, separe por dispositivo, ofereça
  restaurar padrão e atualize os prompts.

## Plataforma

Em **Roblox**, leia `references/roblox.md` antes de escrever código: Input Action
System (IAS), contextos, thresholds e unidades de mouse e toque.

## Armadilhas

- **"Tudo parece atrasado."** Pode ser fila de frames, FPS baixo ou V-sync. Compare um
  flash de debug com a ação real antes de culpar o design.
- **"Só o ataque atrasa."** Tap/hold, ação no release ou animation lock. Feedback cedo
  não corrige movimento que começa tarde.
- **Botão some às vezes.** Press e release entre duas leituras do estado. Guarde
  transições com contador, não um boolean.
- **Ação dispara duas vezes.** Transição repetida em vários ticks ou duas APIs lendo o
  mesmo aparelho. Consuma uma vez.
- **Personagem anda sozinho após alt-tab.** O release se perdeu na perda de foco.
  Chame o reset.
- **Ícones piscam.** Ruído do stick troca o dispositivo. Aceite os dois; troque ícones
  só com ação intencional.

## Conclusão

- [ ] Cada ação tem padrão escolhido pelo custo de latência e de erro.
- [ ] Transições não se perdem nem duplicam a 30, 60 e 120 fps.
- [ ] Perda de foco, pausa, morte e troca de contexto não deixam input preso nem
      disparam ações.
- [ ] A latência foi medida por etapa ou listada como pendente.
- [ ] Prompts não piscam com dois dispositivos ligados.
- [ ] Os testes com jogadores foram feitos ou listados como pendentes.
