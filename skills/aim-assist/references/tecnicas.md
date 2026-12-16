# Técnicas de aim assist

Use ao implementar, nomear ou testar uma ajuda de mira ou de alvo.

**Sumário:** termos · seis efeitos · escolha de alvo · execução segura · quando
prejudica · por dispositivo · testes · lacunas

## Termos (variam entre fontes)

- **Desvio do tiro** (*bullet magnetism*, "auto-aim"): muda a trajetória do projétil
  para o alvo.
- **Sticky targets / fricção:** reduz o ganho da mira perto do alvo.
- **Aim dragging / arrasto:** a mira acompanha o alvo em movimento.
- Na comunidade de *Halo*, "magnetism" às vezes é desvio do tiro e às vezes fricção
  (wiki). **Descreva o efeito; não confie no nome.**
- Uma taxonomia acadêmica (Liu, Xu e Claypool) nota que a força pode acompanhar a
  latência.

## Seis efeitos

| Efeito | Altera | Melhor uso | Dano típico |
|---|---|---|---|
| Aquisição | Qual alvo é escolhido | Melee, interação | Alvo errado |
| Aceitação ampliada | Distância ou janela, sem mover nada | Interagir, agarrar | Funciona longe demais |
| Snap | Posição ou orientação num passo | Encaixe pequeno, em contato | Teleporte, câmera brusca |
| Atração / warping | Trajetória ao longo do tempo | Lunge de melee | Roubo de controle, alcance extra |
| Fricção | Sensibilidade perto do alvo | Stick, toque | Mira presa ao cruzar outro alvo |
| Desvio do tiro | Direção do projétil | Compensar mira imprecisa | Resultado inexplicável, injusto em PvP |

Separe os seis também na telemetria.

## Escolha de alvo

1. **Elimine inválidos:** bloqueados, inalcançáveis, perigosos, fora da tela,
   contrários ao input, fora do alcance.
2. **Pontue:** distância normalizada, ângulo até a **intenção** (input, velocidade ou
   câmera, conforme a ação), tempo até o contato, continuidade, prioridade de gameplay.
3. **Hysteresis:** troque só se o novo superar o atual por uma margem, mas deixe um
   input forte em outra direção quebrar a escolha.
4. **Ambiguidade:** melhor e segundo próximos e em lados opostos → ajude menos.

## Execução segura

- Verifique o **caminho varrido** e o espaço de chegada, além da linha de visão.
- Limite posição, ângulo, velocidade, aceleração e duração. Converta limites por
  segundo em limites por tick.
- Reduza a força quando o jogador resiste. Cancele se o alvo morrer, teleportar,
  ficar bloqueado ou sair do limite.
- Melee: `alcance do movimento + alcance da hitbox` entra no balanceamento; pare na
  distância de contato.
- Rede: alvo e tick reconhecidos pela autoridade; valide distância, oclusão e tempo;
  não aceite posição corrigida do cliente sem validar.
- Fricção: aplique depois da curva e da velocidade, como multiplicador de ganho perto
  do alvo; volte ao ganho normal de forma contínua, sem degrau.

## Quando prejudica

Grupos densos, aliados entre inimigos, perigos junto ao alvo, PvP, escolha tática de
alvo, câmera brusca, jogos cujo desafio é mirar, jogadores tentando recuar. Reduza ou
desligue por contexto.

## Por dispositivo

| Dispositivo | Situação | Ajuste |
|---|---|---|
| Gamepad | Thumbstick levou cerca do dobro do tempo do mouse na mesma seleção com o mesmo atraso | Fricção e arrasto moderados |
| Toque | Mira e tracking difíceis em shooters mobile; artigos de UX citam auto-shoot, aim assist e auto-crouch para reduzir carga | Ajuda mais forte e auto-fire opcional |
| Gyro | Especialista prefere sem ajuda | Se usar, não puxar contra a mão |
| Mouse | Base mais precisa | Em geral sem ajuda |

Em PvP, a ajuda por dispositivo deve ser transparente e registrada.

## Testes

- Compare sem ajuda, só aquisição, só movimento e tudo.
- Alvos fixos, móveis, sobrepostos, atrás de paredes, pequenos, distantes, junto de
  perigos e trocando de prioridade.
- Input neutro, a favor e contra.
- Meça acerto, erro de seleção, rotação ou deslocamento acrescentados, tempo de
  controle perdido, cancelamentos e ações contrárias ao input.
- Pergunte: percebeu a ajuda? Foi justa? Conseguiu escolher outro alvo?
- Teste no level real, não só no estande de tiro.

## Lacunas

- Sem magnitudes primárias de cone, força ou duração em jogos lançados.
- O estudo da CHI 2014 só foi visto em resumo.
- A palestra de Weihs (GDC 2013) sobre aim assist exige login e não foi usada.
