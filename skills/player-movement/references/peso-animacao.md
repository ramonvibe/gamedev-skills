# Peso, animação e resposta

**Sumário:** onde mostrar peso · quatro tempos · cancels e recuperação · quem controla o
movimento · contato · estudos · testes

## Onde mostrar peso

Mostre uma reação cedo. Depois, leve boa parte do peso para a trajetória, o contato e a
recuperação. Esta divisão é uma recomendação de design:

| Parte | Como comunica peso | Custo para o controle |
|---|---|---|
| **Antes do efeito** | Agachar, recuar ou carregar | **Alto**, se bloqueia o efeito ou o cancelamento |
| **Durante** | Trajetória, velocidade, pouco controle e arcos | Médio: muda alcance e previsão |
| **Contato** | Compressão, som, vibração, poeira e câmera leve | Baixo, se não travar input nem esconder perigos |
| **Depois** | Follow-through, recuperação e inércia | Ajustável com cancel ou buffer |

Antecipação de menos enfraquece o golpe; demais tira o controle. A dose depende do
projeto. Use-a se o **compromisso** fizer parte da decisão, não para esconder atraso.

Em NPCs, uma antecipação maior avisa o jogador. **Não copie esse tempo para o jogador.**

Derek Daniels diz que jogadores esperam um pulo imediato, mesmo que pareça arcade.
A antecipação também pode **ler o input**. Segundo uma wiki da comunidade, em *Smash*,
soltar o botão durante o jump squat faz um short hop.

Jonathan Cooper trata a antecipação como uma troca que depende do projeto. Decida pela
intenção e teste com pessoas **jogando**.

## Quatro tempos

Meça cada ação separadamente. Na mesma build, dois comandos podem responder em tempos
bem diferentes:

1. input → primeira pista visível;
2. input → primeiro deslocamento;
3. input → efeito no jogo;
4. fim do efeito → volta do controle.

| Resultado | Ajuste primeiro |
|---|---|
| A pista é rápida, mas o efeito demora | Reduza a antecipação ou deixe o compromisso mais claro |
| O efeito é rápido, mas não se vê | Pose, contato e som |
| O controle demora a voltar | Cancels, buffer ou recuperação menor |

Se a resposta precisa ser imediata, aplique o impulso no primeiro tick da ação, mesmo
que o clipe continue depois. Um evento de animação processado depois da lógica pode
atrasar o efeito.

## Cancels e recuperação

- Marque nos dados: frame do efeito, primeiro frame cancelável, ações permitidas,
  direção travada, janela de warping, velocidade herdada e fim real.
- **Devolva o controle antes do fim do clipe** quando fizer sentido. Com novo input, a
  ação interrompe a animação; sem input, a animação termina. Assim, a resposta melhora
  sem cortar sempre o follow-through.
- **Cancel parcial** vale em certas janelas; **completo**, a qualquer momento. Com
  **buffer**, o comando espera a janela; no modo **instantâneo**, ele precisa chegar
  dentro dela. Para combate, Eric Williams defende que um comando novo possa substituir
  o que está guardado.
- Liberdade não é uma regra. Um ex-designer de *God of War* relata cerca de 4.000
  ligações de cancel em *God of War II*. Quase todos os ataques básicos podiam ser
  cancelados antes do acerto. Os especiais L1 fortes só podiam depois do acerto, por
  equilíbrio e para ensinar o risco. Ele descreve *Ninja Gaiden* como um jogo sem
  cancels antes do acerto. Frame data e equilíbrio de combate são outro trabalho.
- Separe evasão, locomoção, ataque normal e compromisso forte. Evasão costuma ter
  prioridade. Compromisso pode ter espera, se ela for visível e previsível.
- **Um cancel não pode repetir impulso, som, custo ou acerto** que já aconteceu. Use um
  ID por evento.

## Quem controla o movimento

| Método | Vantagem | Custo |
|---|---|---|
| **Código** move o personagem | Controle direto | Pés deslizam ou o corpo gira mal se o clipe não combina |
| **Animação (root motion)** move o personagem | Pés firmes, presença e peso | Fica lento se os dados forem lentos |
| **Mistura** a cada frame | Dá para ajustar | Troca parte de um problema pelo outro |
| **Os dois se movem**, com correção e distância máxima | Resposta da simulação e parte da animação | O modelo pode sair da colisão e parecer arrastado |

- Defina um dono **por fase**, como código na locomoção e root motion em uma execução.
  Troque uma vez por tick, com velocidade de saída definida.
- Corrija posição e rotação separadamente. Correções proporcionais ao movimento
  costumam aparecer menos em paradas e curvas. Limite a distância entre modelo e cápsula.
- Compare velocidade, aceleração e giro dos clipes com os da simulação.
- Olhar para a direção desejada pode fazer a resposta **parecer** mais rápida sem girar
  o corpo.
- **Motion warping:** ajuste posição e rotação só em trechos marcados, normalmente até
  o contato. Defina alvo, limite, caminho livre e cancelamento. Se ele aumenta o alcance
  do golpe, inclua essa distância no equilíbrio.

## Contato

- Em *Titanfall*, uma "mola" da câmera proporcional à altura da queda deixou o pouso
  mais convincente **sem mudar o movimento**. Alguns jogadores ficaram desconfortáveis
  quando a câmera balançava e a mira continuava no centro. Teste o conforto.
- *Celeste* muda escala, som da superfície e vibração ao pousar, conforme a queda. Para
  o tropeço, exige mais de 50 px de queda, velocidade para baixo ≥ 160 px/s e velocidade
  horizontal ≥ 90 px/s. São limites para a escala de 320×180.
- Em *Psychonauts 2*, som e poeira vêm sobretudo da animação. A poeira muda com o piso,
  e os clipes acompanham as fases do pulo, com variações.
- O som não deve prometer um resultado que ainda pode ser cancelado. Varie por força,
  superfície e massa, sem esconder sinais importantes. Permita reduzir shake, balanço e
  vibração.

## Estudos

- Em um resumo, o controle menos responsivo piorou desempenho e percepção de controle.
  Quem só **assistia** achou o movimento mais natural melhor; quem **jogava** não deu
  nota maior a ele. O artigo completo não foi lido. **Avalie jogando**, não só em vídeo.
- Uma revisão indica que física simulada e efeitos bem apresentados podem criar uma
  experiência parecida. Easing, animação, som e vibração também comunicam peso.
- Não foi encontrada uma duração ideal de antecipação, recuperação ou pouso, nem um
  teste que isole som, câmera e animação no peso do personagem.

## Testes

- Compare a mesma trajetória com a apresentação ligada e desligada.
- Use um cubo sem animação. Se ele também demora, a causa não é só o clipe.
- Faça os cancels antes, durante e depois do efeito e confira os IDs.
- Meça a distância entre modelo e cápsula e o deslizamento dos pés em cada fase, sem
  confundir esse erro com a interpolação.
