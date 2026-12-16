# Diagnóstico de controles

Use quando um controle falha e não está claro se a causa é hardware, amostragem,
design ou apresentação.

**Sumário:** instrumentação · matriz geral · ordem de investigação · regressões · medir
ou perguntar · teste com jogadores

Sintomas específicos de stick, mouse, gyro e toque estão nas skills
`controles-gamepad`, `controles-mouse-teclado`, `controles-gyro` e `controles-toque`.

## Instrumentação mínima

- Para cada ação, um ID e timestamps de: recebimento, reconhecimento, tick aplicado,
  início do movimento ou animação, envio ao render e apresentação. Marque dispositivo,
  contexto, dono do input, frame time, ticks no frame e cancelamentos.
- Registre **bruto e processado** lado a lado.
- Logger com buffer e baixo custo. Escrever no disco a cada evento pode **criar** o
  atraso investigado. Não registre texto digitado.

## Matriz geral

| Sintoma | Causas prováveis | Teste que separa | Correção ou limite |
|---|---|---|---|
| Tudo parece atrasado | Display, V-sync, fila, FPS baixo, frame generation, ordem do loop | Flash e ação real lado a lado; cena mínima × jogo; mudar **uma** opção | Corrigir a etapa medida |
| Só uma ação atrasa | Tap/hold, ação no release, wind-up, animation lock, espera da rede | Log press → ação → pose; desligar ambiguidade e animação separadamente; testar offline | Feedback cedo não corrige movimento tardio |
| Press some às vezes | Transição lida no loop errado, down+up entre leituras, ação consumida, rollover | Injetar taps menores que frame e tick a 30/60/120 fps | Guardar eventos |
| Ação dispara duas vezes | Transição em vários ticks, bounce, repetição do SO, duas APIs | Comparar número de bordas físicas, do jogo e de ações | Consumir uma vez; filtrar repetição de tecla |
| Input fica preso | Foco, CANCEL, desconexão, pausa, troca de dono | Manter cada input em cada interrupção; voltar solto **e** pressionado | Reset sem ação |
| Botão contextual faz a ação errada | Contextos sobrepostos, alvo mudou, prompt antigo | Log de candidatos e alvo no prompt, no press e na execução | Hysteresis, alvo capturado, revalidação ou botão novo |
| Modo mudou e a ação continua | Hold sem dono, release capturado por outro contexto | Segurar, mudar de modo, soltar em todas as ordens | Dono do press até release ou cancel |
| Diagonal digital mais rápida | Soma de vetores sem limite | Velocidade em 8 direções | Normalizar **só** se o tamanho passar de 1 |
| Prompts alternando | Ruído do stick, mouse sintético, dois dispositivos | Registrar origem e motivo de cada troca | Aceitar ambos; hysteresis só nos ícones |
| Latência varia muito | Picos de frame, GPU, fases de polling | Série temporal e histograma com frame time | Corrigir a etapa correlacionada |
| Parece atrasado, número baixo | Primeira pose pouco visível, velocidade inicial baixa, áudio tardio, câmera suavizada | Separar primeiro pixel de movimento **legível** | Melhorar a resposta inicial |
| Parece rápido, mas erra | Resultado tardio, overshoot, atraso escondido por som | Erro, tempo e correções com e sem feedback | Corrigir a resposta real |
| Dor ou cansaço | Alcance, repetição, hold, grip | Comparar layouts e duração; registrar região | Redesenhar; teste curto não prova segurança |

Correlação não prova causa. **Reproduza, altere uma etapa, repita e desfaça.** Depois
de corrigir, rode os casos vizinhos: corrigir tap pode quebrar hold.

## Ordem de investigação

1. **Reproduzir:** aparelho, conexão, configurações, FPS, build, ação e momento.
   Verifique remapper ou overlay ativo.
2. **Input bruto:** o erro já está ali? Compare outro dispositivo.
3. **Ação reconhecida:** contexto, tempo, dono, dead zone, gestos, filtros.
4. **Simulação:** tick, ordem, velocidade, locks, dependência do servidor.
5. **Apresentação:** primeira pose, câmera, fila, display, feedback.
6. **Jogadores**, depois dos erros objetivos.

## Regressões

- Replays determinísticos: tap menor que um frame, dois taps num tick, press+release
  num frame sem tick, SOCD, hold no limiar, vários ticks no mesmo frame e travamento
  longo. Confira exatamente as ações produzidas.
- Dispositivos: misture stick, mouse, gyro e teclado; conecte e desconecte; alterne
  foco; confirme soma da câmera, dono e estabilidade dos prompts.

## Medir ou perguntar

| Dá para medir | Precisa de jogadores |
|---|---|
| Latência por etapa e distribuição | Se a resposta parece imediata ou combina com o peso |
| Inputs perdidos, duplicados, fora de ordem, presos | Se a regra contextual é previsível |
| °/s, cm/360, variação com FPS | Sensibilidade, curva e smoothing preferidos |
| Erros, tempo, overshoot numa tarefa controlada | Aprendizado, fadiga, justiça, transferência para o jogo |

## Teste com jogadores

1. Separe novatos, experientes e quem conhece o gênero; inclua mãos e grips diferentes.
   Habilidade autodeclarada não prevê desempenho.
2. Defina antes a tarefa e a medida principal.
3. Para latência, anote base + adicionada. Esconda os nomes das condições, treine,
   **sorteie ou contrabalanceie a ordem** e inclua pausas.
4. Meça desempenho **e** preferência separados. Pergunte o que aconteceu sem sugerir
   "lag" ou "sensibilidade".
5. Teste condições isoladas e depois o jogo real. Controles bons num alvo parado podem
   falhar com movimento e efeitos. A Insomniac ajustou a mira de *Resistance 3* numa
   versão reduzida do jogo (mirar, zoom, atirar), com testes diários.
6. Mostre distribuição e resultados individuais. "Três reclamações independentes"
   serve para **começar a investigar**, não para estimar frequência. Falta de
   significância não prova igualdade.
7. Em sessões longas, avise sobre dor, permita parar e não exija insistir.
