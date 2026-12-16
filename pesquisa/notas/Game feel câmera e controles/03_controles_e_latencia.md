# Controles: mapeamento, responsividade, latência, zonas mortas, mouse, gyro e toque (subtópico 5.3)

Notas de pesquisa de 2026-12-01, independentes de engine. Netcode e acessibilidade só entram quando mudam a sensação do controle local.

**Etiquetas.** Cada afirmação citada leva duas informações: o tipo da fonte e como foi acessada.
- **[P]**: fonte primária (documentação oficial, estudo ou desenvolvedor). Li diretamente o trecho relevante, não necessariamente o documento inteiro.
- **[P-abs]**: primária, mas só li o abstract ou a página do trabalho.
- **[WF]**: página aberta por uma ferramenta que devolve um resumo automático. É paráfrase e pode conter erro: confira antes de citar ao pé da letra.
- **[S]**: só vi o resumo do resultado de busca, **sem abrir a página**. Use como pista.
- **[Sec]**: fonte secundária. **[Op]**: opinião ou experiência de praticante, mesmo quando a fonte é a própria pessoa. **[vendor]**: o fabricante tem interesse comercial no resultado.
- Tudo em "Inferences" é **inferência ou derivação minha**, salvo indicação. Fórmulas sem link também são derivações. Números chamados de "exemplo" não são padrões.

**Como usar valores.** Todo número deve vir com unidade, escala, frame rate, dispositivo e tarefa. Nenhum valor abaixo é universal.

---

## 1. Mapeamento: como distribuir ações, resolver contexto e escolher entre tap, hold, toggle e chord?

### Takeaway
Mapear é resolver um problema de **simultaneidade e custo de erro**. Primeiro descubra quais ações precisam ocorrer juntas e qual dedo está livre; depois use frequência, urgência e convenção. Todo botão sobrecarregado cobra um preço em tempo, precisão ou previsibilidade. Não encontrei fórmula validada nem janelas universais para jogos.

### Cited Findings

**Simultaneidade e dedo disponível**
- Os face buttons e o stick direito usam o mesmo polegar. Os shoulders continuam acessíveis com os dois sticks em uso — **[P]** [Teather, Roth & MacKenzie 2017](https://www.csit.carleton.ca/~rteather/pdfs/ec2017.pdf).
- Em dual-stick shooters, ações usadas durante a mira devem ir para triggers e shoulders. O autor prefere até 2 ações e trata 3-4 como máximo. É heurística do gênero, não limite humano medido — **[WF, Op]** [Venturelli 2015](https://www.gamedeveloper.com/design/everything-i-learned-about-dual-stick-shooter-controls).
- Uma formulação acadêmica trata o mapeamento como problema de restrições, incluindo inputs simultâneos — **[S]** [Mihola 2020](https://arxiv.org/abs/2105.00502).

**Convenção e descoberta**
- Convenções aceleram quem já as conhece, mas não ajudam iniciantes. WASD é aprendido, não natural. O autor recomenda oferecer alternativas junto com a convenção — **[P, Op]** [Jibb Smart 2022](https://www.gamedeveloper.com/game-platforms/7-building-blocks-for-better-controls).
- A Apple recomenda:
  - Teclado: comandos de uma tecla, ação principal no Space (tecla grande), comandos importantes perto de WASD, ações relacionadas agrupadas e bindings customizáveis. Em teclados Apple, considere Command no lugar de Control.
  - UI no controle: A ativa, B cancela ou volta, shoulders trocam de seção e Menu pausa ou abre configurações. Os glyphs devem corresponder ao controle em uso, e o input padrão da plataforma deve funcionar como alternativa.
  - Fonte: **[P, orientação de plataforma]** [Apple HIG, Game Controls](https://developer.apple.com/design/human-interface-guidelines/game-controls).
- A Meta pediu a 345 donos do Quest 2 que associassem botões a ações. Associação forte = pelo menos 50% das respostas; moderada = 20-49%. As mais fracas, abaixo de 20%, foram Y e o clique do stick direito. **São expectativas autorrelatadas em VR, não desempenho**, e não valem automaticamente para gamepads comuns — **[P, vendor]** [Meta](https://developers.meta.com/horizon/blog/button-action-mapping-user-inputs-controller-meta-quest-horizon-developers-vr-mr/).

**Botões contextuais**
- Comandos podem dividir um botão quando o jogador nunca precisaria dos dois ao mesmo tempo. Exemplo de conflito: atacar e abrir porta durante uma luta perto da porta. Quanto mais comandos por botão, maior a chance do comando errado. As saídas sugeridas são separar botões ou usar modifier. O autor também critica dash por duplo toque na direção, porque desviar rápido de um lado para o outro o aciona sem querer — **[P, Op]** [Bycer](https://gamedeveloper.com/design/implementing-context-sensitive-commands-in-ui-design).
- Jogadores relatam conflitos entre Interact e Reload, e há jogos com opções de prioridade para um ou outro. São relatos, não medições de frequência — **[S, anedótico]** [fórum da EA](https://forums.ea.com/discussions/battlefield-2042-technical-issues-en/interact-button-and-reload-button/6944177), [Game8](https://game8.co/games/MW2/archives/397746).

**Camadas, modos e menus radiais**
- O Android recomenda action sets em dois níveis: ações primárias nos face buttons e um bumper para acessar a segunda camada. Menus radiais só devem aparecer quando o jogo pausa ou desacelera. Os prompts devem corresponder ao controle — **[P]** [Android Games, práticas recomendadas](https://developer.android.com/games/sdk/game-controller/recommended-practices).
- Um menu radial ocupa um botão, mas mais opções exigem mais precisão angular (o autor cita cerca de 8 por roda). Chord com face buttons pode ser mais simples do que ocupar um stick — **[P, Op]** [Jibb Smart 2022](https://www.gamedeveloper.com/game-platforms/7-building-blocks-for-better-controls).

**Tap, hold, double tap e interrupção**
- **Evidência direta do custo da ambiguidade:** navegadores móveis esperavam cerca de 300-350 ms depois de `touchend` para descartar um double tap. O Chrome 32 removeu a espera em páginas otimizadas para celular (2014). O iOS 9.3 fez mudança semelhante em 2016. É história da web, não valor de jogo. Abri a página do Chrome, mas estes detalhes vieram do resultado de busca — **[S]** [Chrome](https://developer.chrome.com/blog/300ms-tap-delay-gone-away).
- O firmware de teclado ZMK mostra políticas diferentes para decidir entre tap e hold. O tapping term padrão é 200 ms:
  - *hold-preferred*: outra tecla durante a espera resolve como hold (mod-tap).
  - *tap-preferred*: outra tecla não força o hold; o tempo decide (layer-tap).
  - *balanced*: resolve como hold quando outra tecla é pressionada **e solta**.
  - *tap-unless-interrupted*: continua como tap, a menos que outra tecla interrompa.
  - O exemplo de home-row usa 280 ms e quick-tap de 175 ms; quick-tap vem desligado por padrão. **É uma analogia de digitação, não referência para jogos** — **[P]** [ZMK](https://zmk.dev/docs/keymaps/behaviors/hold-tap).
- Sistemas de input podem encadear tap, slow tap, hold e multi-tap. Todos dependem do tempo, e o press point de controles analógicos é configurável — **[P, exemplo de comportamento]** [Unity, Interactions](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.9/manual/Interactions.html), [Settings](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.9/manual/Settings.html).

**Remapping e demanda física**
- Remapear não corrige exigências de velocidade, complexidade (chords e sequências) ou duração. A XAG 107 recomenda remapping de todos os controles **dentro do jogo**, inclusive entre analógico e digital, além de toggles, auto-hold e alternativas a taps rápidos. A pergunta de escopo usa 2-3 s ou mais como exemplo de hold prolongado. A nota do guia diz que taps rápidos **e** holds longos podem ser barreiras, portanto trocar um pelo outro não resolve tudo — **[P]** [XAG 107](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/107).
- O Android recomenda alternativas de um toque, toggle ou simplificadas para taps rápidos e holds, pick-then-place no lugar de drag-and-drop, e remapping com ícones correspondentes. O Android 17 (API 37) oferece remapping do sistema para botões, sticks e triggers — **[P]** [Android Games](https://developer.android.com/games/sdk/game-controller/recommended-practices).

**Diferenças entre dispositivos**
- Não use mouse virtual na jogabilidade principal. Não reaproveite física de swipe ou momentum de toque no stick: a câmera acelera sem controle e desliza depois da soltura. Use velocidade proporcional ao eixo e pare ao soltar — **[P, atualizado em 2026-11-12]** [Android, erros comuns](https://developer.android.com/games/sdk/game-controller/common-pitfalls).
- No toque, a Apple recomenda **redesenhar** mecânicas que exigem vários botões: combinar funções em um controle, pôr walk/sprint no mesmo stick, usar ícones da ação em vez de A/X/R1 e esconder controles indisponíveis — **[P]** [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/game-controls).

### Inferences

**Método de mapeamento (síntese)**
1. Liste **ações**, não botões. Para cada uma, registre usos por minuto, prazo (deadline), duração, precisão necessária, custo do acionamento errado e possibilidade de desfazer.
2. Monte uma **matriz de simultaneidade** com três relações: *precisa junto*, *útil junto* e *nunca junto*. Ações que *precisam* coexistir não devem disputar o mesmo dedo. Considere também o tempo de ida e volta: um tap curto no face button pode tirar o polegar da câmera por bem mais tempo.
3. Reserve os inputs alcançáveis **sem soltar a mira ou o movimento** para ações simultâneas e urgentes. Só depois otimize frequência e convenção.
4. Separe ações urgentes de ações destrutivas ou irreversíveis. Proximidade reduz o tempo de acesso, mas aumenta o dano de um erro.
5. Teste a combinação mais difícil do jogo, não só cada ação isolada. Verifique grips, mãos e layouts de teclado diferentes. Posição física da tecla e letra impressa são coisas diferentes; mostre a letra correta do layout.

| Critério | Pergunta | Por que importa | Quando deixa de funcionar |
|---|---|---|---|
| Simultaneidade | O que o dedo precisa continuar fazendo? | Disputa pelo mesmo dedo cria uma espera que tuning não elimina | Ações realmente exclusivas |
| Urgência | O que acontece se a ação atrasar? | Ação rara pode ter prazo curto (parry, freio) | Jogos sem pressão de tempo |
| Frequência | Quantas vezes por minuto? | Afeta tempo total, fadiga e aprendizado | Só frequência enterra ações raras e críticas |
| Percurso | Qual dedo sai de onde e volta para onde? | A volta também custa | Mãos, grips e dispositivos variam |
| Convenção | O público já aprendeu isso? | Reaproveita aprendizado | Iniciantes, gênero novo ou conflito com a mecânica |
| Custo de erro | Dá para desfazer? | Define separação, confirmação ou hold | Confirmar ação urgente causa atraso |

**Resolver contexto de forma previsível**
- Filtre candidatos válidos (alcance, direção, linha de visão, estado) e aplique prioridade explícita. Depois, use uma pontuação e **hysteresis**: só troque de alvo se o novo superar o atual por uma margem. Sem isso, o prompt alterna e o significado do botão muda entre a decisão e o press.
- **Escolha quando a intenção é capturada.** Resolver no press com o alvo mostrado naquele momento dá previsibilidade. Revalide antes de aplicar. Se o alvo sumiu, prefira falhar com feedback a executar uma ação muito diferente. Alternar alvo de propósito exige uma regra própria.
- Um input deve ter um dono claro: UI modal → contexto ativo → gameplay, por exemplo. Se uma camada consumir o press, ela também deve controlar o hold e o release correspondentes. Caso contrário, fechar um menu pode disparar a ação do jogo no release.
- Modos exigem um indicador visível, saída previsível e regra para botões mantidos durante a troca. Opções: exigir soltar e pressionar de novo, ou assumir o estado já mantido. Assumir funciona bem para movimento; para ações destrutivas, exigir novo press costuma ser mais seguro.

**Custo de latência dos padrões**

| Padrão | Custo mínimo se os significados forem **exclusivos** | Como reduzir | Limite |
|---|---|---|---|
| Press imediato | Nenhum custo de reconhecimento | Padrão para ações urgentes | Um só significado |
| Tap ou hold | Tap só confirma no **release**; hold só confirma no limiar | Começar ação comum no press e evoluir para hold; resolver por interrupção | A evolução precisa ser compatível ou reversível |
| Single ou double tap | Single espera **a janela de double tap** | Single imediato e segundo tap **aditivo**; botão separado | Desfazer um efeito visível parece erro |
| Hold para confirmar | O próprio limiar | Progresso imediato e cancelável | O feedback melhora a percepção, mas não adianta a ação |
| Toggle | Nenhum para ligar; desligar exige outro press | Estado visível e regras de saída | Estado esquecido ou saída lenta |
| Chord | Se os botões também têm ação isolada, espera a janela do chord | Modifier sem ação própria; primeiro botão aditivo | Chegadas ligeiramente separadas; carga física |
| Sequência | Espera se um comando curto também for prefixo do longo | Comandos sem prefixo comum ou cancelamento compatível | Memorização e timing |

- **A janela não é só um atraso.** Encurtá-la reduz espera, mas transforma algumas tentativas lentas em dois taps. Escolha a partir da distribuição de durações e intervalos do público, por dispositivo, e meça **as duas taxas de erro** (ação errada e ação perdida) junto com o atraso.
- **Use timestamps dos eventos**, não a hora em que o frame os processa. Um engasgo pode fazer um tap parecer hold. Defina também o comportamento se press, limiar e release caírem no mesmo update.

```text
# tap e hold exclusivos; t vem do evento, não do frame
no press:    inicio = t; estado = PENDENTE
no avanço T: se PENDENTE e T - inicio >= limiar: emitir HOLD_INICIO; estado = HOLD
no release:  se PENDENTE: se (t - inicio) < limiar: emitir TAP
                          senão: emitir HOLD_INICIO e HOLD_FIM   # preserva as duas bordas
             senão, se HOLD: emitir HOLD_FIM
             estado = OCIOSO
no cancel:   se HOLD: emitir HOLD_CANCELADO; estado = OCIOSO      # nunca TAP
```
Processe os eventos por timestamp. Se o release vier depois do limiar, inicie o hold antes de finalizá-lo, mesmo que tudo chegue no mesmo frame.

- **Toggle ou hold?** Hold mostra o estado no próprio corpo do jogador e termina ao soltar, mas ocupa o dedo. Toggle libera o dedo, mas exige memória e feedback. Oferecer os dois costuma funcionar, desde que pausa, morte, troca de arma e perda de foco tenham regras explícitas.
- **Remapping é parte do design.** Associe bindings a ações e contextos, detecte conflitos **por contexto**, proteja uma rota de recuperação (como restaurar padrões) e atualize prompts e tutoriais. Se um chord, duplo toque ou hold estiver fixo no código, trocar de botão não remove a exigência.

### Gaps
- Não encontrei fórmula validada nem estudo revisado por pares que otimize mapeamento de **gameplay** por frequência, urgência e percurso. O método acima é síntese.
- Não encontrei janelas de tap, hold, double tap ou chord validadas para jogos. Valores da web, de sistemas e de firmware não preenchem essa lacuna.
- Não capturei os valores padrão das Interactions da Unity e não os informo. Na página do ZMK, texto e configuração divergiam sobre *prior-idle* (125 e 150 ms), por isso não uso o valor.
- Não abri Mihola nem os relatos sobre Interact/Reload. Outro tópico cobre acessibilidade em profundidade.

---

## 2. Responsividade e latência: de onde vem, como medir e que valores importam?

### Takeaway
Latência é uma **distribuição ao longo de toda a cadeia**, e seu efeito depende de dispositivo, tarefa e velocidade do alvo. Não existe um limiar único: perceber, preferir e jogar pior são medidas diferentes. Meça end-to-end e use marcadores internos para localizar a causa. Feedback imediato ajuda em ações discretas, mas não corrige arrasto, mira contínua nem resultado atrasado.

### Cited Findings

#### 2.1 Definições e cadeia
- A NVIDIA separa *peripheral*, *game*, *render*, *PC* (game + render), *display* e *system* (end-to-end) latency. As etapas incluem hardware do mouse (com debounce), espera pelo poll USB, software USB, amostragem pelo jogo, simulação, envio ao render, driver, **render queue**, GPU, composição, scanout (V-sync pode segurar o flip), processamento do display e resposta do pixel. Etapas podem se sobrepor, mas começam e terminam em ordem — **[P, vendor, 2020]** [NVIDIA](https://www.nvidia.com/en-gb/geforce/news/reflex-low-latency-platform).
- Quando a GPU limita o desempenho, a CPU pode se adiantar e aumentar a fila. O Reflex adia a amostragem e a simulação para terminar o trabalho perto da hora em que a GPU pode recebê-lo. O modo Boost mantém clocks altos quando a CPU limita o jogo, com maior consumo. FPS e latência não variam sempre na mesma proporção. A NVIDIA dizia, em 2020, que a maioria dos jogadores tinha 50-100 ms: é uma **afirmação do fabricante, sem validade para o parque atual**. A recomendação de fullscreen exclusivo é da mesma época e precisa ser testada na plataforma atual — **[P, vendor, 2020]** [NVIDIA](https://www.nvidia.com/en-gb/geforce/news/reflex-low-latency-platform).
- Enviar frames até encher a fila e deixar o swap bloquear sincroniza o loop com o display. O tempo entre swaps, porém, pode ser irregular. O Android recomenda a biblioteca Frame Pacing e também descreve o Choreographer — **[P, plataforma]** [Android, game loops](https://developer.android.com/games/develop/gameloops).

**Ordens de grandeza encontradas. Não some os máximos como se formassem um único orçamento:**

| Parte | Valor e contexto | Fonte |
|---|---|---|
| Switch físico | ~20 ms para ativação, numa decomposição aproximada do press | **[P]** [Wimmer et al. 2019](https://epub.uni-regensburg.de/40182/1/On_the_Latency_of_USB-Connected_Input_Devices_author_version.pdf) |
| Controlador | Detecção ~1-20 ms; processamento até o buffer USB ~1-20 ms | Mesma fonte |
| Polling USB | ~1-10 ms; outras etapas ≤0,01 ms cada. Estimativa total do press: **23-70 ms**, conforme usuário, botão e contexto | Mesma fonte |
| Pipeline do jogo | 3 frames = 50 ms a 60 fps ou 100 ms a 30 fps | **[WF, Op, 2008]** [Mick West](https://cowboyprogramming.com/2008/05/27/programming-responsiveness/) |
| Software e display | Estimativas antigas: software costumava ficar em 67-133 ms; monitores gamer ~10 ms; maioria dos monitores ~20-40 ms | **[P, ≤2017, texto parcial]** [Ivkovic](https://harvest.usask.ca/bitstream/10388/7707/1/IVKOVIC-THESIS-2017.pdf) |
| Seis sistemas típicos | Média **55,51 ms**, SD 17,29, num jogo web usado no estudo | **[P]** [Halbhuber et al. 2022](https://epub.uni-regensburg.de/53769/1/3549492.pdf) |
| Sistemas reais variados | **23-243 ms** de latência local. Conveniência, hardware e jogos até 2017; não é amostra representativa | **[P]** [Ivkovic 2017](https://harvest.usask.ca/bitstream/10388/7707/1/IVKOVIC-THESIS-2017.pdf) |

- Wimmer et al. mediram **36 dispositivos USB**, com 5000 medições por combinação de dispositivo e polling, em Raspberry Pi/Linux e só com botões. As medições elétricas do estudo excluem a parte mecânica (a tabela acima a estima). Um intervalo pedido de 10 ms costuma virar 8 ms (125 Hz). **A maioria das distribuições tinha mais de um pico**, e média ± SD esconde isso. Forçar 1000 Hz ajudou só parte dos aparelhos, e **um gamepad barato parou de responder de forma permanente**. Hubs USB não acrescentaram atraso mensurável — **[P]** [Wimmer et al. 2019](https://epub.uni-regensburg.de/40182/1/On_the_Latency_of_USB-Connected_Input_Devices_author_version.pdf).

#### 2.2 Ordem do código, animação e frame rate
- Latência ≈ número de frames no pipeline × duração do frame. Passar de 60 para 30 fps amplia **todas** as etapas contadas em frames — **[WF, Op, 2008]** [Mick West](https://cowboyprogramming.com/2008/05/27/programming-responsiveness/).
- Podem custar cerca de um frame cada: renderizar antes da lógica, tratar eventos depois da física e atualizar posição antes da velocidade. Impulso controlado pela animação, physics threads, triple buffering e camadas de script também podem atrasar. Correções: seguir um press frame a frame, ler input mais tarde, processá-lo no mesmo frame e pôr o impulso no primeiro frame da animação — **[WF, Op, 2008]** [Mick West](https://cowboyprogramming.com/2008/05/27/programming-responsiveness/). *A arquitetura moderna pode diferir.*
- Medição de 2008, em unidades de 1/60 s e com display compensado: jogos a 60 fps ficaram em 3-4 (Guitar Hero III, 3; Ridge Racer 7, 4). A 30 fps, Genji teve 6 e GTA IV, 10 (12 sem corrigir o display). Heavenly Sword variou entre 7 e 18. **São dados históricos** — **[WF]** [Mick West, 2008](https://www.gamedeveloper.com/design/measuring-responsiveness-in-video-games).
- Um relato secundário de medições da Digital Foundry (2022) dá, para Cyberpunk 2077 no Xbox Series X, 163,1→136,5 ms no modo 30 fps após o patch 1.6, e 51,6 ms no modo 60 fps. **A página deu 403**. Outra busca só confirmou, também de segunda mão, 163,1→~136; trate 51,6 como não confirmado — **[S, Sec]** [PureXbox](https://www.purexbox.com/news/2022/09/digital-foundry-analysis-reveals-good-news-for-cyberpunk-2077-on-xbox-series-xs).
- A tese de Long mostra que a **velocidade do jogo** muda a sensibilidade à latência. Num estudo tipo Pong, 18 pessoas usaram mouse com 0-250 ms adicionados. A tese propõe *Time to React*, que combina velocidade e latência para prever erros. Seus dados apontam efeitos exponenciais, não lineares — **[P, partes da tese]** [Long](https://harvest.usask.ca/handle/10388/12131).

#### 2.3 Frame generation e late warp
- Numa medição de Cyberpunk 2077 (RTX 5070, saída 4K, DLSS Ultra Performance e path tracing), a **PC latency** medida pelo FrameView foi: sem frame generation 35,0 ms, 2X 46,6, 4X 53,2 e 6X 52,6. **Não é latência end-to-end**, e vale só para essa configuração — **[P, medição da imprensa]** [Tom's Hardware](https://www.tomshardware.com/pc-components/gpus/we-go-hands-on-with-nvidias-dlss-4-5-dynamic-multi-frame-generation-and-its-5x-and-6x-multipliers-more-generated-frames-now-tailor-made-for-your-monitors-refresh-rate).
- Kim et al. estudaram late warp com **9 jogadores experientes**, a 60 Hz, numa arena de FPS simplificada. O abstract diz que a técnica removeu **até 80%** da perda no tempo da tarefa causada por 80 ms adicionais. O paper também relata efeito fraco da qualidade visual do warp e da inclusão de translação. Um resumo de busca atribui 80-90% ao blog da NVIDIA, que não abri **[S]**; **prefira o paper e preserve o "até"**. O paper usa um oracle como limite superior e discute bordas vazias, disocclusion, parallax, transparências e specular. Assim, *a condição ideal não equivale a uma implementação comercial* — **[P, vendor]** [página](https://research.nvidia.com/publication/2020-07_post-render-warp-late-input-sampling-improves-aiming-under-high-latency), [paper](https://research.nvidia.com/sites/default/files/pubs/2020-07_Post-Render-Warp-with/HPG_2020_Latewarp_AuthorVersion_0.pdf), [blog com o valor divergente, não aberto](https://developer.nvidia.com/blog/nvidia-research-warp-drive-gaming-eliminate-more-than-80-of-the-latency-performance-penalty).
- Cobertura de 2026 diz que o Reflex 2 Frame Warp, anunciado na CES 2025, ainda não havia sido lançado. O "até 75%" é alegação do fabricante. **Verifique de novo antes de usar** — **[S]** [HWBusters](https://hwbusters.com/news/nvidia-reflex-2-is-18-months-old-and-still-hasnt-shipped/).

#### 2.4 Detecção e desempenho por tarefa
| Estudo | Tarefa, pessoas e faixa | Resultado | O que **não** mostra |
|---|---|---|---|
| [Deber et al. 2015](https://www.tactuallabs.com/papers/howMuchFasterIsFastEnoughCHI15.pdf) **[P]** | Toque direto ou indireto | JND de detecção: arrastar **11 ms direto / 55 ms indireto**; tap **69 / 96 ms**. Melhorias de 8,3 ms foram notadas em várias bases, sobretudo ao arrastar. Em taps com base ≤33,3 ms, restava pouco a perceber | JND não é limite de desempenho; o artigo às vezes chama durações de frames a 60 Hz de "fps" |
| [Jota et al. 2013](https://www.tactuallabs.com/papers/howFastIsFastEnoughCHI13.pdf) **[P]** | Arrasto por toque direto; 45 recrutados; 1/10/25/50 ms | Throughput caiu com a latência. Só o par **1 e 10 ms** não diferiu. Alvos pequenos ou distantes sofreram mais | "Não significativo" não prova equivalência |
| Jota et al. 2013, land-on **[P]** | Feedback ao encostar | JND médio **64 ms**, SD 24, faixa 20-100. Os autores sugerem 20 ms para tap | Não é limite de mira |
| [Raaen, Eg & Griwodz](https://web-backend.simula.no/sites/default/files/publications/files/paper_5.pdf) **[P]** | Botão → visual simples, ajuste pelo participante | Mediana **51-90 ms**; os mais sensíveis perceberam 26-40 ms. Quem fez mais ajustes que a mediana: 45-78 ms. A montagem tinha ~12 ms próprios em média, até ~25 ms | Não mede jogar sob pressão |
| [Eg, Raaen & Claypool 2018](https://www.uni-marburg.de/en/irtg1901/study-program/seminars/eg-et-al-2018-2.pdf) **[P-abs]** | 51 pessoas interceptam alvo móvel com mouse; 40-440 ms totais | Desempenho e QoE pioraram. Habilidade autodeclarada não previu o desempenho; prática musical ajudou | Uma tarefa e um dispositivo |
| [Liu et al. 2021, CS:GO](https://web.cs.wpi.edu/~claypool/papers/csgo-net-local-21/paper.pdf) **[P]** | 68 jogadores no total (43 no estudo local, 25 no de rede), bots. Base local ~25 ms, +0-100 ms locais | Partindo de 125 ms totais, reduzir 100 ms **locais** deu +6% em accuracy, +3 pontos/min e +1,6 QoE (escala 1-5). Reduzir 100 ms de **rede** deu +2%, +2 e +0,7 | "O dobro" resume esse jogo e essa compensação |
| [Liu & Claypool 2023](https://web.cs.wpi.edu/~claypool/papers/3d-selection-23/paper.pdf) **[P]** | 39 pessoas, seleção em FPS; 25-200 ms totais; base média 22 ms, SD 5 | Piora aproximadamente linear. Seleção ~60% mais curta a 25 do que a 200 ms; QoE caiu ~0,4 por 100 ms. Self-prediction + time warp removeram o efeito da latência **de rede** | Não prova que essa compensação elimina latência local |
| [Liu & Claypool 2022, navegação](https://web.cs.wpi.edu/~claypool/papers/nav-chi-22/paper.pdf) **[P]** | 30 pessoas; 25-375 ms; base média 22 ms, SD 5 | Piora linear. Scores mais de 25% melhores a 25 ms; QoE caiu quase 60% a 375 ms. Sem compensação, **não houve diferença significativa entre local e rede** | Contradiz um "2×" universal |
| [Long & Gutwin 2019](https://doi.org/10.1145/3290605.3300438) **[P-abs]** e [tese de Long](https://harvest.usask.ca/handle/10388/12131) **[P, partes]** | 16 pessoas; 4 dispositivos; **60-410 ms totais** | Toque resistiu bem em alvos **parados**, mas piorou muito em alvos **móveis**. Mouse e toque tinham melhor base e perderam mais em alvos móveis. Controller tinha base baixa e perdeu 0,55 bits/s no pior caso | "Mais resistente" não quer dizer "melhor"; resultados de seleção direta não valem para todo controle touch |
| [Conjuntos de seleção 2021](https://web.cs.wpi.edu/~claypool/papers/selection-datasets/paper-final.pdf) **[P]** | Grupos separados, parâmetros equivalentes | Com o mesmo atraso, seleção com thumbstick levou **cerca do dobro** do tempo do mouse, em todas as velocidades. O tempo cresceu de forma aproximadamente exponencial | Grupos diferentes; não mede sensação |
| [Spjut et al. 2021](https://arxiv.org/pdf/2105.10498) **[P, vendor]** | **8 pessoas**, 400 tentativas por condição; 12 ou 20 ms | Mediana do tempo caiu 182 ms (1,530→1,348 s). Cohen's d 0,319; **só 3 das 8 pessoas** melhoraram de forma significativa individualmente | Generalizar 182 ms ou atribuí-los só aos 8 ms |
| [Ivkovic 2017](https://harvest.usask.ca/bitstream/10388/7707/1/IVKOVIC-THESIS-2017.pdf) **[P]** | Mira em FPS | Piora substancial já com 41 ms. Aim assist compensou parte do efeito no targeting e todo o efeito no tracking do estudo | 41 ms não é um limiar universal |

- **Detecção depende do método.** Estudos relacionados relataram ponto médio de discriminação de 148 ms, contra ~40 ms por ajuste — **[S]** [Raaen/Eg](https://unpaywall.org/10.1007%2F978-3-319-21006-3_47). O resumo de Eg et al. também alerta que atrasos imperceptíveis podem prejudicar — **[P-abs]** [Eg et al. 2018](https://www.uni-marburg.de/en/irtg1901/study-program/seminars/eg-et-al-2018-2.pdf).
- **As citações de Ng et al. 2012 divergem:** [Jota](https://www.tactuallabs.com/papers/howFastIsFastEnoughCHI13.pdf) informa cerca de 2,38 ms e [Deber](https://www.tactuallabs.com/papers/howMuchFasterIsFastEnoughCHI15.pdf), 6,04 ms. Podem ser medidas diferentes. Não abri o original — **[Sec nas duas citações]**.
- **Latência ou refresh rate? Há desacordo real:**
  - Com 8 jogadores experientes de esports, a latência teve efeito claro. Refresh rate teve pouco efeito próprio depois de separar seu benefício de latência, com um efeito marginal em parte do tracking — **[P-abs, vendor]** [Spjut et al. 2019](https://research.nvidia.com/labs/amri/publication/spjut2019latency).
  - Outro estudo conclui que, em algumas tarefas, o refresh rate pode importar mais — **[S, vendor]** [Kim et al. 2019](https://research.nvidia.com/publication/2019-09_esports-arms-race-latency-and-refresh-rate-competitive-gaming-tasks).
  - Num piloto, 60 fps foi 14% melhor que 30. Não houve diferença significativa entre 45 e 60, e o frame rate pesou mais que a latência associada — **[P-abs]** [Janzen & Teather](https://www.csit.carleton.ca/~rteather/pdfs/Frame_Rate_Latency.pdf).
- O mesmo ganho de 182 ms é **mediana** no [paper](https://arxiv.org/pdf/2105.10498) e **média** no [texto da NVIDIA](https://www.nvidia.com/en-gb/geforce/news/reflex-low-latency-platform). Use mediana. O paper também cita trabalhos anteriores com ganhos decrescentes abaixo de ~40-50 ms, em aparente tensão com seus próprios resultados — **[P, vendor]**.
- Sabet et al. relacionam a sensibilidade a fatores como precisão temporal e espacial, previsibilidade, importância e número de ações, consequências, direções e feedback. **Gênero é amplo demais, e cenas do mesmo jogo podem diferir.** O abstract do PDF informa 90% de acerto na classificação, mas uma versão indexada informa 86,6%. Não tente conciliar os números sem examinar as versões — **[P; 86,6% é S]** [Sabet et al. 2020](https://arxiv.org/pdf/2004.05609).
- Limites citados de Claypool & Claypool, 100 ms em primeira pessoa, 500 em terceira e 1000 em visão onisciente, só foram vistos através de outra fonte. **Não são limites de detecção nem metas de sensação local** — **[Sec]** [citado em Ivkovic](https://harvest.usask.ca/bitstream/10388/7707/1/IVKOVIC-THESIS-2017.pdf).

#### 2.5 Latência média, adicionada e jitter
- FPS, 28 jogadores, 50 ou 150 ms e ±0 ou ±50 ms: a latência base prejudicou. A variação não teve efeito principal significativo em desempenho ou experiência. Para desempenho, a análise bayesiana encontrou evidência moderada de ausência de efeito (BF01 ~5,1-6,8) — **[P]** [Schmid et al. 2023](https://epub.uni-regensburg.de/55003/1/schmid_halbhuber_latency_variation_2023.pdf).
- Pointing 2D, ±50 ms: efeitos **pequenos** no tempo e na eficiência do trajeto com alvos parados, sem efeito significativo com alvos móveis. A base alta afetou quase todas as medidas — **[P]** [Schmid et al. 2026](https://epub.uni-regensburg.de/78952/1/varying-latency-chi26.pdf).
- Estudo remoto com 264 participantes, +0/33/66 ms sobre base estimada de ~55,5 ms: trocar o nível de latência prejudicou o flow, e 12 trocas prejudicaram accuracy. Os autores recomendam estabilidade, mesmo com algum atraso adicional, mas apontam exceções. A latência de cada participante foi **estimada** — **[P]** [Halbhuber et al. 2022](https://epub.uni-regensburg.de/53769/1/3549492.pdf).
- Num platformer, atraso **constante** até 300 ms não afetou a experiência relatada. Jitter em torno de 200 ms foi mais perceptível, dificultou o aprendizado, aumentou falhas e piorou a percepção do movimento — **[P-abs]** [Normoyle et al. 2014](https://repository.upenn.edu/handle/20.500.14332/36410). **Isso conflita com a piora medida em FPS e pointing.** Tarefa, medida e distribuição do jitter diferem.
- Em tracking, uma citação secundária descreve piora rápida acima de ~110 ms de latência e ~40 ms de jitter — **[Sec]** Pavlovych & Stuerzlinger, [citado por Ivkovic](https://harvest.usask.ca/bitstream/10388/7707/1/IVKOVIC-THESIS-2017.pdf).

#### 2.6 Feedback que ajuda a esconder latência
- Para **botões virtuais**, a tese de Kaaresoja recomenda:
  - Um só canal: visual 30-85 ms, áudio 20-70 ms ou tátil 5-50 ms.
  - Dois canais: visual 95 + áudio 70; visual 100 + tátil 55; tátil 25 + áudio 100 ms.
  - O objetivo é sincronia percebida e qualidade do botão. O abstract chega a recomendar latências "baixas o bastante, mas não baixas demais". **Não use esses valores em drag, mira ou como orçamento completo de uma ação** — **[P-abs]** [Kaaresoja 2016](https://theses.gla.ac.uk/7075).
- Um estudo de 2011 relata que keypads com feedback tátil em atraso constante de 18 ms e menor variação foram mais rápidos e tiveram menos erros — **[S]** [página do estudo](https://www.springerprofessional.de/playing-with-tactile-feedback-latency-in-touchscreen-interaction/3732310).
- No arrasto direto, a distância entre o dedo e o objeto fica visível durante todo o movimento. Isso ajuda a explicar a sensibilidade maior que no tap — **[P, discussão dos autores]** [Deber 2015](https://www.tactuallabs.com/papers/howMuchFasterIsFastEnoughCHI15.pdf), [Jota 2013](https://www.tactuallabs.com/papers/howFastIsFastEnoughCHI13.pdf).
- Jogos de ritmo separam latência de áudio, visual e input. Um teste de tap com áudio mede **áudio + input**; com visual, mede **visual + input**. A diferença pode estimar o offset entre visual e áudio. Atrasar o julgamento visual ajuda com eventos previsíveis, mas um jogo que precisa reagir na hora tem menos margem — **[P, Op]** [Rhythm Quest](https://ddrkirby.com/rhythm-quest/devlog/10.html).

#### 2.7 Métodos de medição
- **Câmera:** filmar controle e tela, contar do botão totalmente pressionado à primeira resposta visível e compensar o display calibrado. West usou 60 fps e uma plasma com +2 frames em relação a um CRT — **[WF, 2008]** [Mick West](https://www.gamedeveloper.com/design/measuring-responsiveness-in-video-games).
- **Contato elétrico + fotossensor:** um microcontrolador fecha o contato do mouse e um sensor detecta a mudança na tela. Em 200 testes de loopback, o medidor teve 116,5 µs próprios. Contra uma câmera de 240 fps, em 99 execuções, o erro máximo ficou abaixo de 2,64 ms. A resolução da câmera é de ~4 ms a 240 fps e ~1 ms a 1000 fps. O mouse precisa ser aberto e modificado — **[P]** [Schmid/Wimmer, YALMD](https://epub.uni-regensburg.de/45570/1/yet-another-latency-measuring-device.pdf).
- **LDAT:** sensor de luminância na tela, com botão de mouse integrado, usado por reviewers — **[S]** [TechPowerUp](https://www.techpowerup.com/review/nvidia-reflex-review-test-ldat-v2/). Pela [taxonomia da NVIDIA](https://www.nvidia.com/en-gb/geforce/news/reflex-low-latency-platform) **[P, vendor]**, PC latency por software não inclui periférico nem display.
- **RTINGS:** relata solenoide + analisador USB e média de 205 cliques para o **mouse isolado** (200 pontos numa versão anterior) — **[S]** [teste](https://www.rtings.com/mouse/learn/how-we-test), [mudanças 1.5.1](https://rtings.com/mouse/tests/changelogs/1-5-1). Para monitores, a versão 1.2 retirou os testes de VRR; resultados só são comparáveis a partir dela — **[S]** [mudanças 1.2](https://rtings.com/monitor/tests/changelogs/1-2). As páginas de teste carregaram sem conteúdo útil.
- **Gamepadla:** a metodologia usa um solenoide para testar um botão ABXY e o stick direito, separadamente, do contato ao registro no sistema. Polling rate, resolução, drift e assimetria são medidos à parte — **[P do laboratório, sem validação independente]** [metodologia](https://gamepadla.com/how-to-perform-a-full-cycle-of-gamepad-testing-for-gamepadla-com.pdl). Resultados de busca mencionam 500 medições, ±1 ms e critérios de 99% ou ~80% do curso do stick, mas a página principal deu 403 — **[S, não confirmado]** [Prometheus 82](https://gamepadla.com/prometheus).

### Inferences

**Como raciocinar sobre o orçamento**
- Para input aleatório e amostragem periódica `T`, a espera é uniforme: média `T/2`, máximo `T`, SD `T/√12`.
  - 125 Hz (8 ms): média 4, máximo 8, SD 2,31 ms.
  - 1000 Hz (1 ms): média 0,5, máximo 1 ms.
  - Leitura a 60 Hz (16,67 ms): média 8,33, máximo 16,67 ms. A 30 Hz: média 16,67, máximo 33,33 ms.
- Isso só inclui a **espera pela amostra**. Não é a latência do dispositivo. Etapas sincronizadas ou sobrepostas não são independentes, então não some seus piores casos. Simule a ordem real ou combine **medições completas**.
- Passar de 125 para 1000 Hz remove **3,5 ms** da espera média de polling. Se o jogo tiver três frames de pipeline a 30 fps (100 ms), o gargalo provavelmente está em outro lugar. Frame generation suaviza imagens, mas **frames gerados não criam novas amostras de input nem simulação**. Compare latência, não só FPS exibido.
- **Latência total** é o que o jogador recebe; **latência adicionada** é a manipulação do teste. "+25 ms" sobre uma base de 20 e sobre uma de 100 são condições diferentes. Informe base, adição e método.
- **Jitter** é a variação entre ações. Registre amplitude, frequência, correlação e mudanças bruscas. ±50 ms uniforme, picos raros e trocas de patamar não são equivalentes. Reduzir a média e criar picos pode piorar o controle. Aumentar a média só para igualar frames também cobra um custo. Teste as duas opções.
- **Por que não há um limiar único:**
  1. Arrasto direto oferece uma referência contínua entre dedo e objeto; tap oferece um evento.
  2. Tracking cria um loop de correção: o jogador corrige com informação velha e pode passar do alvo. Uma ação previsível pode ser antecipada.
  3. Alvos rápidos e pequenos aumentam o erro causado pelo mesmo atraso. Em primeira ordem, **erro ≈ velocidade relativa × latência**. Um alvo a 60°/s se move 3° em 50 ms, antes de qualquer previsão do jogador.
  4. Dispositivo, habilidade, adaptação e base mudam o resultado.
  5. Detecção, desempenho, preferência e aprendizado são medidas distintas.

**Reduza o atraso na ordem que o diagnóstico indicar**
1. Remova esperas de gameplay: ambiguidade, release, animation lock e dependência do servidor.
2. Garanta **input → decisão → movimento → pose/câmera → render** no mesmo frame sempre que possível. Leia o input de câmera o mais tarde possível, sem usar ângulos diferentes em câmera e tiro.
3. Evite excesso de frames na fila, acompanhe GPU e CPU e teste frame pacing, limites de FPS e modos de low latency. Um limite de FPS pode evitar filas ou apenas acrescentar espera; depende do gargalo.
4. Meça V-sync, VRR, modo de janela e display na plataforma atual. Desligar V-sync pode reduzir espera, mas causar tearing.
5. Estabilize picos e só então compare pequenos ganhos de polling.

**Feedback: o que esconde e o que não esconde**

| Situação | O que pode vir já | O que continua atrasado | Cuidado |
|---|---|---|---|
| Tap em botão | Estado pressionado, som, haptic | Efeito confirmado | Feedback não deve sugerir sucesso antes da confirmação |
| Ataque ou salto local | Pose inicial, som, pequeno deslocamento, impulso | Impacto que depende da simulação | Pose sem deslocamento pode parecer responsiva e continuar pesada |
| Ação validada pela rede | Ação local prevista e reversível | Resultado autoritativo | Predição errada exige correção visível; detalhes de netcode ficam fora daqui |
| Arrasto direto | Realce no primeiro contato | Distância dedo-objeto | Som e haptic não reduzem essa distância |
| Mira e tracking | Câmera local atualizada tarde | Alvo, acerto e simulação | Late warp muda a apresentação da câmera, não cria estado novo do mundo |
| Ritmo previsível | Áudio agendado e julgamento com offset | Feedback que só começa após o input | Calibração compensa tempo, mas não permite voltar no tempo |

- Separe três marcos: **reconhecimento** (botão mudou), **início da ação** (o personagem respondeu) e **resultado** (dano confirmado). Um som pode encobrir a espera por dano sem corrigir um movimento que começa tarde. Antecipação e wind-up são gameplay se estiverem telegrafados; ainda assim, reconheça o input cedo.
- Latência de rede só aparece como atraso local se o jogo **esperar** a rede para mostrar a ação. Com previsão local, o controle pode responder rápido enquanto o resultado é corrigido depois. Isso ajuda a explicar resultados diferentes entre jogos, mas os estudos citados não testaram essa causa geral.

**Protocolo de medição recomendado**
1. Defina início e fim: força, contato do switch ou evento recebido até simulação, primeiro pixel ou mudança legível. Não compare resultados com marcos diferentes.
2. Registre dispositivo, firmware, conexão, polling, sistema, modo de janela, resolução, FPS e frame times, V-sync/VRR, modo de low latency, frame generation, display e modo de imagem, build, cena, gargalo CPU/GPU e ponto da tela. Scanout de cima para baixo pode mudar o tempo entre regiões.
3. Meça sem carga, na jogabilidade normal e no pior caso realista. Varie o momento do input em relação ao frame e ao polling; um robô sincronizado pode esconder esperas.
4. Use um flash desenhado pelo caminho de input **e** a ação real. A diferença separa a cadeia geral da lógica/animação. Um flash de debug deve seguir o mesmo caminho de render do jogo para essa comparação valer.
5. Relate N, mediana, p95/p99, mínimo/máximo e histograma, sem esconder vários picos na média. Com poucas amostras, p99 não é confiável. Informe a incerteza da câmera e a ordem das condições.
6. Combine timestamps de dispositivo, evento, simulação, envio ao render, GPU e apresentação. Não subtraia relógios diferentes sem sincronizá-los. Métricas de software não substituem a medição até a tela; medição end-to-end não aponta a etapa culpada.
7. Um contato elétrico automático exclui percurso do botão e movimento do dedo. Um solenoide inclui parte da mecânica, mas não a variação humana.

### Gaps
- Não encontrei comparação **atual**, independente e metodologicamente compatível de consoles, gamepads sem fio ou celulares, nem um orçamento universal por etapa. A tabela mistura estudos, estimativas e épocas: **não some as linhas**.
- PureXbox e Prometheus deram 403. Não abri as matérias originais da Digital Foundry/Eurogamer. Relatos sobre a matéria de 2009 (67 ms ou 4 frames para jogos a 60 fps; ≥100 ms ou 6 frames a 30 fps) são pistas antigas **[S]**, sem URL original confirmada; não os use como fatos. As páginas da RTINGS e outras páginas bloqueadas não confirmam seus números.
- Não li por inteiro Ng 2012, Kim 2019, Spjut 2019, Normoyle 2014, Kaaresoja ou Long & Gutwin 2019. Da tese de Long, li trechos relevantes. O paper de Claypool sobre [thumbstick](https://doi.org/10.1145/3187288) é só uma pista **[S]**.
- O artigo de Deber traz F(1,11), compatível com 12 participantes, mas não confirmei o N no texto. Tampouco validei uma ligação entre Sabet e a ITU-T G.1072.
- Não encontrei um limiar geral de jitter. Os estudos usam distribuições e tarefas diferentes.
- Não reuni evidência direta sobre compilação de shaders ou carga em segundo plano como causa de picos. Elas entram na seção 8 apenas como hipóteses.

---

## 3. Amostragem: como não perder, duplicar, reordenar ou prender input?

### Takeaway
Separe **estado** (o botão está pressionado?) de **transições** (pressionou ou soltou, e quando?). Uma leitura do estado atual não revela um press e release ocorridos entre duas leituras. Deltas devem ser consumidos uma vez, e interrupções precisam encerrar estados presos **sem confirmar ações**.

### Cited Findings

**Polling, eventos e histórico**
- O XInput retorna o **estado** do controle e recomenda leitura a cada frame. `dwPacketNumber` indica se o estado mudou. A API aceita até 4 controles. Evite consultar slots vazios todo frame; verifique novas conexões em intervalos de alguns segundos — **[P, atualizado em 2026-05-13]** [XInput](https://learn.microsoft.com/en-us/windows/win32/xinput/getting-started-with-xinput).
- A Microsoft recomenda o **GameInput para todo código novo** no Xbox (GDK) e no PC (NuGet, a partir do Windows 10 19H1). Ele usa uma base de tempo comum, aceita leitura direta ou callbacks e cobre as funções das APIs antigas. "Menor latência" é alegação da Microsoft — **[P, vendor]** [visão geral](https://learn.microsoft.com/en-us/gaming/gdk/docs/features/common/input/overviews/input-overview).
- O GameInput permite ler só o estado mais recente ou percorrer leituras anteriores, filtradas por dispositivo e tipo. O histórico cobre **até 0,5 s**. O documento separa jogos que precisam só da leitura atual dos que examinam leituras intermediárias — **[P]** [fundamentos](https://learn.microsoft.com/en-us/gaming/gdk/docs/features/common/input/overviews/input-fundamentals), [leituras](https://learn.microsoft.com/en-us/gaming/gdk/docs/features/common/input/overviews/input-readings).
- No Android, um evento MOVE pode **agrupar várias amostras**. Para manter a ordem, processe primeiro as amostras históricas e depois a atual. Apps também devem tratar CANCEL e tolerar sequências inconsistentes, como um novo DOWN sem o UP anterior — **[P]** [MotionEvent](https://developer.android.com/reference/android/view/MotionEvent).

**Fixed timestep**
- Há três falhas comuns quando o render e os ticks têm ritmos diferentes: input perdido num frame sem tick, delta do mouse aplicado várias vezes e flags de press/release repetidos em vários ticks. Uma solução separa input do frame e do tick. Após cada tick, só o estado Down continua; mouse e scroll são divididos entre ticks ou usados uma vez, e o acumulado só é limpo após os ticks. Ler o sistema a cada tick é mais preciso, mas muitas vezes inviável. Interpolação suaviza a imagem, **não o input** — **[WF, Op]** [Tomsu](https://jakubtomsu.github.io/posts/input_in_fixed_timestep).
- Ler flags válidas por um frame no loop errado pode perdê-las ou duplicá-las — **[P, exemplo]** [Unity, eventos perdidos e duplicados](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.12/manual/timing-missed-duplicate-events.html).
- Se cada passo demorar mais para calcular do que o tempo que simula, tentar recuperar o atraso cria ainda mais passos (*spiral of death*) — **[P, Op]** [Glenn Fiedler](https://gafferongames.com/post/fix_your_timestep/).

**SOCD (Simultaneous Opposing Cardinal Directions)**
- Políticas comuns: neutral, last input, first input e absolute priority (uma direção sempre vence) — **[S, vendor]** [Corsair](https://www.corsair.com/ww/en/explorer/gamer/keyboards/socd-what-exactly-is-it/).
- As regras publicadas pela Evo proíbem que controles enviem direções opostas simultâneas. Métodos de limpeza que evitam isso são aceitos, e controles de fábrica têm exceção. A página também sugere regras **no jogo**, como L+R=neutral ou um frame neutral forçado entre D e U. Ela menciona 2020; confirme a vigência para cada evento — **[P]** [Evo](https://evo.gg/rules).
- Kotaku informa que a Capcom atualizou as regras de *Street Fighter V* para incluir SOCD. **Isso não confirma a regra atual** — **[Sec]** [Kotaku](https://kotaku.com/capcom-has-updated-its-official-street-fighter-v-tourna-1835739526).
- Em 19/08/2024, as notas de CS2 disseram que servidores oficiais detectariam counter-strafing assistido por hardware e expulsariam o jogador da partida. Alguns binds que combinam movimento e ações passaram a ser ignorados por padrão — **[P]** [Valve](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6909171012611544764). O [post explicativo](https://store.steampowered.com/news/app/730/view/6500469346429600836) só carregou metadados. Falsos positivos foram relatados, sem taxa confirmada — **[S]** [Dot Esports](https://dotesports.com/counter-strike/news/false-snap-tap-detections-boot-innocent-cs2-players-who-strafe-too-quickly).

**Perda de foco e input preso**
- Uma mudança do SDL em 15/01/2026 passou a soltar as teclas **antes** de avisar a perda de foco. Na ordem inversa, o app pode ignorar o release — **[P]** [SDL](https://discourse.libsdl.org/t/sdl-events-raise-keyboard-keys-before-sending-the-focus-lost-message/65671). `SDL_ResetKeyboard` gera eventos de soltura das teclas pressionadas — **[S]** [SDL Wiki](https://wiki.libsdl.org/SDL2/SDL_ResetKeyboard/raw).
- No iOS, `touchesCancelled` pode ocorrer se uma interrupção deixar o app inativo ou se a view sair da janela. O app deve limpar o estado do toque — **[P]** [Apple](https://developer.apple.com/documentation/uikit/uiresponder/touchescancelled(_:with:)). No Android, CANCEL encerra o gesto de **todos** os dedos — **[P]** [Android, multitouch](https://developer.android.com/develop/ui/views/touch-and-input/gestures/multi).

**Dispositivos simultâneos e troca de prompts**
- O guia da Valve diz que gamepad e mouse devem funcionar **ao mesmo tempo**. Aceitar só um por vez é a principal causa de problemas de compatibilidade com Steam Input. Regras que ele reproduz: todos os dispositivos funcionam o tempo todo, ícones e cursor correspondem ao dispositivo e desconectar o gamepad pausa o jogo — **[P]** [Steam Input para desenvolvedores](https://partner.steamgames.com/doc/features/steam_controller/getting_started_for_devs).
- No guia do Steam Deck, a Valve recomenda **somar todas as rotações de câmera** de mouse e stick. Mover o mouse não deve trocar prompts; só um **clique** deve mudar para mouse/teclado. O teste recomendado é mover os dois dispositivos juntos — **[P]** [recomendações para Steam Deck](https://partner.steamgames.com/doc/steamdeck/recommendations). Isso resolve o caso Deck, mas pode ser lento demais em um jogo cujo menu responde só ao movimento do mouse *(inferência)*.
- Trackpad e gyro do Deck podem aparecer como eventos reais de mouse; um relato sugere espera antes da troca — **[S, Op]** [fórum da Unreal](https://forums.unrealengine.com/t/distinguishing-steamdeck-trackpad-gyro-mouse-events-from-real-mouse-input/2726903).

### Inferences

**Escolha pelo dado, não pelo nome da API**

| Dado | Use | Falha se usar só o outro método |
|---|---|---|
| Movimento contínuo do stick | Última leitura válida, com histórico se a trajetória importar | Processar todos os estados antigos como comandos cria backlog |
| Botão urgente, combo ou tap curto | Eventos ou histórico com timestamps | Estado atual perde down+up entre leituras |
| Mouse relativo | Soma de **todos** os counts desde o último consumo | Guardar só o último delta perde movimento |
| Gestos e desenho | Todas as amostras com tempo e ID do contato | Só o ponto final perde velocidade e caminho |

- Callback não significa baixa latência se o jogo enfileira o evento e só o lê um frame depois. Polling rápido não significa baixa latência se a lógica lê tarde. Registre quando a entrada ocorreu **e** quando o jogo a aplicou.

**Modelo para fixed timestep**
1. Receba eventos em ordem de timestamp; para empates no mesmo dispositivo, use a ordem original. Ordem entre dispositivos só é confiável se compartilharem relógio e caminho.
2. Guarde estado mantido e **lista/contador de transições**. Um boolean `pressed` perde dois presses no mesmo intervalo.
3. Associe cada transição a um tick e consuma-a **uma vez**. Down+up deve gerar os dois eventos, mesmo se o botão terminar solto.
4. Some counts do mouse. Para câmera renderizada, aplique o total uma vez no frame. Se a **simulação** precisar dele, divida pelos ticks ou use timestamps, mas não o aplique também à câmera sem separar as responsabilidades.
5. Num frame sem tick, guarde o que ainda falta consumir. Com vários ticks, só o estado mantido se repete.
6. Limite os passos de recuperação, mas **não apague input junto com o tempo descartado**. Defina se cada ação antiga será aplicada, agrupada ou expirada. Buffer e coyote time ficam fora desta nota.

```text
por frame:
  receber eventos -> fila_gameplay (timestamp, dispositivo, sequência)
  delta_camera += soma(delta_mouse)
  aplicar delta_camera uma vez; delta_camera = 0

por tick [inicio, fim):
  transicoes = retirar da fila_gameplay eventos com t < fim
  aplicar transições em ordem; contar presses e releases
  simular com estado mantido + transições deste tick
  descartar apenas as transições já consumidas
```
Mantenha a fila entre frames. Este modelo prioriza timestamps e só põe um evento num tick que ainda não rodou. Um evento atrasado, anterior a um tick já simulado, deve ir para o próximo tick ou entrar num rollback explícito. Não o descarte. Se a prioridade for menor latência, você pode aplicar o evento recém-chegado no próximo tick, mas isso muda o intervalo entre os eventos. Defina a regra e mantenha-a no replay.

**SOCD como regra de gameplay**
- Aplique a regra **uma vez** e registre também os estados brutos. Se teclado, remapper e jogo aplicarem regras diferentes, o resultado fica difícil de prever.

| Política | Ao manter esquerda e depois pressionar direita | Ao soltar direita | Efeito |
|---|---|---|---|
| Neutral | 0 | Esquerda | Simples; exige soltar a tecla oposta para virar |
| Last input | Direita | Esquerda | Inverte rápido; pode facilitar técnicas como counter-strafe |
| First input | Esquerda | Esquerda | Preserva a direção inicial; pode parecer que ignorou a nova |
| Absolute | A direção escolhida pela regra | Depende das teclas restantes | Assimétrica; útil apenas com razão clara |

- A melhor regra depende de **fairness, gênero e regras competitivas**, não só da sensação. Teste D→A+D→A, A→A+D→D, eventos simultâneos e eixos independentes. Em competição, use as regras vigentes do evento.

**Encerrar sem confirmar**
- Crie um `reset_input(motivo)` para perda de foco, pausa, desconexão, remoção da view, troca de dono ou contexto e cancelamento. Ele deve limpar o estado de teclado, mouse, sticks, triggers, gyro e toque, os holds/chords pendentes e o delta acumulado.
- O reset **encerra** holds com motivo *cancelado*, mas não cria tap, tiro ou confirmação. Decida o que acontece com ações já iniciadas e com o input buffer. Na volta, espere neutro ou novo press em ações perigosas. Em jogos multiplayer, desconexão de um controle não deve apagar o input dos outros.
- Reconstruir o estado na volta pode causar o problema oposto: um botão já pressionado vira um novo press. Assuma o **estado mantido** sem criar uma transição, ou espere neutro.

**Prompts sem flicker**
- **Aceite input de todos os dispositivos**; separe essa decisão da escolha de glyphs. Para trocar glyphs, exija uma ação intencional: botão, clique ou movimento acima do ruído durante algum tempo. Use hysteresis, ignore o mouse sintético quando puder identificá-lo e ofereça bloqueio manual. Jogos locais precisam de dono e prompts por jogador.
- Some as contribuições de mouse, gyro e stick como **ângulos** depois das regras próprias de cada um. Não some counts de mouse, °/s e valores normalizados do stick antes de converter as unidades. Evite leitura dupla do mesmo aparelho por APIs diferentes.

### Gaps
- A página atual da Capcom deu 403, e a cópia indexada é de 2023. Uma página do evento First Attack 2025 relata L+R e U+D neutral, mas a informação é só **[S]**, sem URL confirmada. **A regra atual da CPT continua como lacuna.**
- Não encontrei valores confirmados de hysteresis para prompts. A regra de clique da Valve é específica e não define hysteresis geral.
- Não abri SDL Wiki, Corsair, Dot Esports nem o relato da Unreal. Também vi relatos **[S]** sobre repetição de teclas no Wayland após perda de foco, sem URL confirmada.
- **Keyboard rollover e ghosting não foram pesquisados.** Eles entram no diagnóstico só como hipótese. A capacidade de detectar várias teclas depende do teclado e deve ser testada sem presumir N-key rollover.

---

## 4. Sticks analógicos: dead zones, curvas, diagonais, aceleração e drift

### Takeaway
Em movimento e mira 2D, um bom ponto de partida é **radial dead zone com rescale, outer dead zone e curva na magnitude**. Axial ainda serve para eixos independentes ou para ajudar a manter a direção. Nenhum valor fixo serve para todos os controles: meça centro, retorno e alcance, e descubra se outra camada já processou o sinal.

### Cited Findings

**Valores de plataforma e variação de hardware**
- Constantes do XInput: stick esquerdo **7849**, direito **8689** e trigger **30**. O exemplo da Microsoft usa dead zone **circular com rescale** e limita a magnitude a 32767. Ela diz que dead zones variam **entre unidades**, recomenda testar vários controles e cita uma curva não linear opcional, como cúbica em jogos de corrida — **[P]** [XInput](https://learn.microsoft.com/en-us/windows/win32/xinput/getting-started-with-xinput).
- Nas escalas dessa API, as constantes equivalem a ~**24,0%** (esquerdo, 7849/32767), ~**26,5%** (direito, 8689/32767) e ~**11,8%** (trigger, 30/255) — **[derivação dos valores em P]** [XInput](https://learn.microsoft.com/en-us/windows/win32/xinput/getting-started-with-xinput). São **constantes opcionais da API**, não medições dos controles atuais e não valem em outras escalas.
- Em 2013, um desenvolvedor citou 0,1-0,2 como faixa comum, mas usou 0,25 no exemplo. Ele viu ~0,25 num controle OUYA novo e ~0,1 num Xbox 360 novo. São observações isoladas — **[WF, Op]** [Sutphin](https://www.gamedeveloper.com/disciplines/doing-thumbstick-dead-zones-right).
- Outro desenvolvedor cita ruído de repouso de 0,05-0,15 em bons controles e usa 0,3 no exemplo. O valor alto é uma escolha de design, não a medida do ruído — **[WF, Op]** [Venturelli 2015](https://www.gamedeveloper.com/design/everything-i-learned-about-dual-stick-shooter-controls).
- Valores do fabricante são só um começo. Juckett recomenda visualizar dados de vários controles e usar dead zones internas e externas, remaps por controle e snapping suave perto dos eixos. Em sua fórmula, `high` é a **largura** da faixa externa, não o raio onde ela começa — **[WF, Op]** [Inversus](https://gamedeveloper.com/design/interpreting-analog-sticks-in-inversus).

**Formas e seus efeitos**
- Axial puxa a direção para os eixos e combina com movimento em tiles. Radial evita esse problema, mas salta ao cruzar o limiar; isso pode ser aceitável se só a direção importa. Scaled radial remove o salto. Uma dead zone em "bowtie" aumenta a tolerância de um eixo conforme o outro cresce e facilita manter linhas retas — **[WF, Op]** [Sutphin](https://www.gamedeveloper.com/disciplines/doing-thumbstick-dead-zones-right).
- O curso do stick é curto, e um movimento quase horizontal pode desviar na vertical. Dead zone em cruz, velocidade vertical ou diagonal menor e magnetismo podem ajudar, mas também interpretar mal a intenção — **[WF, Op]** [Jibb Smart 2019](https://gamedeveloper.com/design/why-not-just-use-thumbsticks-).
- **Spring-back:** ao voltar para (0,0), o stick passa por valores intermediários. Só atualize a direção acima de um limiar e **guarde o último ângulo válido**. Caso contrário, soltar o stick pode mudar a mira — **[P]** [Android, erros comuns](https://developer.android.com/games/sdk/game-controller/common-pitfalls).

**Curvas e turn acceleration**
- No Overwatch de 2017, o slider de smoothing ia até zero, sem aceleração gradual. Linear Ramp deixava a rotação proporcional ao stick × sensibilidade — **[Sec, atribuído a Tim Ford]** [Game Informer](https://gameinformer.com/b/news/archive/2017/04/13/overwatch-will-add-better-console-aiming-options-in-upcoming-patch.aspx). *Documento histórico, não a versão atual.*
- Um fórum descreve Dual Zone como lenta em "cerca de 90%" do curso e rápida perto da borda. **Não é fórmula oficial** — **[S, Op]** [fórum do Overwatch](https://us.forums.blizzard.com/en/overwatch/t/controller-settings-brief-guide-for-new-players/727561). *Aim Ease In* (curva) e *Aim **Assist** Ease In* são configurações diferentes.
- Guias descrevem as curvas de Call of Duty como Standard (power), Linear e Dynamic (S-curve invertida), sem fórmula oficial — **[S]** [Dot Esports](https://dotesports.com/call-of-duty/news/modern-warfare-aim-response-curve-types-explained).
- Guias dizem que o Apex permite ajustar dead zone, outer threshold, curva, extra yaw, ramp-up time e delay, mas **divergem sobre o efeito dos valores de ramp-up**. A página oficial não abriu — **[S, conflito não resolvido]** [Exputer](https://exputer.com/guides/settings/apex-alc/).
- A Insomniac ajustou Resistance 3 nesta ordem: câmera, aceleração/desaceleração e aim assist. Usou uma versão reduzida do jogo (mirar, zoom e atirar) e testes diários. Cenários: trocar alvo, alvo fora da tela, tracking, tracking em movimento e interferência do aim assist. O artigo não fornece valores universais — **[WF, resumo de palestra GDC 2012]** [Game Developer](https://gamedeveloper.com/design/gdc-2012-nailing-the-core-aiming-controls-of-i-resistance-3-i-).
- Um exemplo usa 12° **por frame a 60 fps**, ou **720°/s** — **[WF, Op; conversão minha]** [Venturelli](https://www.gamedeveloper.com/design/everything-i-learned-about-dual-stick-shooter-controls).

**Anti-dead zone**
- O Steam Input pode aumentar a saída mínima para compensar a dead zone do jogo. Se cancelar toda ela, **qualquer posição produz input** e o buffer do Steam passa a ser a dead zone efetiva. O documento também lista curvas Linear, Aggressive, Relaxed, Wide e Extra Wide — **[P]** [Steam Input, Source Modes](https://partner.steamgames.com/doc/features/steam_controller/input_source_modes).
- Usuários relatam drift ao exagerar e erro quando uma dead zone quadrada é tratada como radial — **[S, anedótico]** [fórum da Steam](https://steamcommunity.com/app/1675200/discussions/2/3761104682792152736).
- O template de câmera do Steam que converte trackpad em stick precisa de sensibilidade muito alta, **sem dead zone** e com curva linear. Se não for possível, a Valve sugere mouse/teclado — **[P]** [boas práticas do Steam Input](https://partner.steamgames.com/doc/features/steam_controller/steam_input_gamepad_emulation_bestpractices).

**Drift e diferenças entre sticks**
- Um potenciômetro usa contato móvel sobre uma trilha resistiva. Desgaste pode mudar a resistência e, portanto, a leitura neutra. Hall usa ímã e sensor sem esse contato resistivo — **[P do site, explicação técnica secundária]** [iFixit, espelho aberto](https://ts.ifixit.com/Wiki/Hall-Effect_Joysticks). Uma desmontagem de **um** controle Oculus com drift encontrou marcas no material resistivo e as associou ao uso normal. **Não mede frequência de falha** — **[Sec, caso único]** [Hackaday](https://hackaday.com/2023/04/12/autopsy-of-a-drifting-thumbstick-reveals-all).
- A SCUF recomenda a menor dead zone que pare o drift e descreve a calibração de neutro e alcance — **[S, vendor]** [SCUF](https://www.scufgaming.com/us/en/gaming/products/scuf-products/controller-calibration-dead-zones-and-stick-drift-explained/).
- Resultados por modelo mostram variação, mas vêm de **um laboratório sem validação independente** e só foram vistos na busca:
  - 8BitDo Ultimate 2 Bluetooth: erro circular de 5,7/5,9%, assimetria de 8,7/4,0% e ~630 passos — **[S]** [Gamepadla](https://gamepadla.com/8bitdo-ultimate-2-bluetooth-controller.html).
  - Machenike F1: erro circular de 0,2% e 4000 passos — **[S]** [Gamepadla](https://gamepadla.com/machenike-f1.html).
  - GuliKit Elves 2: assimetria de ~20% — **[S]** [Gamepadla](https://gamepadla.com/gulikit-elves-2.html).
  - Não são valores típicos.

### Inferences

#### 4.1 Pipeline e equações
Use uma ordem explícita, como: **valor bruto → centro/alcance por eixo → dead zone radial → curva → limite → velocidade → acceleration**. Descubra primeiro se firmware, driver, sistema ou remapper já aplicou parte dela.

Para `v=(x,y)`, `m=|v|`, raio interno `i` e **raio externo** `o`, com `0 <= i < o <= 1`:

| Forma | Equação | Bom uso | Problema |
|---|---|---|---|
| Axial sem rescale | `a' = 0 se abs(a)<i; senão a` | Eixos independentes, tiles | Cruz nos eixos e salto em `i` |
| Axial com rescale | `a' = sign(a)·clamp((abs(a)-i)/(o-i),0,1)` | Volante, acelerador, yaw/pitch separados | Ainda distorce direção diagonal perto do eixo |
| Radial simples | `v' = 0 se m<i; senão v` | Só direção, sem usar magnitude | Salta de 0 para ~`i` |
| Scaled radial | `t=clamp((m-i)/(o-i),0,1)`; `v'=(v/m)·f(t)`, ou 0 se `m=0` | Movimento e mira 2D | Exige centro e alcance razoáveis |
| Bowtie/cruz | Dead zone de um eixo cresce com a magnitude do outro | Manter reta | Pode apagar correções diagonais pequenas |

```text
stick_radial(x, y, inner, outer, f):
  m = hypot(x, y)
  se m <= inner: retornar (0, 0)
  t = limitar((m - inner) / (outer - inner), 0, 1)
  ganho = f(t)                # f(0)=0, f(1)=1, crescente
  retornar (x/m * ganho, y/m * ganho)
```
Valide `outer > inner`. Se `inner=0` e `m=0`, a primeira condição evita a divisão por zero.

**Checagem:** com `inner=0,24` e `outer=0,95`, entrada 0,24 gera 0. Entrada 0,25 gera ~0,014, não 0,25. Em 0,95 a saída é 1. Em (0,7; 0,7), o resultado é (0,707; 0,707), sem diagonal acima de 1. Esses valores só testam a fórmula.

- **Dead zone interna:** grande demais ignora intenções pequenas e atrasa o início aparente; pequena demais deixa passar ruído. **Dead zone externa** não reduz ruído do centro: ela permite chegar a 1 mesmo quando o stick não alcança o máximo. Escolha `outer` com base no **menor alcance confiável ao redor do círculo** após calibrar. Se for pequeno demais, o topo do curso fica igual.
- **Empilhamento:** se a plataforma aplicar 0,24 com rescale e o jogo aplicar mais 0,24, o input só começa em `0,24 + (1-0,24)·0,24 = 0,4224` do alcance original, ou **42,2%**. Se a primeira camada não fizer rescale, esse cálculo muda.
- **Hysteresis para ações digitais:** ative um pouco acima do limiar e desative abaixo de outro menor. Isso evita repetição quando o stick para na borda. Não use essa hysteresis em movimento analógico, porque criaria um salto.

#### 4.2 Curvas
- Defina `t` **depois da dead zone e do rescale**. Aplique `f` à magnitude para preservar a direção. Curvas por eixo distorcem a direção: com expoente 2, `(0,8; 0,4)` vira `(0,64; 0,16)` e o ângulo cai de ~26,6° para ~14,0°.

| Curva | Forma em 0-1 | Sensação e custo |
|---|---|---|
| Linear | `f=t` | Relação previsível; controle fino só pela sensibilidade |
| Power | `f=t^p`; `p>1` suaviza o centro e `0<p<1` o acelera | Com `p>1`, a inclinação no centro é 0 e na borda é `p`: mais precisão no início e menos no fim. Com `0<p<1`, a inclinação tende ao infinito no centro e amplia o ruído |
| Blend | `f=(1-a)t+a·t^p`, `0<=a<=1` | Mantém resposta linear no centro se `a<1`; troca gradual |
| S-curve | `f=t²(3-2t)`, um exemplo | Suave nas pontas e mais inclinada no meio; pode dificultar velocidades médias |
| Inverse S | Mais inclinada nas pontas e menos no meio | Dá controle nas velocidades médias, mas pode parecer nervosa no centro; não deve ter inclinação infinita |
| Dual zone | Por exemplo, `f=k·t/q` até `q`; depois, `k+(1-k)(t-q)/(1-q)`, com `0<q<1` e `0<k<1` | Precisão na faixa inicial e giro rápido no fim; uma quebra brusca na **inclinação** pode ser sentida mesmo com saída contínua |

- Confirme `f(0)=0`, `f(1)=1`, saída crescente e continuidade. Examine também a **inclinação**, não só o gráfico da saída. A granularidade do sensor aparece mais onde a curva é inclinada.
- **Ajuste nesta ordem:** dead zone → velocidade máxima por **grau/s** → curva → aceleração → assistência. Mudar a ordem confunde defeito de hardware, velocidade e assistência. Cada etapa pode exigir revisitar a anterior.
- Curvas diferentes para hip-fire e ADS podem ajudar, mas uma transição discreta muda a velocidade com o stick parado. Faça blend da velocidade em tempo real ou evite mudar a curva durante a ação.

#### 4.3 Diagonais e movimento
- Para input digital, normalize o vetor **só se seu tamanho passar de 1**; caso contrário, W+D é √2≈1,414 vezes mais rápido que W. Para analógico, limite o tamanho a 1, mas **não normalize sempre**: isso transforma uma leve inclinação em velocidade máxima.
- Gate físico circular não garante valores circulares. Alguns sticks podem informar algo próximo de (1,1) na diagonal. Verifique valores brutos antes de usar clamp ou remapear a borda. Um remap quadrado-circular pode acertar a borda e ainda mudar o centro.
- Em eixos independentes, como yaw e pitch, velocidades diferentes podem ser intencionais. Se a diagonal precisa ter a mesma velocidade angular total, limite o vetor **antes** de aplicar escalas diferentes aos eixos e teste o resultado em graus.

#### 4.4 Rate control, aceleração e tuning de mira
- Stick comum é **rate control**: `Δyaw = velocidade_yaw(t) · dt`, em °/s. Sensibilidade "5" não diz nada sem informar °/s, curva, ADS e FOV.
- Para aceleração constante `a` (°/s²) desde zero até `Vmax`, um giro `θ` leva `θ/Vmax + Vmax/(2a)` se `θ >= Vmax²/(2a)`. Caso contrário, leva `√(2θ/a)`. O cálculo não inclui frenagem ou latência. Exemplo: 180° a 360°/s, com aceleração de 1800°/s², leva **0,6 s**, contra 0,5 s sem rampa. É só um cálculo, não uma recomendação.
- Rampas facilitam movimentos pequenos, mas tornam o mesmo ângulo dependente do histórico. Isso atrapalha correções rápidas, reversões e memória motora. Defina separadamente aceleração, desaceleração, reversão, delay, extra yaw e quando zeram. Ao voltar à dead zone, parar logo reduz overshoot; desacelerar suaviza, mas continua a virar depois da soltura.
- Faça rampas em **°/s² e segundos**, nunca por frame. Para smoothing exponencial, use `alpha = 1-exp(-dt/tau)`. Compare a velocidade ao longo do tempo a 30, 60 e 120 fps. Mesmo com `alpha` correto, inputs e integrações amostrados em frames diferentes podem causar pequenas diferenças.
- Teste centro, tracking, flick, reversão, 180°, diagonais e ADS **sem aim assist**; só depois adicione assistência. A assistência pode esconder uma curva ruim ou uma dead zone grande. Meça erro angular, overshoot, tempo e correções, além de perguntar a preferência.

#### 4.5 Anti-dead zone
- Se o jogo destino usa **radial com rescale, raio `g`, sem curva**, a inversa é: `saída = 0` para input até o buffer `b`; acima dele, `t=(m-b)/(1-b)` e `saída=g+(1-g)t`, mantendo a direção. Há um salto intencional perto de `g` na **saída emulada**, mas, após a dead zone do jogo, a resposta volta a começar em zero.
- `g` e a **forma** precisam corresponder. Um valor alto transforma ruído em movimento; um valor baixo só compensa parte da dead zone. Compensação radial não cancela uma dead zone axial. Outer dead zone e curva do jogo também exigem inversão própria. Se você controla o jogo, corrija a dead zone na origem em vez de usar anti-dead zone.

#### 4.6 Drift e calibração
- **Um valor fixo falha porque mistura quatro problemas:** ruído, deslocamento do centro, erro de retorno após soltar e desgaste. Há também alcance diferente por direção, firmware e dead zones anteriores. Um centro pode estar estável mas deslocado; outro, centrado mas ruidoso. Uma única dead zone grande esconde ambos e reduz o controle.
- Para diagnosticar, registre várias **solturas naturais**, por direção, e várias pausas sem tocar. Compare mediana e dispersão **por eixo** com a nuvem 2D. Faça também círculos lentos, separados para os dois sentidos. Não use uma única leitura ao ligar o jogo.
- Para calibrar, use centro robusto e alcance por eixo ou direção, com limites de segurança; depois aplique a menor dead zone que cubra o resíduo e deixe margem. Guarde por dispositivo quando houver identificador confiável, permita reset e deixe o jogador testar ao vivo.
- **Não autocalibre enquanto alguém puder estar segurando o stick.** Uma inclinação leve e constante parece offset, e o jogo "aprende" a intenção como neutro. Prefira calibração explícita ou atualização cautelosa após várias solturas, com opção de desligar.
- Hall ou TMR não garantem centro perfeito: mola, gimbal, calibração e firmware ainda importam. Esconder defeito com dead zone também reduz a faixa útil. Mostre ao jogador quando o problema parecer físico.

### Gaps
- Não encontrei amostra grande e independente de erro central, desgaste ou circularidade dos controles. Os testes por modelo são pistas, não base para um padrão.
- Não encontrei fórmulas oficiais de Dual Zone, Call of Duty ou Apex. A página da EA falhou por timeout, e as descrições de ramp-up do Apex entram em conflito.
- Não encontrei evidência confiável sobre efeitos de temperatura ou tensão **nos sticks**. Alegações de vida útil conflitam (potenciômetro: 2 milhões ou 200-500 mil ciclos; Hall: 5-10 milhões; TMR: mais de 10 milhões), não têm método comparável e não devem ser usadas como fatos.
- A página principal do iFixit carregou vazia; li um espelho do site. Não abri a SCUF nem as páginas por modelo da Gamepadla. A documentação [thindx-xinput](https://docs.rs/thindx-xinput) **[S]** diz que controles de terceiros podem diferir, mas não a abri.
- A [palestra de Weihs na GDC 2013](https://gdcvault.com/play/1017942/Techniques-for-Building-Aim-Assist) exige login e não foi usada.

---

## 5. Mouse: sensibilidade, raw input, smoothing, aceleração e zoom

### Takeaway
Mouse relativo já fornece **deslocamento**. Some todos os counts e converta-os diretamente em ângulo, **sem multiplicar por `dt`**. Guarde a sensibilidade em °/count, mostre cm/360 e deixe explícito qual comportamento o zoom preserva. Nenhuma conversão preserva distância de 360°, tracking central e todos os flicks ao mesmo tempo.

### Cited Findings

**Raw input e APIs**
- `WM_MOUSEMOVE` depende da resolução da tela e inclui a aceleração (*ballistics*) do Windows. Isso combina com cursor, mas é inadequado para câmera em primeira pessoa. `WM_INPUT` lê dados do HID sem essa aceleração. O documento desaconselha DirectInput para mouse e teclado. Sua comparação entre 400 e 800+ DPI está datada — **[P, data não capturada]** [Microsoft, mouse de alta definição](https://learn.microsoft.com/en-us/windows/win32/dxtecharts/taking-advantage-of-high-dpi-mouse-movement).
- Dados RAWMOUSE não sofrem efeito da velocidade definida no Painel de Controle. O movimento pode ser **relativo ou absoluto**, portanto confira as flags — **[P]** [Microsoft, RAWMOUSE](https://learn.microsoft.com/en-us/windows/win32/api/winuser/ns-winuser-rawmouse).
- **Orientação divergente sobre controles:** o documento antigo do mouse recomenda XInput para controles, mas o atual recomenda GameInput para código novo. Para projetos novos, comece pela orientação atual e confirme a compatibilidade necessária — **[P]** [documento antigo](https://learn.microsoft.com/en-us/windows/win32/dxtecharts/taking-advantage-of-high-dpi-mouse-movement), [GameInput](https://learn.microsoft.com/en-us/gaming/gdk/docs/features/common/input/overviews/input-overview).

**Sensibilidade**
- Boudaoud et al. testaram **15 jogadores experientes de FPS** (11-34 anos, 14 homens) entre 0,225 e 7,2°/mm. Recomendações na internet variam 10 vezes ou mais. Resultados:
  - Tempo da tarefa: ajustes vizinhos entre **0,45 e 1,8°/mm (80 a 20 cm/360)** não diferiram de forma significativa.
  - Throughput: **todos** os ajustes vizinhos diferiram significativamente.
  - Muitos preferiram ~1,2°/mm (30 cm/360). Muitos foram melhores em um ajuste testado do que no próprio, embora a preferência costumasse estar na faixa ótima da pessoa.
  - A taxa de acerto tendeu a ser maior nas sensibilidades mais baixas, mas as diferenças de média só foram significativas contra 7,2°/mm.
  - Os autores explicam os resultados pelo trade-off entre velocidade e precisão — **[P, vendor; só targeting]** [Boudaoud, Spjut & Kim 2022](https://arxiv.org/pdf/2203.12050). Não abri a [versão de periódico](https://doi.org/10.1109/TG.2023.3293692).
- A relação usada no estudo equivale a `°/mm = 36/(cm/360)` — **[P]** [mesmo estudo](https://arxiv.org/pdf/2203.12050).
- Num exemplo histórico de 2019, Rainbow Six Siege usava `FOV modificado = FOV × modificador da mira` (ACOG 0,35; reflex 0,9), mas **outros modificadores para sensibilidade** (miras 1×: 0,6; ACOG: 0,35). Hip-fire usava delta × unidade × slider, **sem dt**. O artigo mostra calibração física por cm/360, um multiplicador ADS de 0-1 e maior precisão no slider. **Não representa a versão atual** — **[P, histórico]** [Ubisoft](https://www.ubisoft.com/en-us/game/rainbow-six/siege/news-updates/6kY6b5JByBY3P6vQWWinla).

**Zoom**
- Comunidades comparam métodos como distância de 360°, focal length/0%, monitor distance e viewspeed. Usuários dizem que nenhum iguala flicks para o alvo, flicks em ADS e tracking em ADS — **[S, Op]** [discussão](https://www.mouse-sensitivity.com/forums/topic/8464-conversion-method-concept-solving-for-the-missing-variable/), [calculadora de focal length](https://desmos.com/calculator/kiala2basq). Essas fontes **não validam** qual método é melhor.

**Aceleração e `dt`**
- Em pointing 2D desktop, a aceleração foi **3,3% mais rápida** que ganho constante e até 5,6% com alvos pequenos. Estudos anteriores encontraram prejuízo ou pouca diferença. **Não é evidência para mira em FPS** — **[S]** [Casiez et al. 2008, cópia](https://www.gwern.net/doc/design/2008-casiez.pdf).
- Desenvolvedores relatam mudança na velocidade da câmera com FPS e discutem o erro de multiplicar movimento do mouse por delta time — **[S, Op]** [Unreal](https://forums.unrealengine.com/t/mouse-look-speed-changes-with-framerate/481325), [Godot](https://forum.godotengine.org/t/why-do-so-many-people-scale-mouse-motion-input-with-delta/125221). O trecho indexado de um bug da Unity atribuía o problema ao mesmo erro, mas a página original sumiu — **[S, não verificável]** [Unity Issue Tracker](https://issuetracker.unity3d.com/issues/mouse-look-script-is-frame-rate-dependent-in-the-urp-template-project).

### Inferences

**Equação da câmera**
- `Δyaw = Σcounts_x × graus_por_count × multiplicador_contextual`; pitch usa sua própria escala e sinal. Counts são deslocamento: mover o mouse mais rápido gera mais counts no intervalo.
- `cm/360 = (360 / graus_por_count) / CPI × 2,54`. Exemplo: 800 CPI e 0,04°/count dão 28,575 cm/360. CPI anunciado pode não ser exato: **mova o mouse por uma distância conhecida, conte e verifique**. "DPI" e "CPI" são usados de forma parecida, mas CPI descreve melhor os counts.
- Mostre cm/360 e °/mm, deixe editar valores finos e digitar números. Passos grandes podem pular o ajuste desejado. eDPI (CPI × sensibilidade) só compara configurações no **mesmo jogo e escala**; cm/360 compara distância física, mas não FOV, aceleração ou tracking percebido.

**Por que multiplicar por `dt` está errado**

| Dado | Natureza | Conversão |
|---|---|---|
| Delta do mouse | Counts acumulados, deslocamento | × °/count, **sem dt** |
| Stick para câmera | Fração que comanda velocidade | × °/s × dt |
| Gyro | Velocidade angular em °/s | × sensibilidade × dt real da amostra |
| Posição do toque relativa | Pixels deslocados | Converter para mm/dp e depois graus, **sem dt** |

- Com a mesma passada, `Δθ = counts·k·dt` gera cerca de **4 vezes mais rotação a 30 fps que a 120 fps**. Se o frame time varia, a sensibilidade também varia durante o gesto. Um multiplicador como 60 só esconde o erro a 60 fps.
- Pode-se converter `counts/dt` em velocidade **para calcular aceleração ou um limite**. Depois, `velocidade × dt` precisa voltar a gerar deslocamento. O erro é aplicar o segundo `dt` sem a divisão correspondente. Limite de velocidade descarta movimento e altera cm/360, então só use quando for intencional.

**Perdas comuns**
- Some todas as mensagens antes de ler. Polling de 1000 Hz pode produzir cerca de 16-17 amostras por frame a 60 fps; usar só a última perde o restante.
- Acumule frações em float ou guarde o resto. Arredondar cada evento pode apagar movimentos lentos. Reduza ângulos para um intervalo estável sem apagar a precisão do delta.
- Não leia o mesmo movimento por raw input **e** API de cursor. Separe também UI absoluta e câmera relativa. Ao prender ou soltar o cursor, descarte só o delta artificial de recentralização.
- Raw input evita a aceleração do sistema, mas não filtros de sensor, firmware, driver ou do jogo. Também não corrige o atraso do loop.

**Smoothing e aceleração**
- **Smoothing troca ruído por atraso.** Média móvel de `N` amostras tem atraso de grupo `(N-1)/2` amostras. Filtro exponencial de primeira ordem tem atraso em regime de cerca de `tau` para movimento de velocidade constante. Use tempo, não uma quantidade fixa de frames, ofereça opção desligada e preserve o deslocamento total. Pare de aplicar o resto somente se a regra de parada for intencional.
- **Aceleração** muda o ganho com a velocidade da mão. Pode unir microajustes e giros grandes com pouco espaço, mas a mesma distância passa a gerar ângulos diferentes. Calcule velocidade com timestamps reais e teste vários polling rates. Dividir por timestamps quantizados pode criar picos; um estimador curto reduz picos, mas também reage mais tarde. Ofereça desligar, informe a curva e limite o ganho.
- Aceleração por frame, sem tempo, muda com FPS e polling. Faça replay da mesma trajetória física para verificar.

**Conversão de zoom: escolha o que preservar**

Para `H` (FOV de hip-fire) e `Z` (FOV de zoom) no **mesmo eixo**, seja `s = sens_zoom/sens_hip`:

| Objetivo | Razão `s` | Preserva | Perde |
|---|---|---|---|
| Mesma distância física para girar | `1` | cm/360 e ângulo mundial | Velocidade aparente no zoom |
| **Focal length / 0%** | `tan(Z/2)/tan(H/2)` | Velocidade na tela **perto do centro** | cm/360 e flicks afastados |
| Match em fração `d` da meia-tela, `0<d<=1` | `atan(d·tan(Z/2))/atan(d·tan(H/2))` | Distância da mão para chegar ao ponto escolhido | Outros pontos da tela e 360° |
| Borda da tela, `d=1` | `Z/H` | Distância até a borda no eixo escolhido | Centro e outros pontos |
| Multiplicador livre | Valor do jogador | Preferência | Sem garantia geométrica |

Todas supõem **projeção em perspectiva retilínea**, FOV na mesma unidade e mesmo eixo. `d=0` é o limite da fórmula de atan, igual à razão de tangentes.

| FOV horizontal, hip → zoom | 360° | 0% | 50% (`d=0,5`) | 100% |
|---|---|---|---|---|
| 90° → 60° | 1 | 0,577 | 0,606 | 0,667 |
| 90° → 30° | 1 | 0,268 | 0,287 | 0,333 |
| 90° → 15° | 1 | 0,132 | 0,142 | 0,167 |

- FOV vertical e horizontal **não são intercambiáveis**. Com aspect ratio `A`, `tan(FOVh/2)=A·tan(FOVv/2)`. Como a conversão 0% usa razão de tangentes, dá o mesmo resultado nos dois eixos se o aspect ratio não mudar. Com `d>0`, a conversão depende do eixo e do ponto. "Monitor distance" também precisa dizer se `d` usa meia largura, meia altura ou outro eixo.
- Durante a transição, **recalcule a partir do FOV renderizado atual** para preservar a regra escolhida. Trocar a sensibilidade no primeiro frame e o FOV ao longo da animação cria um período desigual. Se a arma ampliar só uma parte da tela, escolha entre FOV principal e da mira e explique o resultado. Teste também aspect ratio e FOV dinâmico.
- Ofereça padrão coerente, ajuste por zoom e a possibilidade de copiar valores em cm/360. Isso aceita objetivos diferentes sem esconder a escolha.

### Gaps
- Não encontrei comparação revisada por pares dos métodos de zoom. O guia do mouse-sensitivity.com deu **403**, e discussões e calculadora só foram vistas em **[S]**. Equações e tabela são derivações geométricas.
- Não encontrei estudo **em FPS** sobre aceleração ou smoothing do mouse. Casiez só foi visto em resumo e trata de desktop 2D.
- Boudaoud et al. não avaliam giros rápidos de 180°, iniciantes ou pouco espaço. **30 cm/360 não é um padrão universal.**
- A página da Unity sumiu e não confirma mais o caso. Os fóruns só mostram que o problema foi relatado.

---

## 6. Gyro: espaços, calibração, ratcheting, filtros e combinação com stick

### Takeaway
Gyro se comporta melhor como **mouse de velocidade angular**: calibre o bias, converta os eixos no espaço adequado, integre com o tempo real e some ao stick. Espaço, smoothing, tightening e desligamento dependem do aparelho e da postura. A maior parte das recomendações vem de um especialista que também desenvolve essas ferramentas, não de comparação independente.

### Cited Findings

**Modelo básico**
- Calibre a velocidade angular em °/s, aplique sensibilidade e `dt`, sem filtro obrigatório. Escala **1:1** gira a câmera no mesmo ângulo do controle. O autor recomenda permitir até pelo menos 10. Em cursor 2D, sensibilidade 1 no JoyShockMapper significa **uma volta completa do controle por largura de tela**; não é a mesma escala da câmera 3D — **[WF, Op, especialista]** [GyroWiki, parte 1](http://gyrowiki.jibbsmart.com/blog:good-gyro-controls-part-1:the-gyro-is-a-mouse).
- Ele recomenda faixa mínima de 0-10 em passos de 0,1; 0,5 é grosseiro. Diz que 4-5 são ajustes comuns. **São recomendações dele, não resultado de estudo** — **[WF, Op]** [Absolute Basics](https://gamedeveloper.com/design/the-absolute-basics-of-good-gyro-controls).

**Calibração**
- Calcule a média de amostras **com o controle parado** e subtraia-a como bias. Permita recalibrar a qualquer momento. Autocalibração pode confundir mira lenta com repouso, então precisa poder ser desligada — **[WF, Op]** [GyroWiki, parte 1](http://gyrowiki.jibbsmart.com/blog:good-gyro-controls-part-1:the-gyro-is-a-mouse).
- Em 2023, a Sony enviou uma mudança no tratamento de bias do gyro ao driver Linux hid-playstation. Uma patente diz que temperatura, idade e tensão podem afetar o bias. **Nenhuma das duas fontes mede quanto isso afeta controles atuais** — **[S]** [patch no Linux](https://lore.kernel.org/linux-input/20230106015910.3031670-5-roderick.colenbrander@sony.com/), **[S]** patente [US 9471539](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9471539).

**Ratcheting**
- **Ratcheting** desliga a mira temporariamente para reposicionar o controle, como levantar um mouse. O autor acha que isso ajuda mais do que recentralizar a câmera. Opções: botão que desliga, desligar quando o stick direito sair da dead zone ou ativar gyro só na mira. Ele também recomenda oferecer roll no lugar de yaw — **[WF, Op]** [Absolute Basics](https://gamedeveloper.com/design/the-absolute-basics-of-good-gyro-controls).
- Desligue o gyro **no press, não no release**. Pode haver botão dedicado, botão pouco usado ou stick direito. O autor prefere não combinar gyro com aim assist; é opinião, não resultado medido — **[WF, Op]** [GyroWiki, parte 1](http://gyrowiki.jibbsmart.com/blog:good-gyro-controls-part-1:the-gyro-is-a-mouse).

**Espaços**

| Espaço | Como funciona | Vantagem | Limite |
|---|---|---|---|
| **Local** | Yaw e pitch nos eixos do aparelho; pode oferecer roll para yaw | Simples e sem erro de gravidade. O autor recomenda para **handhelds** | Muda com o ângulo em que se segura o aparelho |
| **World** | Yaw em torno da gravidade; pitch projetado na horizontal, reduzido quando o controle está de lado | Direção ligada ao mundo, mesmo com postura diferente | Depende da gravidade. Com erro de 10°, o autor estima ~17,4% de erro de deslocamento; pode funcionar mal com o jogador reclinado |
| **Player** | Pitch local; yaw combina yaw e roll segundo a gravidade | Aceita várias posturas e não leva erro de gravidade ao pitch. O autor, **criador do método**, recomenda para controles separados | Relaxamento é uma escolha; gravidade ainda afeta parte do yaw |
| **Lean** | Roll vira yaw | Pode combinar com o hábito do jogador | O autor diz que poucas pessoas preferem |

Fonte da tabela: **[WF, Op, autor do player space]** [Player Space e alternativas](http://gyrowiki.jibbsmart.com/blog:player-space-gyro-and-alternatives-explained).

- No player space, `worldYaw` usa as componentes de yaw e roll ao longo da gravidade. A saída é `sign(worldYaw) × min(|worldYaw|×k, length(yaw, roll))`, e o pitch local continua separado. `k=1,15`, `1,41` e `2` dão saída total em ±30°, ±45° e ±60°; o JoyShockMapper usa 2 — **[WF, Op]** [Player Space e alternativas](http://gyrowiki.jibbsmart.com/blog:player-space-gyro-and-alternatives-explained).
- O filtro simples de gravidade gira a estimativa anterior pelo inverso do gyro e aproxima cerca de **2% por frame** do acelerômetro — **[WF, Op]** [mesma fonte](http://gyrowiki.jibbsmart.com/blog:player-space-gyro-and-alternatives-explained).

**Smoothing e tightening**
- Para o autor, o tremor da mão costuma importar mais que o ruído do gyro. Num exemplo, média simples de 16 amostras deixa a mira imprecisa. Um único limiar ainda pode deixar input preso no buffer, por isso **continue processando o buffer com zero** depois de sair da faixa suavizada. Com dois limiares, a mistura muda aos poucos. Ele costuma usar `t1=t2/2` — **[P, Op]** [Soft tiered smoothing](http://gyrowiki.jibbsmart.com/blog:tight-and-smooth:soft-tiered-smoothing).
- **Tiered smoothing:** `w = clamp((|ω|-t1)/(t2-t1),0,1)`; saída = `ω·w + smooth(ω·(1-w))`. Só a parte lenta ganha atraso. O exemplo de **5°/s vale para uma configuração 2D** — **[WF, Op]** [GyroWiki, parte 1](http://gyrowiki.jibbsmart.com/blog:good-gyro-controls-part-1:the-gyro-is-a-mouse).
- **Tightening:** se `|ω|<T`, saída = `ω·|ω|/T`; caso contrário, saída = `ω`. Não acrescenta atraso de smoothing, mas reduz movimentos lentos. O exemplo usa T=5°/s, também no contexto 2D. Um corte brusco pode impedir tracking lento; dois limiares suavizam a transição. Ordem sugerida: **calibração → smoothing → tightening → aceleração e sensibilidade** — **[WF, Op]** [GyroWiki, parte 1](http://gyrowiki.jibbsmart.com/blog:good-gyro-controls-part-1:the-gyro-is-a-mouse).
- A aceleração de exemplo sobe de 1× para 2× entre 0 e 75°/s. **Não é um padrão** — **[WF, Op]** [mesma fonte](http://gyrowiki.jibbsmart.com/blog:good-gyro-controls-part-1:the-gyro-is-a-mouse).

**Flick stick**
- Depois de um limiar de 0,9, o ângulo do stick define uma virada com ease-out em 0,1 s (0,2 s pareceu lento ao autor). Com o stick inclinado, a mudança de ângulo, corrigida em ±π, gira a câmera diretamente. Só pequenas mudanças passam por tiered smoothing, com faixa de exemplo de ~0,05-0,1; o buffer é zerado ao soltar. Use margem no limiar e **some o resultado ao gyro**. Implementado no jogo, não exige calibrar a conversão para mouse — **[WF, Op]** [GyroWiki, parte 2](http://gyrowiki.jibbsmart.com/blog:good-gyro-controls-part-2:the-flick-stick).

### Inferences

**Pipeline conceitual**
```text
para cada amostra (t, omega_bruto):
  dt = t - t_anterior                     # tempo do sensor, com validação
  omega = omega_bruto - bias
  atualizar gravidade se o espaço precisar
  omega2 = converter para local, world ou player
  omega2 = smoothing_opcional(omega2, dt)
  omega2 = tightening_opcional(omega2)
  se gyro_ativo: angulo_gyro += omega2 * sensibilidade * dt

no frame:
  angulo_total = angulo_gyro + angulo_stick + angulo_mouse
  aplicar angulo_total uma vez; zerar contribuições consumidas
```
- Verifique **unidade e sinal** antes do tuning. Se o sensor informar rad/s, multiplique por `180/π` para obter °/s. Usar uma amostra repetida ou integrar o valor do frame por um `dt` errado muda a rotação total. Se o driver já integrar ou fundir dados, não integre de novo.
- Trate primeira amostra, duplicatas, lacunas e retorno do sleep. Um `dt` enorme na volta pode virar a câmera. Guarde a lacuna, mas não invente rotação com a última velocidade. Processe amostras intermediárias em ordem quando o dispositivo as fornecer.
- Defina os eixos a partir da plataforma: yaw, pitch e roll podem trocar de nome ou sinal com a orientação. Gire cada eixo isoladamente e depois vire a tela. Não misture eixos do aparelho com os da tela em landscape.

**Calibração**
- Bias constante `b` gera drift aproximado de `b × sensibilidade × tempo`. Por exemplo, 0,1°/s com sensibilidade 4 gera **0,4°/s**, ou 24° em um minuto. É um cálculo, não uma medida típica.
- Peça para apoiar o controle, verifique a dispersão e mostre erro se ele se mover. Só substitua a calibração anterior após validar a nova. Depois teste parado e em **movimento lento e constante**. Um limite de movimento muito baixo rejeita hardware ruidoso; um alto aceita mira lenta como bias.
- Bias, tremor, ruído, filtro e cálculo da gravidade exigem correções diferentes. Aumentar tightening para esconder bias também apaga mira intencional. Autocalibração deve reagir devagar, indicar quando atua e poder ser desligada.

**Filtros**
- O player space atinge saída total em `±arccos(1/k)`: ~29,6° para 1,15, ~44,8° para 1,41 e 60° para 2. Isso confirma os valores arredondados acima. `k<1` reduz a saída até no melhor ângulo; `k` deve ser pelo menos 1 nessa regra.
- **"2% por frame" depende do FPS.** A constante de tempo equivalente `tau = -dt/ln(1-0,02)` é ~0,825 s a 60 Hz e ~0,198 s a 250 Hz. Escolha `tau` e use `alpha=1-exp(-dt/tau)`. Aceleração da mão também afeta o acelerômetro, então reduza ou rejeite a correção quando sua magnitude estiver longe da gravidade esperada.
- Smoothing atrasa; tightening muda a amplitude. Use o primeiro para oscilação rápida e o segundo para pequenos tremores, sempre de forma opcional. Ajuste em **ângulo do controle** e depois verifique a **amplificação final** com a sensibilidade e o zoom. Uma escala alta amplia o mesmo tremor.
- Um limiar global pode deixar a mira lenta em um controle e tremida em outro. Teste microcorreção, tracking lento, flick e parada. Compare também todos os filtros desligados.

**Ratcheting e combinação**
- Modos possíveis: sempre ligado, hold para ligar, hold para desligar, toggle, só em ADS, toque num sensor ou stick ativo desliga. Cada um ocupa um dedo ou cria um modo. Se desligar com stick ativo, use hysteresis e teste correções simultâneas, porque **essa opção impede a soma**. Para quem quer os dois ao mesmo tempo, mantenha ambos ligados.
- Ao desligar, pare imediatamente ou deixe o buffer terminar de forma controlada; teste a sensação. Ao religar, zere o tempo acumulado. Não use o ângulo absoluto do controle desde a pausa, porque isso criaria um salto. Se o botão de ratchet também tiver tap, a espera para decidir pode gerar rotação indesejada.
- Stick para mover muito e gyro para corrigir é uma divisão natural. **Some os ângulos em graus** após aplicar suas regras separadas. Normalizar stick e gyro como um único vetor faria um reduzir o outro. Aplique aim assist só de forma explícita e teste-o com gyro; se ele puxar contra a mão, reduza, adapte ou ofereça desligar.
- Se ADS ativa gyro, o primeiro movimento pode coincidir com a mudança de FOV. Teste sensibilidade durante a transição, não só no fim. Pausar, recentralizar, trocar orientação ou perder foco deve limpar velocidades, buffers e tempo do sensor sem apagar a calibração válida.
- Para handheld, comece por local e teste inclinado, em pé, deitado e com a tela girada. Para controle separado, compare local e player. Escolha pela postura e pelo teste, não por uma regra absoluta. Forneça eixo, inversão horizontal e vertical e escala separada quando fizer sentido.

### Gaps
- Não encontrei comparação independente de espaços, smoothing, tightening, limiares, modos de ratchet ou combinação com stick. A maior parte vem do GyroWiki e do mesmo especialista.
- Não encontrei medições independentes do ruído ou bias de gyro em controles atuais. A patente e o patch não dão a magnitude do efeito. Só vi as duas em resultados de busca; **não as abri**.
- Os exemplos de 5°/s, 75°/s, 0,9 e 0,1 s são escolhas do autor e dependem da escala. Não os use como padrões.
- Não verifiquei a ordem de processamento, os eixos ou os filtros dos drivers de cada plataforma. Confirme-os no hardware e na API do projeto.

---

## 7. Toque: controles virtuais, alvos, multitouch, gestos e conforto

### Takeaway
Uma cópia do gamepad na tela combina **oclusão, falta de referência tátil e disputa pelos polegares**. Primeiro reduza e redesenhe as ações; depois use grandes áreas de toque, posse por finger ID, dimensões físicas e cancelamento explícito. Guias de UI ajudam como ponto de partida, mas faltam testes para jogos em landscape.

### Cited Findings

#### 7.1 Layout e controles virtuais
- A Apple recomenda controles frequentes de pelo menos **44×44 pt** e menos importantes de pelo menos **28×28 pt**. Botões frequentes devem ficar perto dos polegares, mas **fora das áreas de movimento e câmera**; menus vão no topo. Respeite safe areas, Home indicator e Dynamic Island. O estado pressionado precisa aparecer ao redor do dedo, com som e haptic — **[P, orientação de plataforma]** [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/game-controls).
- A Apple recomenda movimento à esquerda e câmera à direita, com **as maiores áreas de input possíveis**. O stick virtual deve **surgir onde o polegar toca**. Para câmera, use pan direto em vez de stick virtual. Quando funcionar, permita tocar diretamente nos objetos do jogo — **[P]** [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/game-controls).
- Uma sessão da WWDC 2026 sugere agrupar controles, somar safe-area insets, deixar o centro livre e usar áreas de meia tela, porque não se sente a borda do controle. Também sugere câmera relativa, combinar L1+R1, usar hold-drag-release para mirar e atirar e remover controles indisponíveis. Os valores de demonstração (corrida com magnitude >0,8 em Dredge e menu que fecha após 3 s) **não são regras** — **[WF, P, plataforma]** [WWDC26, sessão 358](https://developer.apple.com/videos/play/wwdc2026/358/).
- Outra apresentação da Apple põe ações simultâneas em **lados opostos**, porque a conversão direta de L2/R2 não funciona bem. Recomenda brilho fora do botão; haptic e som para press, release e ação; e teste no aparelho. Em jogos vistos de cima, sugere avaliar tap-to-move, pinch para zoom e pan com inércia — **[WF, P, plataforma]** [Meet with Apple 243](https://developer.apple.com/videos/play/meet-with-apple/243/).
- O autor do plugin de joystick do Phaser defende origem no toque e área de ativação limitada — **[S, Op]** [Phaser](https://phaser.io/news/2025/12/i-built-the-best-virtual-joystick-for-phaserjs). Uma discussão recomenda grandes áreas invisíveis e o mesmo finger ID ao deslizar — **[S, Op]** [fórum da Unity](https://discussions.unity.com/t/touch-screens-and-mobile-controls/502467). Uma patente descreve o polegar se afastando do stick fixo, **sem provar frequência nem desempenho** — **[S]** [US 9937416](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9937416).

**Estudos de jogos. Compare só dentro da tarefa testada:**

| Estudo | Resultado | Por que não generalizar |
|---|---|---|
| [Zaman, Natapov & Teather 2010](https://www.csit.carleton.ca/~rteather/pdfs/fp2010.pdf) **[P-abs]** | iPhone: **150% mais mortes**. Nintendo DS: **42% mais rápido**. Aprender no iPhone foi mais difícil; houve preferência por botões físicos | Um jogo, aparelhos antigos, muitas diferenças além do tato |
| [Baldauf et al. 2015](https://publications.ait.ac.at/en/publications/investigating-on-screen-gamepad-designs-for-smartphone-controlled/) **[P-abs]** | Botões direcionais exigiram mais atenção, mas foram precisos em tarefas de direções limitadas. D-pad e joystick foram parecidos, mas favoreceram drift do polegar e inputs involuntários. O stick floating reduziu olhares ao telefone; tilt não foi preciso nem rápido o bastante | O jogo estava em **outra tela** |
| [Teather et al. 2017](https://www.csit.carleton.ca/~rteather/pdfs/ec2017.pdf) **[P]** | Em dual-stick, touch foi melhor; movimento por tilt foi comparável, mas mira por tilt atrapalhou a navegação. Relata oclusão, falta de tato e erros ou deslizes | Um desenho de jogo e implementação |
| [HCII 2022](https://www.yorku.ca/mack/hcii2022a.pdf) **[P-abs]** | 12 pessoas. Em seguir um caminho, botões reduziram o movimento fora da rota em 84-95% contra soft joystick, tilt e dual soft joystick. Tilt foi 2,8% mais rápido que botões. Botões foram os mais confortáveis, mas tilt foi chamado de melhor e mais promissor | Tarefa, conforto e preferência não apontam para a mesma opção |
| [Teather & MacKenzie 2014](https://www.csit.carleton.ca/~rteather/pdfs/IE2014.pdf) **[P-abs]** | Controle por **posição ou velocidade** importou mais que touch ou tilt. Posição permitiu chegar a cerca do dobro do nível; velocidade teve ~40% mais erros | Jogo tipo Pong. Só sustenta câmera por arrasto por analogia |

#### 7.2 Precisão, tamanho e alcance
- O Google recomenda alvos de pelo menos **48×48 dp**, separados por **8 dp ou mais**, e associa 48 dp a ~9 mm. Recomenda **7-10 mm** e diz que a área de toque pode ultrapassar o ícone. Se aumentar as áreas causar sobreposição, é preciso rever o layout. É orientação **geral de acessibilidade**, não teste de jogos — **[P]** [Google](https://support.google.com/accessibility/android/answer/7101858?hl=en).
- No Android, 1 dp equivale a cerca de 1 pixel a 160 dpi. Um gesto de **16 px** equivale a 2,5 mm a 160 dpi, mas 1,7 mm a 240 dpi; por isso, um valor fixo em px muda a sensibilidade. O Android recomenda definir em dp e converter com a API — **[P]** [densidades de tela](https://developer.android.com/training/multiscreen/screendensities).
- Parhi, Karlson & Bederson estudaram **20 pessoas destras**, com o polegar da mão que segurava um **PDA de 8,9 cm (3,5")**:
  - Testaram 3,8-11,5 mm em taps isolados e 5,8-13,4 mm em sequências, com 0 mm entre bordas no teste em série.
  - Recomendaram **9,2 mm em tarefas isoladas e 9,6 mm em série**.
  - Erro não diferiu significativamente a partir de 9,6 mm nos taps isolados e 7,7 mm em série, **mas alvos maiores continuaram mais rápidos**.
  - Os toques desviaram para a direita na coluna direita e para cima na linha inferior. O centro foi mais confortável, e os cantos superior esquerdo e inferior esquerdo, os menos confortáveis. A posição não teve efeito significativo em tempo ou erro.
  - **Não simula dois polegares em landscape** — **[P]** [PDF](https://www.telerik.com/docs/default-source/blogs-docs/parhi-mobilehci06-pdf), [página da Microsoft](https://www.microsoft.com/en-us/research/?p=155150).
- A NN/g arredonda as conclusões para pelo menos **1 cm × 1 cm**, recomenda mais em contextos difíceis e destaca que espaço não corrige alvo pequeno demais — **[Sec]** [NN/g, 2019](https://www.nngroup.com/articles/touch-target-size/). Um resumo de busca cita cerca de 2 mm de espaço mínimo, mas não confirmei isso na página — **[S, não confirmado]** [mesma página](https://www.nngroup.com/articles/touch-target-size/).
- **Fat finger não explica tudo:**
  - O modelo de Holz & Baudisch explicou 67% da imprecisão normalmente atribuída ao dedo por fatores como postura e pessoa — **[P-abs]** [Generalized Perceived Input Point Model](https://siplab.org/projects/Generalized_Perceived_Input_Point_Model).
  - Para conter **95% dos toques** em laboratório, o alvo redondo estimado foi de **15,0 mm** num touchpad comum e 5,4 mm num dispositivo hipotético que compensasse ângulos do dedo e usuário. O artigo também reúne mínimos anteriores de 10,5, 11,5 e 26 mm, atribuindo a divergência às condições. **5,4 mm não vale para celulares comuns** — **[P]** [paper de 2010](https://static.siplab.org/papers/chi2010-generalized_perceived_input_point_model.pdf).
  - Num estudo de 2011, as pessoas miraram com pontos visíveis no **topo do dedo**, criando parallax. O modelo projected-center reduziu o erro médio de 4 para 1,6 mm no experimento — **[P-abs]** [Understanding Touch](https://siplab.org/projects/Understanding_Touch).
- Um modelo de alcance usa tamanho da tela, da mão e posição do indicador, testado com 20 pessoas — **[S]** [Bergstrom-Lehtovirta & Oulasvirta 2014](https://researchr.org/publication/Bergstrom-LehtovirtaO14).
- Em portrait, 30 participantes foram divididos entre três grips. O botão inferior direito ficava perto do polegar direito em todos; o superior direito, longe. O abstract informa ausência de diferença significativa de tempo nesses dois botões, mas **não deixa claro se a comparação é entre grips ou entre botões**. No superior esquerdo, o grip com apoio da outra mão foi mais rápido que o de uma mão. Com toda a tela clicável, não houve diferença significativa entre grips. **Não avaliou landscape com ação contínua dos dois polegares** — **[P-abs]** [Chiu & Chen 2026](https://doi.org/10.54941/ahfe1008055).
- Outro trabalho analisa alcance com uma mão em jogos e anúncios. Ele questiona controles de difícil alcance, inclusive os usados para manter anúncios visíveis, e investiga seus possíveis riscos. O abstract **não prova** lesão nem define uma zona segura para dois polegares — **[P-abs]** [estudo AHFE](https://openaccess.cms-conferences.org/publications/book/978-1-964867-13-7/article/978-1-964867-13-7_13).
- Há pesquisa em gamepads que movem ou redimensionam botões com base no uso, mas não obtive tamanhos de efeito — **[S]** [SBGames 2014](https://sbgames.org/sbgames2014/papers/computing/full/402-computingfullpages.pdf), [IFIP](https://dl.ifip.org/IFIP-LNCS/hal-01758427v1).

#### 7.3 Multitouch, gestos e cancelamento
- No Android, o **índice do pointer pode mudar**, mas o **ID permanece enquanto ele estiver ativo**. POINTER_DOWN e POINTER_UP indicam dedos extras; MOVE pode trazer todos os dedos. **CANCEL encerra o gesto inteiro para todos** — **[P]** [Android, multitouch](https://developer.android.com/develop/ui/views/touch-and-input/gestures/multi).
- MOVE pode incluir amostras históricas, e o app deve tolerar uma sequência inesperada — **[P]** [MotionEvent](https://developer.android.com/reference/android/view/MotionEvent).
- Valores **padrão de implementação** no espelho do AOSP:
  - Tempo em ms: tap timeout 100; double tap 300 (mínimo 40); long press 400; multi-press 300; estado pressionado 64.
  - Distância em dp: touch slop 8; double-tap touch slop 8; double-tap slop 100; paging slop 16; edge slop 12. Fling usa 50-8000 dp/s.
  - Um espelho pode estar desatualizado, e fabricante ou configurações podem mudar os valores. **São para UI, não para jogos** — **[P]** [código AOSP](https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/master/core/java/android/view/ViewConfiguration.java). Para gestos padrão, consulte os valores do aparelho em runtime com ViewConfiguration — **[S]** [API](https://developer.android.com/reference/android/view/ViewConfiguration).
- O reconhecedor de long press do iOS usa duração e movimento permitidos. Mover demais faz o gesto falhar — **[P]** [Apple](https://developer.apple.com/documentation/uikit/uilongpressgesturerecognizer).
- O iOS pode cancelar toques durante uma interrupção, e o app deve limpar o estado — **[P]** [touchesCancelled](https://developer.apple.com/documentation/uikit/uiresponder/touchescancelled(_:with:)).

#### 7.4 Touch-first, automação e conforto
- *Mikey Shorts* reduziu o movimento ao eixo horizontal, tornou fases mais tolerantes e priorizou flow em vez de precisão de console — **[P, Op, relato do desenvolvedor]** [Kang 2013](https://gamedeveloper.com/design/mikey-shorts-a-case-study-of-optimizing-controls-for-mobile-platformers).
- Um artigo sobre FPS mobile diz que auto-shoot, aim assist e auto-crouch reduzem a carga. Seu exemplo histórico, Modern Combat 5, permite mover, redimensionar e mudar a transparência do HUD — **[P, Op]** [UX de FPS mobile](https://www.gamedeveloper.com/game-platforms/ux-deep-dive-painful-reality-of-building-fps-experiences-on-mobile-part-1).
- Um estudo de 2012 encontrou dificuldades de mira e tracking em três shooters para iPod Touch — **[S]** [Hynninen](https://trepo.tuni.fi/handle/10024/84053). Um devlog diz que auto-fire reduz taps repetidos e preserva decisões — **[S, Op]** [GameDev.net](https://gamedev.net/blogs/entry/607-designing-touch-combat-without-overloading-the-pla/). **Nenhum é estudo controlado de auto-fire.**
- Em um experimento, 12 voluntários jogaram Subway Surfers por 30 min. A frequência mediana do EMG caiu significativamente aos 10 min no extensor curto do polegar e aos 20 min no abdutor curto. O desconforto aumentou aos 30 min. Os autores sugerem menos de 20 min e mencionam possível lesão crônica com uso contínuo. **O estudo curto, de um único jogo de swipe, não prova lesão crônica nem limite seguro** — **[P-abs]** [estudo de EMG](https://pmc.ncbi.nlm.nih.gov/articles/PMC7045664).
- Testes antigos deram 114 ms para o Galaxy S4 (2013) e 46 ms para o HTC One M8, numa medição posterior. **São históricos e podem não seguir o mesmo método** — **[S]** [PhoneArena](https://www.phonearena.com/news/Funky-metrics-HTC-One-M8-has-the-fastest-46ms-phone-display-touch-response-time-so-far_id54887).

### Inferences

**Três tipos de stick: defina os termos no projeto**

| Tipo | Origem e base | Ajuda | Custo |
|---|---|---|---|
| **Fixed** | Origem visível e fixa | Posição previsível, rápida de explicar, deixa área livre | O polegar perde o centro sem tato; mãos e grips variam |
| **Floating** | Origem onde o dedo toca; permanece até soltar | Não exige acertar o centro e tolera variação de grip | Pode começar perto da borda; cada toque cria outro centro; exige regra de área |
| **Dynamic / follow** | Como floating, mas a base segue após passar de um raio | Evita que o polegar saia do alcance e facilita reversão | A referência muda; perde-se parte da memória de distância, e seguir cedo demais parece drift |

- "Dynamic" às vezes quer dizer apenas "floating". Sempre descreva **quando a base nasce, se ela se move e o que acontece na borda**. Aplique os princípios da seção 4, mas como esse stick não tem ruído do potenciômetro, use uma dead zone interna baseada no tremor e na intenção.
- Para base dinâmica: se `d=|p-base| > R`, faça `base = p - normalizar(p-base)·R`, com `R` em unidades físicas. A saída continua em 1 e a distância para reverter não cresce. Um limite geométrico pode evitar que a base cubra botões. Compare acertos, reversões, inputs involuntários e aprendizado entre as três opções.
- Não passe de movimento para câmera no meio do gesto. Posse vale **do down ao up/cancel**. A área de ativação serve para iniciar, não para interromper o controle quando o dedo sai. Se o polegar pressionar um botão, escolha entre manter o dono original (mais previsível) e permitir slide-to-press intencional (mais fluido, mas mais fácil de acionar sem querer).

**Câmera: deslocamento, não velocidade imitando stick**
- Para drag relativo, use `Δgraus = Δmm × graus_por_mm`, **sem dt**. Isso permite parar no mesmo momento em que o dedo para. O stick de câmera exige segurar e soltar para controlar a velocidade, por isso precisa de rampa e calibração. A comparação acima entre posição e velocidade só apoia essa escolha por analogia.
- Some todas as amostras de movimento, defina sensibilidade física por eixo e trate o primeiro contato como origem, **sem salto**. Um pequeno slop pode distinguir tap de câmera, mas atrasa o começo. Ao passar do limiar, escolha entre ignorar o movimento inicial, começar suave ou aplicar o total acumulado. Aplicar tudo de repente cria um salto visível.
- Aceleração de swipe pode facilitar giro rápido, mas reduz previsibilidade. Inércia que continua depois de soltar é inadequada como padrão de mira; pode funcionar num mapa.

**Dimensões físicas**
- `mm = px / ppi_físico × 25,4`. Nominalmente, `mm = dp/160×25,4`: 48 dp≈**7,62 mm**, 8 dp≈**1,27 mm** e 100 dp≈15,88 mm. O Google associa 48 dp a ~9 mm porque **densidade lógica não é necessariamente igual à física**. Não escolha um dos números como exato; meça aparelhos reais.
- Pontos do iOS **não têm tamanho físico fixo**. Com escala 3× e 460 ppi, 44 pt≈7,29 mm e 28 pt≈4,64 mm. Com 2× e 264 ppi, 44 pt≈8,47 mm. São cálculos hipotéticos de ppi, não medidas de um modelo. **Escalas de dp ou pt ajudam o layout, mas não garantem mm**.
- Use o ppi físico confiável quando existir, com limites para valores impossíveis. Caso contrário, valide com régua e aparelhos pequenos e grandes. Não use a largura da tela: isso deixa botões enormes em tablets e minúsculos em celulares.
- Como hipótese inicial para uma ação urgente, teste **uma faixa que inclua 9-10 mm e valores maiores**, em vez de usar 28 pt. O estudo de Parhi justifica incluir a faixa, mas não prova que ela serve para seu jogo. Um ícone menor pode usar uma área maior, desde que as áreas não se sobreponham em silêncio.
- Espaçamento reduz ações vizinhas acionadas por engano, mas aumenta a distância. Coloque ações destrutivas longe das frequentes. Se duas áreas se sobrepuserem, defina prioridade ou distância ao centro em mm, sem depender da ordem de desenho. Colete **centro real, erro, oclusão e ação escolhida**, não só o resultado.

**Polegares, oclusão e safe areas**
- Mapeie alcance para mãos grandes e pequenas, canhotos e destros, grips, tamanhos e orientação. Zonas "fáceis" são distribuições, não um arco universal. Permita mover, escalar e mudar opacidade, inclusive por classe de tela. Não salve coordenadas cegamente: preserve âncora e distância física à borda.
- **Alcance, visibilidade e conforto são diferentes.** Um botão alcançável pode esconder o alvo ou fazer o polegar dobrar. Posicione o feedback principal fora do dedo e afaste mira e informações críticas dos polegares. Mesmo com uma hitbox perfeita, a oclusão continua.
- Safe area deve afetar **posição visual e hitbox**, e gestos do sistema precisam de margem. Uma câmera de tela inteira pode tocar as bordas, mas botões críticos não devem depender delas. Teste notch, Home indicator, gestos de voltar, rotação, modo janela e split-screen.

**Posse multitouch**
```text
no down(id, p):
  dono[id] = alvo exclusivo mais específico; se nenhum, zona válida que contém p
  dono[id].iniciar(id, p)
no move(id, p):
  dono[id].atualizar(id, p)         # não procura outro alvo
no up(id, p):
  dono[id].finalizar(id, p); remover dono[id]
no cancel(id ou todos):
  dono[id].cancelar(id); remover dono[id]   # nunca chama finalizar
```
- Se um down repetir um ID ainda ativo, cancele o estado antigo antes de criar outro. **IDs podem ser reutilizados depois do up**, então a posse precisa terminar ali. Ignore um MOVE de ID desconhecido e recupere um estado válido. Proteja o código quando `dono[id]` não existir. Trate batching e dedos extras conforme a plataforma.
- Defina quantos dedos cada controle aceita. Um segundo dedo no mesmo stick não deve mudar seu dono em silêncio. Teste down A/down B/up A, e depois a ordem inversa, inclusive trocando índices no mesmo evento. Multitouch disponível no hardware não garante conforto ou simultaneidade confiável.

**Gestos e conflitos**

| Gesto | Condição básica | Conflito e custo | Regra possível |
|---|---|---|---|
| Tap | Movimento abaixo do slop; duração abaixo do limite, se houver hold | Pode virar drag ou hold | Só confirma no up se for exclusivo |
| Double tap | Dois taps próximos em tempo e posição | Single precisa esperar se for exclusivo | Ação imediata aditiva ou botão separado |
| Hold | Duração mínima e movimento abaixo do slop | Reconhecimento espera o limiar | Mostrar progresso; mover demais cancela |
| Drag | Deslocamento acima do slop | Começa tarde; aplicar o acúmulo pode saltar | Dono fixo e transição explícita |
| Swipe | Caminho, direção e **velocidade em unidades físicas**, avaliados no movimento ou no up | Só conhece o resultado depois de parte do gesto | Reconhecer durante o movimento se ele for decisivo e seguro |
| Pinch | Dois IDs e mudança na distância, acima de um slop | Pode disputar com pan ou dois controles | Reservar área ou modo; ao soltar um dedo, começar novo pan sem salto |

- Escolha **slop em mm**, depois valide hardware e população. Pequeno demais transforma tremor em drag; grande demais deixa o início atrasado. Um slop de tela cheia também não serve em todos os lugares. Use posição inicial, deslocamento líquido **e caminho total** quando precisar diferenciar círculos, idas e voltas de uma pressão parada.
- Swipe direcional precisa de hysteresis angular perto das fronteiras, ou um pequeno tremor muda a direção. Meça velocidade numa janela **temporal** curta, não só pelos dois últimos pontos, e inclua amostras históricas. Suporte pausa antes de soltar se a intenção não for fling.
- Ordem comum: UI modal e sistema → controles com dono → gestos de gameplay → fundo. Antes de reconhecer, registre candidatos; ao escolher um dono, **cancele os demais sem efeitos**. Compartilhe só com uma regra explícita, como pan + pinch.
- Um toque começou na UI e terminou no jogo? Normalmente, ele continua da UI. Começou no mundo e terminou sobre um botão? Não deve pressioná-lo, a menos que slide-to-press seja intencional. Não deixe tap da UI atravessar e disparar no jogo.

**Compensar a falta de tato**
- Um haptic no contato confirma o evento, mas **não mostra onde fica a borda antes de tocar**. Use hitboxes grandes, posição estável, stick floating, pressão visual ao redor do dedo, áudio discreto e haptic diferente para press e limites importantes. Permita reduzir ou desligar cada canal. Evite vibração constante que esconda sinais.
- Alvos adaptativos podem acompanhar o toque real, mas mover botões sob o polegar prejudica memória e previsibilidade. Prefira ajustar a hitbox devagar, sob limites, ou sugerir novo layout. Nunca mova um controle durante o gesto.

**Menos controles, mesma qualidade de decisão**
- Dois polegares fornecem **dois contatos contínuos naturais**. Se ambos controlam movimento e câmera, uma terceira ação contínua exige compartilhar polegar, outro dedo, gesto, gyro ou automação. Um jogador com claw grip pode fazer mais, mas isso não define o layout padrão. Não transforme essa observação em limite universal.
- Reduza primeiro **ações simultâneas**, depois o total de botões visíveis. Dez itens contextuais pouco usados podem ser mais fáceis que quatro ações contínuas simultâneas. Faça uma linha do tempo da pior batalha ou manobra e verifique quais dedos estão livres.
- Alternativas: botão que também arrasta a mira, auto-fire com opção manual, autorun, walk/sprint na inclinação do stick, menus contextuais, selecionar e depois posicionar, tap-to-move, toque direto, pausa tática e níveis com mais tolerância. **Adapte a mecânica, a câmera e as fases, não só o HUD.**
- **Automação muda quem decide.** Auto-fire pode retirar o timing do tiro e mudar a habilidade necessária; assistência de mira pode mudar a seleção do alvo. Documente gatilho, atraso, exceções e prioridade, permita recuperar o controle e teste equilíbrio em grupos diferentes. Uma sensação melhor não prova justiça competitiva. Automação pode manter qualidade se preservar decisões significativas e mostrar o que fez.

**Conforto em sessões longas**
- Meça alcance extremo, movimentos por minuto, hold contínuo, pressão desnecessária, suporte do aparelho e necessidade de mudar o grip. Evite swipe ou tap rápido constantes; ofereça auto-repeat, hold ou toggle, pausas e layouts diferentes. Reduzir taps ao exigir um hold longo só troca o tipo de carga. Trocar o dedo também pode só transferi-la.
- Teste pelo menos a **duração normal de sessão** do jogo, com pausas e recuperação, e registre desconforto por região antes, durante e depois. Um teste curto pode achar problemas, mas **não prova segurança prolongada**. Tenha critério para interromper o teste se surgir dor. Não diagnostique lesões a partir de conforto ou EMG.

### Gaps
- Não encontrei comparação direta entre fixed, floating e dynamic, nem estudo de alcance com dois polegares em landscape. A página sobre *sliding joystick* (provável poster GI 2015) não foi aberta, e o resultado **[S]** de desempenho sem diferença significativa não tem URL confirmada.
- Não encontrei tamanho ou espaçamento em mm validado para jogos, nem valores confiáveis de tap, swipe, hold e slop para gameplay. Guias de plataforma e estudos de UI só servem como base. Não abri Colle & Hiszem nem a [replicação estudantil](https://issuu.com/denytodorova5/docs/target_size_study-anna_sergeeva-den) **[S]**, que citava mínimo de 6,8 mm.
- **Não há número universal confirmado de controles simultâneos.** Relatos de claw grip são anedóticos. Não encontrei estudo controlado de auto-fire nem evidência prolongada para definir sessões confortáveis ou seguras.
- As buscas mostraram estudos de postura e dor, em geral curtos ou transversais, incluindo um relato de dor em 52,1% de estudantes. Não confirmei qual URL corresponde a cada número, por isso não os uso.
- Não confirmei **0,5 s e 10 pt** como padrões do long press na página atual da Apple. Só um wrapper de terceiros os listava. Consulte a API do SDK usado.
- Não encontrei latência **end-to-end** comparável de celulares entre 2024 e 2026. Touch sampling rate não é latência total. Também não li Bergstrom-Lehtovirta, Hynninen ou os dois artigos sobre layouts adaptativos. As patentes são só pistas e suas páginas não foram abertas.
- Os guias de Apple e Google são orientações de plataforma. A URL de documentação não garante que os valores permaneçam iguais em todas as versões futuras.

---

## 8. Diagnóstico: quais sintomas, causas e testes identificam o problema?

### Takeaway
Primeiro registre **input bruto → ação reconhecida → simulação → primeira resposta → imagem**. Depois mude **uma variável por vez** para separar hardware, amostragem, design e apresentação. Meça perdas, rotação e latência; use jogadores para decidir conforto, preferência, aprendizado e qualidade da resposta.

### Cited Findings
- Uma medição **end-to-end** com sensor registra do contato do mouse até a tela — **[P]** [YALMD](https://epub.uni-regensburg.de/45570/1/yet-another-latency-measuring-device.pdf). As métricas internas da NVIDIA separam partes desse caminho — **[P, vendor]** [NVIDIA](https://www.nvidia.com/en-gb/geforce/news/reflex-low-latency-platform).
- Distribuições USB podem ter mais de um pico, por isso média ± SD podem esconder o comportamento — **[P]** [Wimmer et al. 2019](https://epub.uni-regensburg.de/40182/1/On_the_Latency_of_USB-Connected_Input_Devices_author_version.pdf).
- Ler input de um frame em um loop com outro ritmo pode perder ou repetir transições — **[P, exemplo]** [Unity](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.12/manual/timing-missed-duplicate-events.html), **[WF, Op]** [Tomsu](https://jakubtomsu.github.io/posts/input_in_fixed_timestep).
- Perda de foco pode impedir que o app trate a soltura, dependendo da ordem dos eventos — **[P]** [SDL](https://discourse.libsdl.org/t/sdl-events-raise-keyboard-keys-before-sending-the-focus-lost-message/65671). CANCEL em multitouch deve encerrar o gesto inteiro — **[P]** [Android](https://developer.android.com/develop/ui/views/touch-and-input/gestures/multi).
- Anti-dead zone que cancela toda a dead zone do jogo faz qualquer posição gerar input; o buffer vira a dead zone efetiva — **[P]** [Steam Input](https://partner.steamgames.com/doc/features/steam_controller/input_source_modes). Já o retorno normal do stick passa por valores intermediários e pode mudar a direção — **[P]** [Android](https://developer.android.com/games/sdk/game-controller/common-pitfalls).
- Mouse e stick devem poder girar a câmera ao mesmo tempo. A Valve sugere mover ambos juntos e verificar a câmera. Ela também lista a troca indevida de prompts como problema comum — **[P]** [Steam Deck](https://partner.steamgames.com/doc/steamdeck/recommendations).
- **Não perceber atraso não prova ausência de efeito no desempenho** — **[P-abs]** [Eg et al. 2018](https://www.uni-marburg.de/en/irtg1901/study-program/seminars/eg-et-al-2018-2.pdf). Já habilidade autodeclarada não previu o desempenho nesse estudo — **[P-abs]** [mesma fonte](https://www.uni-marburg.de/en/irtg1901/study-program/seminars/eg-et-al-2018-2.pdf). Limiares também mudam com o método — **[S]** [Raaen/Eg](https://unpaywall.org/10.1007%2F978-3-319-21006-3_47).
- A Insomniac isolou a mira numa versão reduzida do jogo, com cenários repetidos e playtests diários — **[WF]** [GDC 2012](https://gamedeveloper.com/design/gdc-2012-nailing-the-core-aiming-controls-of-i-resistance-3-i-).
- Venturelli usa 3 ou mais reclamações independentes como sinal para investigar. É uma **regra prática de um desenvolvedor**, não tamanho de amostra válido — **[WF, Op]** [Venturelli](https://www.gamedeveloper.com/design/everything-i-learned-about-dual-stick-shooter-controls).

### Inferences

#### 8.1 Instrumentação mínima
- Para cada ação, registre um ID e timestamps de: recebimento, reconhecimento, tick aplicado, início da animação/movimento, envio ao render e apresentação. Marque dispositivo, conexão, contexto, dono do input, modo, frame time, ticks no frame e cancelamentos.
- Registre **bruto e processado** lado a lado. Para sticks, `(x,y)`, centro, magnitude, dead zone, curva e velocidade final. Para mouse, counts, total, resto e graus. Para gyro, °/s bruto, bias, gravidade, espaço, filtro e graus. Para toque, ID, ponto em px e mm, dono, hitbox, fase e motivo do cancelamento.
- O logger precisa ter buffer, baixo custo e falhas visíveis; escrever no disco a cada evento pode **criar o atraso investigado**. Compare build com e sem instrumentação e não registre texto digitado ou outros dados desnecessários.

#### 8.2 Matriz de diagnóstico

| Sintoma | Causas prováveis | Teste que separa | Correção ou limite |
|---|---|---|---|
| **Tudo parece atrasado** | Display, V-sync, fila, FPS baixo, frame generation, ordem do loop | Flash e ação real lado a lado; cena mínima contra jogo; mudar **uma** opção. Comparar marcadores internos com sensor na tela | Corrigir a etapa medida. Se só o total piora, falta medir input ou display |
| **Só uma ação atrasa** | Tap/hold, ação no release, wind-up, animation lock, ordem dos eventos, espera da rede | Log: press → ação → simulação → pose; desativar ambiguidade e animação separadamente; testar local/offline | Feedback cedo não corrige movimento que começa tarde |
| **Pressão some às vezes** | Edge lida no loop errado, down+up entre leituras, ação consumida, teclado sem essa combinação de teclas | Injetar taps menores que frame e tick a 30/60/120 fps; comparar evento bruto; testar combinações e outro teclado | Guardar eventos. **Rollover/ghosting é hipótese, sem fonte aqui** |
| **Ação dispara duas vezes** | Edge repetida em vários ticks, bounce, repetição do SO, duas APIs, press e release | Comparar número e tempo dos edges físicos, do jogo e das ações; desligar uma API; usar outro dispositivo | Consumir uma vez e filtrar repetição de tecla. Debounce só depois de confirmar bounce |
| **Input fica preso** | Foco, CANCEL, desconexão, pausa, mudança de dono | Manter cada tipo de input em cada interrupção; voltar ao jogo com ele solto **e** pressionado | Reset sem ação; transição explícita para estado mantido ou exigir neutro |
| **Botão contextual faz a ação errada** | Contextos sobrepostos, alvo mudou antes da execução, prompt antigo | Log dos candidatos, prioridade e alvo no prompt, no press e na execução; variar distância e ângulo | Hysteresis, alvo capturado, revalidação ou novo botão |
| **Modo mudou e a ação continua** | Hold sem dono, release capturado por outro contexto | Segurar, mudar de modo e soltar em todas as ordens | Dono do press até release/cancel; novo press para ações perigosas |
| **Diagonal digital é mais rápida** | Soma de vetores sem limite | Medir velocidade em 8 direções | Normalizar **só** se `length>1` |
| **Câmera gira sozinha** | Offset/desgaste do stick, bias do gyro, anti-dead zone, remapper, smoothing residual ou bug da câmera | Ver dados brutos; desconectar aparelho; desligar cada fonte e remapper; testar parado e após várias solturas | Calibrar ou corrigir **a fonte**. Não ampliar todas as dead zones |
| **Stick salta ao sair do centro** | Radial sem rescale, curva descontínua, anti-dead zone desalinhada | Inclinação lenta a partir do centro; gráfico bruto × final; repetir em várias direções | Scaled radial e curva contínua; se for emulado, identificar a dead zone do jogo |
| **Input pequeno quase não funciona** | Dead zones duplas, `i` alto, power muito forte, atrito estático físico | Ligar e desligar cada camada; plotar distância até a primeira saída | Aplicar uma dead zone; reduzir `i` só se o ruído permitir |
| **Stick gruda nos eixos** | Axial, cruz, snap ou eixo com centro errado | Círculos e diagonais lentas nos dois sentidos; ver direção bruta e final | Radial para 2D; snap opcional. Desvio bruto indica hardware ou calibração |
| **Não alcança velocidade máxima** | Outer dead zone, circularidade, eixo curto, curva, escala | Dar voltas pela borda e ver o menor valor bruto e processado | Ajustar `outer` a todo o perímetro, sem saturar cedo demais |
| **Soltar o stick muda a direção** | Spring-back, limiar no lado errado ou sem último ângulo válido | Gravar solturas rápidas em várias direções | Limiar e último ângulo válido; hysteresis para intenção digital |
| **Curva boa, mas virar é lento** | Velocidade máxima, rampa, reversão, atraso de extra yaw | Medir graus ao longo do tempo a partir do repouso; medir 180° e inverter direção | Ajustar °/s e °/s² separadamente; não culpar só a curva |
| **Mouse muda com FPS** | `dt` duplicado, smoothing por frame, aceleração mal medida, eventos perdidos | Replay da **mesma sequência temporal de counts** a 30/60/120/240 fps; comparar total de graus com filtros desligados e ligados | Somar counts, remover `dt`, usar tempo real nos filtros. Com smoothing, espere o buffer terminar |
| **Mouse lento perde precisão** | Arredondamento de frações, limiar, clamp ou só último evento | Enviar poucos counts de cada vez e conferir total e resto; repetir com 125/1000 Hz | Float ou resto acumulado; somar todos. **Trocar CPI deve mudar os counts e não é prova de bug** |
| **Zoom muda demais a sensibilidade** | Objetivo indefinido, FOV em eixos diferentes, aspect ratio, transição | Medir cm/360 e distância da mão até um ponto escolhido; fixar eixo e FOV; testar durante a transição | Escolher e documentar 360°, 0%, match ou multiplicador. Nenhum preserva tudo |
| **Gyro flutua parado** | Bias ruim, calibração em movimento, gravidade ou dados antigos | Log com aparelho apoiado; trocar espaço; desligar stick, smoothing e fusão um por vez | Recalibrar com validação. Se só world/player flutua, investigar gravidade |
| **Gyro ignora movimento lento** | Autocalibração, tightening, smoothing, limiar | Rotação constante e lenta; desativar cada etapa; comparar total de graus | Reduzir ou desligar a etapa. Tightening perde amplitude; smoothing só deveria atrasar |
| **Gyro fica diagonal ou depende do grip** | Eixos/sinais, rotação da tela, espaço, gravidade | Girar um eixo de cada vez em cada orientação e grip; comparar espaços | Corrigir eixos; oferecer espaços. Uma diagonal causada pela mão talvez seja intencional |
| **Toque erra botão** | Tamanho, oclusão, grip, desvio do toque, hitboxes sobrepostas | Overlay de contatos e hitboxes em mm; pedir o alvo antes do tap; variar tamanho e posição | Aumentar ou mover a hitbox. Se o alvo era certo mas a ação não, investigar reconhecimento |
| **Stick ou toque fica preso** | ID/índice trocado, dono perdido ao sair da área, CANCEL ignorado | Dois dedos em várias ordens de down/up; deslizar; interromper com ligação, rotação e sistema | Posse por ID e limpeza em cancel |
| **Tap vira drag, ou o drag demora** | Slop em px, inadequado ou hold concorrente | Traçar tempo e caminho em mm em vários aparelhos; medir as duas taxas de erro | Slop físico e UX sem ambiguidade. Reduzir demais causa erro oposto |
| **Swipe do sistema rouba controle** | Conflito na borda e CANCEL | Gestos lentos e rápidos em cada borda, com overlay de safe area | Mover controle crítico; cancelar sem disparar |
| **Prompts ficam alternando** | Ruído do stick, mouse sintético, duas entradas simultâneas | Registrar cada evento, sua origem e o motivo da troca; usar dois dispositivos; manter tudo parado | Aceitar ambos no jogo; hysteresis só para os glyphs e opção manual |
| **Latência varia muito** | Fases de polling, picos de frame, GPU, shaders, carga em segundo plano | Série temporal e histograma com frame time; comparar build aquecida e fria, cabo e wireless, cena leve e pesada | Corrigir o estágio correlacionado. **Shaders e carga são hipóteses sem fonte aqui** |
| **Parece atrasado, mas o número é baixo** | Primeira pose pouco visível, velocidade inicial baixa, áudio tardio, câmera suavizada, recuperação longa | Separar primeiro pixel de movimento **legível**; comparar movimento, pose, som e recuperação | Melhorar a resposta inicial; se a latência real estiver alta, não escondê-la só com efeitos |
| **Parece rápido, mas erra o alvo** | Resultado tardio, overshoot, curva, atraso escondido por som/pose | Medir erro angular, tempo, correções e alvo na simulação, com e sem feedback | Corrigir a resposta real e o tuning. Preferência isolada não basta |
| **Dor ou cansaço** | Alcance, repetição, hold, grip, peso ou tamanho | Comparar ações, layouts e duração; registrar região e momento do desconforto | Redesenhar ou oferecer alternativas. Teste curto não prova segurança |

Correlação não prova causa. **Reproduza, altere uma etapa, repita e desfaça a mudança.** Se a correção funcionar, execute também os casos vizinhos: corrigir drift pode prejudicar inputs lentos; corrigir tap pode prejudicar hold.

#### 8.3 Ordem de investigação
1. **Reproduzir:** registre aparelho, firmware, conexão, configurações, FPS, build, ação e momento. Verifique se um remapper ou overlay do sistema está ativo.
2. **Ver o input bruto:** o erro já está ali? Compare outro dispositivo e um testador independente. Um testador via browser ou outra API pode filtrar os dados; não é prova definitiva.
3. **Ver a ação reconhecida:** confira contexto, tempo, dono, dead zone, gestos e filtros.
4. **Ver a simulação:** confira tick, ordem, velocidade, locks e dependência do servidor.
5. **Ver a apresentação:** primeira pose, câmera, fila, display e feedback.
6. **Confirmar com jogadores** depois de corrigir os erros objetivos e explicar o que ainda precisa ser escolhido.

#### 8.4 Testes de regressão
- Replays determinísticos: tap com menos de um frame, dois taps em um tick, press+release em frame sem tick, SOCD, hold no limiar, vários ticks no mesmo frame e travamento longo. Confira exatamente as ações produzidas.
- Mouse: mesma sequência temporal de counts a 30/60/120/240 fps. Sem smoothing, o total de graus deve coincidir dentro da tolerância numérica. Com smoothing, compare depois que ele terminar. Acelerar só faz sentido se a mesma trajetória e os mesmos timestamps forem preservados. Mudar polling muda a amostragem, então compare uma **trajetória física idêntica**, não uma lista idêntica de counts.
- Stick: gere pontos por toda a área e verifique ausência de NaN, centro zero, saída entre 0 e 1, continuidade, crescimento radial e direção preservada (no scaled radial). Repita com centro deslocado, ruído, borda incompleta e dead zones duplas. Testes matemáticos não substituem hardware real.
- Gyro: sinal parado com bias, rotações lentas e rápidas em cada eixo, lacuna de tempo, queda e retorno do sensor, orientação e ratchet durante o movimento. Compare o total em graus e o tempo até parar.
- Toque: todas as ordens de dois dedos, IDs reutilizados, saída da área, pinch para pan, CANCEL, background, rotação, bordas e telas com densidade diferente. Depois do cancelamento, nenhuma ação, dono ou estado pressionado deve restar.
- Dispositivos: misture stick, mouse, gyro e teclado; conecte e desconecte; alterne foco; confirme soma da câmera, dono do jogador e estabilidade dos prompts.

#### 8.5 O que medir e o que perguntar aos jogadores

| Pode ser medido objetivamente | Precisa de jogadores reais |
|---|---|
| Latência end-to-end, por etapa e distribuição | Se a resposta parece imediata ou combina com o peso desejado |
| Inputs perdidos, duplicados, fora de ordem e presos | Se a regra contextual ou de gestos é previsível |
| °/count, cm/360, °/s, aceleração e variação com FPS | Sensibilidade, curva, smoothing e zoom preferidos |
| Centro, ruído, retorno, alcance e assimetria do stick | Se o resíduo atrapalha a tarefa ou causa frustração |
| Bias, graus acumulados e recuperação do gyro | Espaço, ratchet e filtro para diferentes posturas |
| Pontos tocados, erro em mm, tempo e gestos cancelados | Alcance confortável, oclusão aceitável e grip natural |
| Erros, tempo, overshoot, tracking e conclusão **numa tarefa controlada** | Aprendizado, carga mental, fadiga, justiça e transferência para o jogo completo |

"Objetivo" não quer dizer "sem contexto": desempenho continua vindo de pessoas. Defina o método e a incerteza. Números também não dizem automaticamente qual troca é melhor.

**Teste com jogadores**
1. Escolha o público e o dispositivo; separe novatos, experientes e quem conhece o gênero. Inclua mãos e grips diferentes, dentro do grupo-alvo. **Não deduza habilidade só da autoavaliação.**
2. Defina antes uma tarefa e uma medida principal: tracking, flick, parada, sequência de ações ou luta completa. Relate também falhas e casos excluídos.
3. Para latência, anote **base + adicionada**. Esconda os nomes das condições, dê treino, **sorteie ou contrabalanceie a ordem** e inclua pausas. Cegamento nem sempre será possível: uma mudança de layout é visível.
4. Meça desempenho **e** preferência, separadas. Pergunte primeiro o que aconteceu, sem sugerir "lag" ou "sensibilidade". Uma pessoa pode preferir uma opção e jogar pior com ela, ou se beneficiar depois de praticar.
5. Teste condições isoladas e depois o jogo real. Controles que funcionam num alvo parado podem falhar com movimento, pressão e efeitos. Faça retestes para separar novidade de aprendizado.
6. Mostre distribuição, resultados individuais e incerteza, não só média. A amostra depende da decisão; "três reclamações" serve para **começar a investigar**, não para estimar frequência. Falta de significância **não prova igualdade**. Se precisar mostrar equivalência, defina margem e plano próprios antes do teste.
7. Durante testes longos, avise sobre dor, permita parar e não exija insistir. Conforto precisa de mais tempo que uma tarefa curta de mira.

### Gaps
- Não encontrei uma árvore de diagnóstico única e validada. A matriz **é uma síntese**, e cada causa ainda precisa ser confirmada no projeto.
- Rollover/ghosting, shaders e carga em segundo plano aparecem só como hipóteses. Não reuni evidência suficiente sobre sua frequência.
- Não há tamanho de amostra ou critério universal de "bom controle". Escolha conforme o tamanho de efeito, o risco, a variabilidade e a decisão necessária.
- Os testes confirmam implementação e escolhas, mas não substituem laboratório ergonômico nem orientação médica para dor ou lesão.

#### Checklist de cobertura

**Coberto** quer dizer que o item foi explicado, mesmo que falte evidência. **Parcial** indica uma lacuna importante. **Lacuna** indica que não há evidência suficiente para uma resposta específica.

| Item pedido | Status | Onde e limite |
|---|---|---|
| **1. Mapeamento** por frequência, urgência, simultaneidade, percurso, convenção e erro | **Coberto** | Seção 1. **Lacuna:** fórmula validada |
| Botões contextuais e conflitos | **Coberto** | Seções 1 e 8; evidência em parte anedótica |
| Chords, hold, tap, double tap, toggle e custo em latência | **Coberto** | Seção 1. **Lacuna:** janelas validadas para jogos |
| Modos e diferenças entre dispositivos | **Coberto** | Seções 1, 3 e 7 |
| Remapping no esquema de controle | **Coberto** | Seção 1; acessibilidade detalhada fica fora |
| **2. Cadeia completa** e ordem de grandeza das etapas | **Parcial** | Seção 2 explica todas as etapas, mas só há valores de algumas, com épocas e métodos diferentes |
| Dados atuais e comparáveis de console, wireless e celular | **Lacuna** | Seções 2 e 7; há valores antigos ou secundários |
| Câmera de alta velocidade, hardware e marcadores de software | **Coberto** | Seções 2 e 8; nem todas as páginas de laboratório abriram |
| Limiares revisados por pares, por tarefa e dispositivo | **Coberto** | Seção 2, com conflitos e condições; nem todos os papers foram lidos por inteiro |
| Latência total, adicionada e jitter; por que o limiar varia | **Coberto** | Seção 2. **Lacuna:** limiar geral de jitter |
| Feedback que esconde latência e seus limites | **Coberto** | Seção 2 |
| Latência de rede na sensação local | **Coberto** | Seção 2; netcode fica fora |
| **3. Eventos × polling**, inputs perdidos em fixed timestep e ordem | **Coberto** | Seção 3 |
| SOCD | **Parcial** | Seção 3. **Lacuna:** regra atual da Capcom |
| Foco, dispositivos simultâneos, troca e input preso | **Coberto** | Seções 3 e 8. **Lacuna:** valor de hysteresis para prompts |
| **4. Dead zones** axial, radial e scaled radial; inner, outer e anti-dead zone | **Coberto** | Seção 4, com equações |
| Curvas linear, power, S-curve e dual zone | **Coberto** | Seção 4. **Lacuna:** fórmulas oficiais de alguns jogos |
| Diagonais, turn acceleration e sensibilidade da mira | **Coberto** | Seção 4 |
| Drift, limites de valor fixo e constantes da plataforma | **Coberto** | Seção 4 |
| Amostra independente de centro, desgaste e circularidade | **Lacuna** | Seção 4; só há casos e medições por modelo não confirmadas |
| **5. cm/360**, sensibilidade e raw input | **Coberto** | Seção 5 |
| Aceleração e smoothing do mouse | **Parcial** | Seção 5. **Lacuna:** estudos específicos de FPS |
| FOV no zoom e trade-offs | **Coberto** | Seção 5. **Lacuna:** comparação revisada dos métodos |
| Independência de FPS e erro de `dt` | **Coberto** | Seções 5 e 8 |
| **6. Eixos e espaços do gyro** | **Coberto** | Seção 6; pouca evidência independente |
| Calibração, ratcheting, smoothing, tightening e gyro + stick | **Coberto** | Seção 6; os valores são exemplos de um especialista |
| **7. Stick virtual** fixed, floating e dynamic | **Coberto** | Seção 7. **Lacuna:** comparação direta |
| Thumb zones, oclusão e safe areas | **Parcial** | Seção 7. **Lacuna:** dois polegares em landscape |
| Tamanho e espaçamento em unidades físicas | **Parcial** | Seção 7 traz guias e pesquisa. **Lacuna:** validação em jogos |
| Multitouch e finger ID | **Coberto** | Seções 7 e 8 |
| Tap, swipe, drag, pinch, hold, conflitos e cancelamento | **Coberto** | Seção 7 |
| Limiares físicos de gestos para jogos | **Lacuna** | Seção 7 explica como medir, mas não inventa valores. Padrões de long press do iOS não confirmados |
| Falta de tato | **Coberto** | Seção 7 |
| Número prático de controles simultâneos | **Parcial** | Seção 7 oferece método, mas não um número universal |
| Automação e alternativas touch-first | **Parcial** | Seção 7. **Lacuna:** estudo controlado de auto-fire |
| Conforto em sessões longas | **Parcial** | Seção 7. Só há evidência curta, sem limite seguro |
| **8. Sintomas, causas e testes** | **Coberto** | Seção 8, com matriz e regressões. **Lacuna:** árvore de diagnóstico validada |
| Keyboard rollover e ghosting | **Lacuna** | Seções 3 e 8; não pesquisado e usado só como hipótese |
| Medidas objetivas e teste com jogadores | **Coberto** | Seção 8 |
