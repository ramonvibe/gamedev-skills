# Diagnóstico, medição e playtest

O diagnóstico é uma síntese de engenharia, não um método comprovado em experimentos.
Confirme causas raras no profiler ou no debugger de física.

**Sumário:** triagem · sintomas · medidas · latência · erros de intenção · playtest ·
critérios

## Triagem

Grave input, estado, física, animação e imagem em uma **mesma linha do tempo**. Pare no
primeiro passo que falhar:

1. **O evento chegou?** Registre apertar, soltar e tick. Se não chegou, veja leitura,
   foco ou toque perdido.
2. **O jogo aceitou?** Registre contato, direitos, bloqueio, cooldown e motivo da recusa.
   Se recusou, veja regras e janelas.
3. **A simulação agiu?** Compare velocidade, aceleração, posição e fase com o previsto.
   Se não, veja física, ordem ou colisão.
4. **A tela mostrou?** Compare cápsula, modelo, pose e câmera. Se diferem, veja animação
   ou interpolação.
5. **A pessoa entendeu?** Teste som, sombra, câmera, contraste e fase. Se os dados estão
   certos, pode ser leitura ou expectativa.

**Mude uma variável por vez.** Mudar a gravidade e a altura variável juntas impede saber
qual delas ajudou. Compare com uma base fixa, os mesmos inputs e o mesmo tick.

## Sintomas

| Sintoma | Causas prováveis | Teste que separa |
|---|---|---|
| Demora a responder | Tela, input, ordem dos ticks, antecipação, aceleração ou giro | Compare toque, log, primeira mudança de velocidade e primeira imagem. Teste um cubo sem animação |
| Começa rápido, mas parece lento | Aceleração final, velocidade, câmera ou escala | Desenhe `v(t)` e a distância. Em uma cópia, mude só o FOV ou a câmera |
| Escorrega | Pouco freio, cauda, inversão lenta, input residual ou animação | Solte e inverta separadamente; compare cápsula, modelo e input bruto |
| Vira ao soltar o stick | Deadzone, ruído ou retorno da mola do stick além do centro (blowback) | Grave os eixos, troque o controle e use input artificial |
| Para de repente e parece leve | Faltam follow-through, pose ou som | Mantenha a trajetória e ligue/desligue a apresentação |
| Peso deixa o jogo travado | Custo antes da reação, bloqueio, giro lento ou pouca correção | Meça pista, movimento, efeito e volta do controle. Mude só a antecipação, depois só a recuperação |
| Floaty | Ar longo, hang, controle no ar, velocidade terminal ou pouso fraco | Compare `y(t)` e `vy(t)`. Troque só o feedback, depois só `g` e só a aceleração aérea |
| Bate no teto e perde o pulo | Corte, perda do hold ou correção | Registre `vy` e fase antes e depois; desligue só a correção |
| Altura varia | Passo, integração, impulso duplo, hold, plataforma ou dash | Repita os inputs em outros FPS e ticks; desligue um efeito por vez |
| O pulo às vezes não sai | Toque perdido, chão falso, janela, prioridade ou bloqueio | Siga o ID até o motivo da recusa e varra o momento do toque |
| Sai um pulo duplo sozinho | Pedido ou direito usado duas vezes, ou um toque novo | Siga os IDs: dois pulos com **um** ID são bug |
| Coyote sai baixo | Queda antes do pulo, soma a `vy` negativa, corte ou ajuste para baixo | Teste **separadamente** trocar `vy`, reduzir a queda e devolver a altura |
| Coyote falha em rampa | Chão intermitente, origem ou normal perdida, janela já usada | Veja contatos e normais por tick; compare com o piso plano |
| Pulo é cancelado em rampa | Ground snap, força para o chão ou normal errada | Desligue só o snap. Se resolver, confira quando ele volta |
| Quica ao descer | Pouca aderência, contato intermitente ou projeção errada | Mostre altura e contato em várias velocidades; compare snap e projeção |
| Prende em degrau ou quina | Degrau, margem, cápsula, modelo ou correção sem espaço | Mostre varredura e normais; teste uma quina simples |
| Atravessa a parede no dash | Deslocamento grande ou ajuste sem varrer o caminho | Compare distância por tick, sweep e ajuste em várias espessuras |
| Escorrega da plataforma móvel | Ordem, referencial ou atraso visual | Compare posições no mesmo tick; desligue só a interpolação |
| Pula com impulso errado | Velocidade antiga, dobrada ou limitada | Registre a velocidade atual, a guardada e a aplicada, e o deslocamento |
| Gruda ou muda de alvo | Área, histerese, prioridade, saída ou alvo inválido | Mostre pontos e motivos; aperte contra o alvo e bloqueie o caminho |
| Golpe parece teleporte | Warping, passo, animação ou correção de rede | Compare raiz, cápsula e modelo; limite só o warping; teste local e online |
| Parece estar no chão, mas cai | Contato, hitbox, câmera ou sombra | Mostre a colisão e o centro dos pés; compare uma câmera ortográfica de debug |
| Só falha com FPS irregular | `dt` grande, evento perdido, passos atrasados, filtro ou render | Repita horários e frames; ligue a fila de eventos **sem mudar a física** |
| Só falha online | Previsão, reconciliação, tick ou evento repetido | Grave os dois lados por ID e tick. Teste sem atraso e adicione atraso, jitter e perda |
| Parece injusto, mas o log está certo | Feedback, câmera, escala, regra inesperada ou ajuda ambígua | Peça uma previsão **antes** de mostrar os dados. Mude só a apresentação, depois só a regra |

## Medidas

Registre versão, preset, tick, escala, câmera, dispositivo e FPS.

| Área | Meça |
|---|---|
| Arranque | t10, t50, t90, tempo e distância até o limite; t90 ou t95 em curvas exponenciais |
| Parada e inversão | Tempo, distância e excesso, a partir de várias velocidades |
| Giro | 45°, 90°, 180°, raio e velocidade perdida; corpo e movimento separados |
| Pulo | Altura mínima e máxima, subida, descida, tempo, `vy` e impacto |
| Alcance | Parado, correndo, com hold e para alturas diferentes; simulação e fase |
| Ar | Aceleração, inversão, correção máxima, velocidade e limite de queda |
| Ações | Ganho, momento, carga, bloqueio e saída do pulo duplo, wall jump e dash |
| Superfícies | Velocidade, contato, degraus, descida e impulso herdado |
| Assistências | Aceite por tick, distância e ângulo extras, consumo, motivo e cargas |
| Resposta | Evento até lógica, velocidade, primeira imagem, efeito e volta do controle; mediana **e** p95 |
| Consistência | Estado por tick, sucesso, erro, perda e duplicação |
| Animação | Distância do modelo à cápsula, deslizamento dos pés, warping e eventos |

## Latência

Para medir o movimento inteiro, filme o controle e a tela. Conte do primeiro frame com
o botão totalmente pressionado até a primeira reação. Em 60 FPS, cada frame da gravação
representa 16,7 ms. A precisão final também depende do alinhamento, da câmera e da tela.
Só subtraia a latência da tela se ela foi medida nas mesmas condições.

- **FPS e latência são diferentes.** Um jogo a 30 FPS pode responder antes de outro.
- Input, física, eventos e render podem somar frames se rodarem na ordem errada. Em um
  modelo antigo e simples, o melhor caso leva até 3 frames. Não é um limite atual.
- Em um estudo de navegação em primeira pessoa, com 30 pessoas, desempenho e qualidade
  pioraram de forma linear entre 25 e 375 ms.
- **Não use 300 ms como meta.** Um resumo sobre platformer não encontrou piora da
  experiência com atraso **constante** até esse valor, mas outro trabalho do grupo indica
  piora. Jitter também prejudicou. Os artigos completos não foram lidos. Defina a meta
  com sua tarefa, seu hardware e seus jogadores.

## Erros de intenção

Para avaliar uma assistência, classifique cada tentativa:

| Resultado | Significado |
|---|---|
| Verdadeiro positivo | A ajuda fez o que a pessoa queria |
| Falso negativo | A pessoa queria, mas o jogo recusou |
| Falso positivo | A ajuda fez algo que a pessoa não queria |
| Verdadeiro negativo | O jogo não ajudou quando não deveria |

Reduzir recusas erradas costuma aumentar ações sem querer. Por isso, **passar mais no
obstáculo não basta para aprovar a ajuda**. Use input, trajetória, vídeo e uma pergunta
logo depois. O log sozinho não mostra a intenção.

Os estudos sobre assistências são fracos. Uma dissertação de 2026 encontrou médias de
habilidade percebida de 5,5 sem ajuda, 5,5 com ajuda invisível e 5,63 com ajuda visível.
A versão invisível **também** mudou gravidade, velocidade, queda e corte do pulo. Os
trechos lidos não informavam a amostra final. Use isso como ideia de teste, não como
prova.

## Playtest

1. Escreva antes a hipótese e o risco. Exemplo: "o coyote reduz pulos atrasados sem
   aumentar pulos sem querer".
2. Faça os testes automáticos. Compare uma variável ou efeito por vez em fases que não
   foram ajustadas para a nova versão.
3. Use comparação cega, com ordem equilibrada ou aleatória e tarefas equivalentes.
   Equilibre experiência e dispositivo e dê um tempo de adaptação.
4. Antes de explicar a ajuda, pergunte: o que tentou? O que esperava? O que aconteceu?
   Consegue repetir? **Depois**, peça notas de controle, justiça e peso. Evite perguntas
   como "ficou mais responsivo?".
5. Compare acertos, erros de intenção, tempo, comentários e vídeos. Inclua iniciantes,
   experientes, pessoas com dificuldades motoras e quem desliga as ajudas.
6. Para medir domínio, faça uma sessão posterior. Cinco minutos mostram uma primeira
   impressão.
7. Informe amostra, variação, limites e o que piorou. Um teste pequeno encontra
   problemas, mas não representa todo o público.

## Critérios

Defina **antes do teste**: tolerâncias para altura e tempo; nenhum consumo duplicado;
nenhuma correção acima do limite; estado correto em cada tick; e latência p95 dentro da
meta do projeto. Nos playtests, defina a melhora esperada, o máximo de ações sem querer e
os grupos que não podem piorar. Não há uma meta universal de milissegundos, uma amostra
ideal ou um questionário validado só para movimento nesta pesquisa.

Aprove a mudança só se o sintoma melhorar **sem** prejudicar os alcances, as ações que
já funcionavam e a leitura.
