# Diagnóstico, métricas e playtest

As tabelas e métricas são propostas de engenharia, montadas com as fontes citadas. Elas
**não foram testadas** em uma engine ou com jogadores.

**Sumário:** como começar · sintomas · pacote de evidências · métricas · testes
automáticos · playtest

## Como começar

Grave os dados antes de mexer na suavização. **Desligue uma camada por vez.** O software
mede entrada na parede, tempo, atraso e visibilidade. Pessoas avaliam compreensão,
controle e conforto.

- Mostre câmera ativa, estado, FOV, blends, causas e testes de colisão. Uma câmera de
  debug externa e formas que ficam na tela ajudam a achar diferenças entre malha e
  colisão. Para seleção de alvo, mostre notas e motivos de recusa.
- Teste nesta ordem: marcador fixo na câmera → objeto com velocidade constante → câmera
  simples com movimento conhecido → personagem → animação. Use FPS irregular.
- Teste também blends entre câmeras que funcionam sozinhas, cantos, morros, obstáculos
  finos, quedas, transições, limites de pitch e inversões.
- **Mudanças tardias simples quebram a câmera.** Haigh-Hutchinson cita o tempo de
  abertura de uma porta, que pode separar a câmera do jogador.

## Sintomas

| Sintoma | Causas possíveis | Como separar | Primeira correção |
|---|---|---|---|
| Só o personagem treme | Passo fixo, animação ou rede | Siga um objeto movido pelo tempo; desligue a animação; compare estado bruto e interpolado | Interpolar e usar o mesmo tempo |
| Mundo e personagem tremem | Câmera, shake, FOV ou colisão | Congele rotação, distância, FOV, colisão e shake, um por vez | Corrigir a camada que varia |
| Um marcador fixo na câmera treme | Debug, desenho atrasado ou ritmo dos frames | Compare a matriz da câmera e o frame capturado | Corrigir o debug ou o desenho primeiro |
| Treme só com suavização e velocidade | `dt`, tempos diferentes ou alvo tratado como parado | Velocidade constante com `dt` irregular | Tempo certo e integração do trajeto |
| Trancos regulares | Batida entre física e desenho, coleta de lixo ou streaming | Compare tempo, passos e eventos | Corrigir ritmo e interpolação |
| Vai e volta perto da parede | Raio liga e desliga, pivot na parede, margem ou suavização depois da colisão | Mostre sweep, impacto, sobreposição e cada pose | Volume, pivot seguro, histerese e verificação final |
| Mostra o interior da parede | Near plane, raio, malha fora da colisão, blend ou shake | Mostre cantos, near plane e colisões; desligue blend e shake | Volume calculado e teste depois dos efeitos |
| Alterna entre esquerda e direita | Whiskers empatados ou yaw perto de ±180° | Mostre notas, lado e diferença de yaw | Um dono, histerese ou rota definida |
| Gira sozinha após o stick | Ajuda sem espera ou dois donos | Gráfico de input, dono e yaw; desligue as ajudas | Espera, cancelamento e prioridade manual |
| Olhar parece pesado | Suavização do input, FPS, deadzone ou latência | Meça input bruto, yaw, frame e tela; desligue a suavização | Tirar atraso desnecessário e ajustar a curva |
| Muda a direção após corte | A referência do input mudou | Segure o stick durante o corte | Manter ou fazer a transição da direção antiga |
| Tiro bate na cobertura com a retícula livre | Parallax, cano na parede, filtro ou origem | Mostre câmera → alvo, mão → cano e cano → alvo | Regra e aviso de bloqueio |
| Tiro acerta atrás do personagem | O teste da câmera começa muito atrás | Mostre impacto e plano do personagem | Início seguro e verificação próxima |
| Alvo troca sem querer | Notas iguais, stick oscilando ou lista instável | Congele o input; mostre notas, IDs e cooldown | Margem, zona neutra e desempate estável |
| Lock-on gira rápido ao lado do alvo | Distância perto de zero e ponto animado | Gráfico de distância e yaw; use um ponto fixo | Zona próxima e limite de yaw |
| Chefe ocupa tudo ou some | Foco no centro, pitch no limite ou arena apertada | Mostre esferas, pés, área segura e limites | Pontos úteis, recuo limitado, arena e indicador |
| Zoom "respira" | FOV, distância e grupo disputam | Gráfico de FOV, distância, tamanho e alvos | Um dono e parâmetros ligados |
| Grupo salta quando alguém morre | Peso ou alvo some em um frame | Mostre pesos e IDs no evento | Remover aos poucos |
| Shimmer em pixel art | Grades diferentes, escala ou subpixel | Congele a câmera; mova devagar em várias escalas | Uma grade e saída subpixel coerente |
| Mal-estar sem erro numérico | FOV, aceleração, bob, blur, exposição, tela ou sensibilidade | Uma mudança por vez, em ordens e sessões diferentes, com consentimento | Opções e redução da causa provável |

## Pacote de evidências

Grave frame e horários, `dt`, passos, input bruto e processado, câmera ativa e dono de
cada parâmetro. Inclua alvo e pivot, brutos e visuais; yaw, pitch, distância e FOV antes
e depois; ponto na tela; sweep e impacto; visibilidade; peso e ID do lock-on; e motivo de
cada transição.

Grave também vídeo **com o mesmo horário**. Faça replays repetíveis quando possível. Se
os desenhos de debug mudarem o ritmo dos frames, grave também sem eles.

## Métricas

- **Segurança:** frames e duração com near plane inválido; maior entrada na parede; usos
  do plano B. Veja cada cenário, não só a média.
- **Visibilidade:** porcentagem visível e maior tempo escondido do personagem, alvo,
  ataque, plataforma e área de pouso; tempo fora da área segura; menor tamanho em pixels.
- **Movimento:** velocidade, aceleração e jerk de yaw e pitch; deslocamento na tela;
  mudanças de FOV e distância; inversões por segundo. Separe input, automação e efeito.
  **Valor baixo não prova conforto.**
- **Resposta:** tempo do comando ao yaw, atraso em rampa e tempo do clique à tela.
  Informe mediana, p95 e piores casos.
- **Transições e lock-on:** maior salto, direção invertida, trocas por minuto com e sem
  intenção, flicks certos, tempo para travar, perdas por oclusão e tiros bloqueados.
- **Custo:** CPU, GPU, raios, sweeps e fades no aparelho mais fraco. Se um teste for
  dividido entre frames, mostre a idade dos dados.

## Testes automáticos

Combine:

- FPS fixo nos limites, FPS irregular, pausa, câmera lenta, frame longo e troca de FPS;
- parado, velocidade constante, aceleração, inversão, pulo, queda, dash, teleporte e
  plataforma móvel;
- giro no limite, passagem por ±180° e stick pressionado durante corte;
- canto, porta que fecha, corredor, coluna, teto, morro, água, objeto fino, parede móvel
  e início sobreposto;
- cada proporção, resolução, FOV, área segura e tela dividida;
- inimigo perto, acima, voando, gigante e escondido; grupos, mortes e troca de time;
- mira na cobertura, troca de ombro, projétil e parede junto ao cano;
- todas as opções, remapeamento, perfis e intensidade zero.

**Regras sempre verdadeiras:** valores finitos, quaternion normalizado, FOV e clip
planes válidos, limites obrigatórios respeitados e **um dono por parâmetro**. Em um caso
impossível, o teste espera um **plano B explícito**.

## Playtest

Inclua novatos, especialistas, pessoas sensíveis a movimento e vários dispositivos.
Peça consentimento, avise sobre sintomas possíveis, deixe parar a qualquer momento e interrompa se houver mal-estar.

- **Tarefas:** achar a ameaça, prever o pouso, voltar pela rota, trocar de alvo, acertar
  perto da parede, sair de um cerco e explicar o que aconteceu.
- **Perguntas:** "O que você tentou olhar?", "Quando a câmera agiu por você?" e "Sentiu
  algum desconforto?".
- **Medidas:** erros, tempo, ajustes de câmera e alvos perdidos. A telemetria mostra
  **quando**; a conversa ajuda a entender **por quê**.
- **Defina antes** o critério de aprovação e compare com uma versão base. Não aprove pela
  falta de reclamações, por uma média boa ou só pela opinião da equipe, que já se
  acostumou. Separe bug, equilíbrio e preferência.
