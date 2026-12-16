# Mapeamento de ações

Use ao distribuir ações em botões, criar botões contextuais ou escolher entre press,
tap/hold, double tap, toggle, chord e sequência.

**Sumário:** método · critérios · contexto previsível · custo de latência dos padrões ·
tap/hold com timestamps · toggle ou hold · remapping · diferenças entre dispositivos

Não há fórmula validada nem janelas universais de tap, hold ou chord para jogos. O
método abaixo é síntese de guias de plataforma e de relatos de desenvolvedores.

## Método

1. Liste **ações**, não botões. Para cada uma: usos por minuto, prazo, duração,
   precisão, custo do acionamento errado e se dá para desfazer.
2. Monte a **matriz de simultaneidade**: *precisa junto*, *útil junto*, *nunca junto*.
   Ações que precisam coexistir não podem disputar o mesmo dedo. No gamepad, face
   buttons e stick direito usam o mesmo polegar; shoulders e gatilhos continuam
   acessíveis com os dois sticks em uso (Teather e colegas, 2017).
3. Reserve os inputs alcançáveis **sem soltar a mira ou o movimento** para ações
   simultâneas e urgentes. Só depois otimize frequência e convenção. Em dual-stick
   shooters, um desenvolvedor prefere até 2 ações nos gatilhos e trata 3-4 como máximo
   (heurística do gênero, não limite humano).
4. Afaste ações destrutivas ou irreversíveis das urgentes e frequentes.
5. Teste a **combinação mais difícil** do jogo (a pior luta, a manobra mais densa), com
   grips, mãos e layouts de teclado diferentes.

## Critérios

| Critério | Pergunta | Quando deixa de funcionar |
|---|---|---|
| Simultaneidade | O que o dedo precisa continuar fazendo? | Ações realmente exclusivas |
| Urgência | O que acontece se a ação atrasar? | Jogo sem pressão de tempo |
| Frequência | Quantas vezes por minuto? | Só frequência enterra ações raras e críticas (parry, freio) |
| Percurso | Qual dedo sai de onde e volta para onde? | Mãos e grips variam; a volta também custa |
| Convenção | O público já aprendeu isso? | Iniciantes ou gênero novo. WASD é aprendido, não natural |
| Custo de erro | Dá para desfazer? | Confirmar uma ação urgente cria atraso |

Convenções de plataforma (Apple HIG): no teclado, comandos de uma tecla, ação principal
no Space, comandos importantes perto de WASD e bindings customizáveis. Na UI com
controle, A ativa, B volta, shoulders trocam de seção e Menu pausa. O Android sugere
duas camadas (face buttons + um bumper para a segunda) e menus radiais **só com o jogo
pausado ou lento**; um radial passa a exigir precisão angular acima de cerca de 8
opções.

## Contexto previsível

- Um botão pode ter dois comandos só quando o jogador **nunca** precisaria dos dois ao
  mesmo tempo. Atacar e abrir porta perto de uma porta, ou Interagir e Recarregar, são
  conflitos clássicos. Saídas: botões separados, modifier ou opção de prioridade.
- Filtre candidatos válidos, aplique prioridade explícita e use **hysteresis**: troque
  de alvo só se o novo superar o atual por uma margem. Sem isso, o prompt alterna entre
  a decisão e o press.
- **Capture a intenção no press**, com o alvo mostrado naquele momento, e revalide
  antes de aplicar. Se o alvo sumiu, falhe com feedback em vez de executar outra coisa.
- **Dono do input:** UI modal → contexto ativo → gameplay. Quem consome o press também
  controla o hold e o release. Senão, fechar o menu dispara a ação do jogo no release.
- **Modos** precisam de indicador visível, saída previsível e regra para botões já
  pressionados na troca: assumir o estado mantido (bom para movimento) ou exigir novo
  press (mais seguro para ações destrutivas).
- Dash por double tap na direção dispara sem querer em quem desvia de um lado para o
  outro. Prefira botão próprio.

## Custo de latência dos padrões

| Padrão | Custo se os significados forem exclusivos | Como reduzir |
|---|---|---|
| Press imediato | Nenhum | Padrão para ações urgentes |
| Tap ou hold | Tap só confirma no **release**; hold, no limiar | Começar a ação comum no press e evoluir para hold |
| Single ou double tap | Single espera a **janela do double** | Single imediato e segundo tap **aditivo**; ou botão separado |
| Hold para confirmar | O próprio limiar | Progresso imediato e cancelável |
| Toggle | Desligar exige outro press | Estado visível e regras de saída |
| Chord | Se os botões também têm ação isolada, espera a janela | Modifier sem ação própria |
| Sequência | Espera se um comando curto for prefixo de outro | Comandos sem prefixo comum |

Evidência do custo da ambiguidade: navegadores móveis esperavam cerca de 300-350 ms após
o toque para descartar um double tap, até o Chrome 32 (2014) e o iOS 9.3 (2016)
removerem a espera em páginas otimizadas. É história da web, não valor de jogo.

**A janela não é só atraso.** Encurtá-la transforma tentativas lentas em dois taps.
Escolha a partir da distribuição real de durações do público, por dispositivo, e meça
as duas taxas de erro: ação errada e ação perdida.

## Tap/hold com timestamps

Use o tempo do **evento**, não a hora em que o frame o processa. Um engasgo pode fazer
um tap parecer hold.

```text
# tap e hold exclusivos; t vem do evento
no press:    inicio = t; estado = PENDENTE
no avanço T: se PENDENTE e T - inicio >= limiar: emitir HOLD_INICIO; estado = HOLD
no release:  se PENDENTE:
               se (t - inicio) < limiar: emitir TAP
               senão: emitir HOLD_INICIO e HOLD_FIM   # preserva as duas bordas
             senão, se HOLD: emitir HOLD_FIM
             estado = OCIOSO
no cancel:   se HOLD: emitir HOLD_CANCELADO           # nunca TAP
             estado = OCIOSO
```

## Toggle ou hold

Hold mostra o estado no próprio corpo e termina ao soltar, mas ocupa o dedo. Toggle
libera o dedo, mas exige memória e feedback. Ofereça os dois, com regras explícitas
para pausa, morte, troca de arma e perda de foco.

## Remapping

- Associe bindings a **ações e contextos**. Detecte conflitos por contexto, proteja uma
  rota de recuperação (restaurar padrões) e atualize prompts e tutoriais.
- Remapear não remove exigências de velocidade, chord ou duração. A XAG 107 recomenda
  remapping de todos os controles no jogo, inclusive entre analógico e digital, além de
  toggles, auto-hold e alternativas a taps rápidos. Taps rápidos **e** holds longos
  podem ser barreiras: trocar um pelo outro não resolve.
- Mostre o rótulo do **layout** do jogador: posição física da tecla e letra impressa
  são coisas diferentes.

## Diferenças entre dispositivos

- Não reaproveite física de swipe ou momentum de toque no stick: a câmera acelera sem
  controle e desliza depois de soltar (Android). No stick, velocidade proporcional ao
  eixo e parada ao soltar.
- No toque, **redesenhe** mecânicas de vários botões: combine funções, ponha andar e
  correr na inclinação do mesmo stick, use ícones da ação em vez de A/X/R1 e esconda
  controles indisponíveis (Apple HIG). Detalhes em `controles-toque`.
