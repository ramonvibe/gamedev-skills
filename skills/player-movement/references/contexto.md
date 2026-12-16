# Escolhas por gênero e dispositivo

**O gênero define risco, compromisso e informação. O dispositivo define precisão, toque
e ruído. Ajuste os dois separadamente.** As tabelas são recomendações de design, não
parâmetros comprovados.

**Sumário:** skills especializadas · sensação → técnicas · gênero · terror, veículos e
3D · combate, stealth e cozy · dispositivo · evidência sobre controles e toque

## Skills especializadas

Se existirem, use também: `movimento-plataforma-3d` para obby e pulos de precisão em 3D;
`movimento-traversal` para escalada, mantle, wall run, slide, balanço e planeio; e
`movimento-competitivo` para shooters e PvP. Para combate, terror, stealth e jogos
cozy, a pesquisa de 02/12/2026 achou pouca evidência, então ficam aqui.

## Sensação → técnicas

A tabela indica **direções, não valores**. Ela é uma inferência de design, apoiada em
opiniões de praticantes e em *Titanfall*. Um estudo de 2015 mediu como aceleração e
desaceleração mudam a sensação em um platformer 2D, mas a pesquisa não leu os
resultados.

| Sensação | Aceleração e freio | Giro | Controle no ar | Animação × física | Câmera | Som |
|---|---|---|---|---|---|---|
| **Peso** | Rampa longa, freio com skid | Limitado; perde velocidade ao virar | Baixo | Root motion aceitável; antecipação | Mais inércia; pouso com impacto | Passos graves; pouso pela altura |
| **Agilidade** | Rampa e freio curtos | Quase instantâneo | Alto; pulo duplo ou dash | Código decide; animação acompanha | Responsiva | Sons curtos |
| **Velocidade e fluxo** | Máxima só ao manter o input; impulsos encadeados | Curvas preservam momentum | Médio; mantém a velocidade horizontal | Física preserva momentum | FOV e inclinação com a velocidade | Vento cresce com a velocidade |
| **Precisão** | Curta e simétrica, sem passar do ponto | Instantâneo | Alto e consistente | Animação nunca atrasa o input | Estável; sem giro no ar | Pouso nítido; sombra |
| **Vulnerabilidade** | Lenta; sprint curto com stamina | Limitado, inclusive a câmera | Baixo | Interações longas | Próxima; visão restrita | Respiração e passos audíveis |
| **Poder** | Rápida, com cancels | Instantâneo ou com snap ao alvo | Alto | Exagerada, mas cancelável | Shake e hit stop em ações fortes | Impactos fortes |
| **Brincadeira** | Física com exagero e tropeços | Com inércia cômica | Médio | Reações físicas | Mais distante | Sons cômicos; squash and stretch |

- Ar e gravidade se ajustam juntos. Controle no ar baixo demais impede corrigir a
  trajetória e parece pesado.
- **Movimento lento não é input lento.** Mantenha a latência baixa mesmo com aceleração
  baixa.
- Câmera, som e animação podem criar a sensação **sem mudar a física**. Mas mover a
  visão sem input pode causar enjoo.
- Preferência declarada não é sensação vivida. Teste com A/B cego, escala de adjetivos
  como "pesado ou leve" e uma tarefa cronometrada. Compare o que as pessoas dizem com o
  desempenho.

## Gênero

| Gênero | Movimento | Ajudas para testar | Cuidado |
|---|---|---|---|
| **Plataforma de precisão** | Parada, inversão e pulo reproduzíveis; alcance claro | Coyote, buffer e cantos pequenos; hitbox coerente | Inércia pode ser a mecânica principal; ajuda não vira requisito |
| **Ação ou combate** | Andar, escapar e atacar separados; recuperação e cancels claros | Buffer por ação, direção guardada, avanço limitado | Fila longa, alvo errado, alcance escondido ou invencibilidade extra |
| **Shooter** | Aceleração compatível com tiro; câmera estável; strafe e momentum conforme o jogo | Coyote e degraus ao se mover pelo cenário | Enjoo, justiça em PvP ou vantagem de velocidade |
| **Terror** | Restrições criam tensão, com input confiável | Ajuda discreta em portas, degraus e interações; coyote só se houver pulo | Vulnerabilidade não deve vir de atraso ou câmera ruim |
| **Corrida ou veículo** | Aderência, raio por velocidade, deslize, contraesterço, recuperação e câmera | Estabilidade e direção ajustáveis; ajuda curta em bordas, se houver traversal | Um único "fator de drift" mistura causas; coyote e buffer só com pulo, boost ou drift adequado |
| **Top-down** | Parada e diagonal justas; mover e mirar separados | Cantos, esquiva guardada, snap discreto | Deslizar para perigo ou guardar a direção errada |
| **Plataforma 3D** | Profundidade; controle relativo à câmera; pulo parado e correndo | Ajuda no pouso, pequenos ajustes de borda, alvo explícito e coyote | Borda errada, direção que muda com a câmera ou sombra enganosa |

Muitos jogos misturam gêneros. **A fantasia e o desafio vêm antes do rótulo.**

## Terror, veículos e 3D

- **Terror:** em *Dead Space*, a equipe aumentou a corrida e o giro após críticas em
  focus tests. Atmosfera, situação e tempo já criavam tensão. Outro autor defende que o
  combate desajeitado ajuda *Silent Hill 4*. Vulnerabilidade pode ser uma meta; input
  ruim **não é a única forma** de criá-la.
- **Veículos:** muitos jogos reduzem o ângulo das rodas em alta velocidade. O exemplo de
  10° para 2° em um guia é didático, não vem de um jogo lançado. Em física realista,
  massa, suspensão, torque e pneus se misturam. Em direção arcade, dá para controlar a
  curva por velocidade e mudar para deslizamento depois de um limite. Só aplicar forças
  genéricas pode deixar o carro sempre escorregando. A Criterion descreve a boa direção
  como física sólida com ajustes, câmera e assistências.
- **Plataforma 3D:** *Super Meat Boy 3D* usa oito direções e ângulos de 45° nas fases,
  para facilitar a previsão. Um círculo no chão e uma linha até ele ajudam a ver a
  profundidade. Foi a escolha para um jogo de precisão, não uma regra para exploração.
  A pesquisa não prova que uma sombra circular seja sempre melhor que uma realista.

## Combate, stealth e cozy

**Pouca evidência primária.** Use como hipóteses para testar.

- **Combate 3D:** o eixo é **compromisso × resposta**. Rolagem longa com poucos frames
  de invencibilidade e recuperação longa dá peso; dash curto e cancelável dá agilidade.
  Defina de quais estados se entra na esquiva e quais estados a cancelam. Gire livre ao
  andar e limite o giro durante ataques, com uma janela curta de ajuste no início. A
  distância da esquiva deve cobrir os ataques de área comuns. Se a invencibilidade for o
  principal valor da esquiva, posição e leitura perdem peso. Um relato indie mostra
  invencibilidade dada também após esquivas falhas, por bug. A pesquisa não achou
  números oficiais de frames de invencibilidade ou giro.
- **Stealth:** em *Mark of the Ninja*, todo ruído que os inimigos podem ouvir aparece
  como um raio na tela, e luz e sombra são binárias. No protótipo, com andar furtivo,
  andar e correr, **ninguém usava a velocidade de andar**. Prefira 2 ou 3 velocidades,
  cada uma com troca clara entre ruído e velocidade. Inimigos mais barulhentos que o
  jogador ajudam a localizá-los. As fontes são 2D; faltam fontes de stealth 3D.
- **Terror:** a Frictional começa pelo objetivo emocional e diz que upgrades de armas
  destroem o horror. Também afirma que é difícil medir o efeito pelo que os jogadores
  dizem. Com perseguidores, rotas e portas devem decidir a fuga, não colisões em quinas.
  Repetir uma morte transforma medo em tédio. Mortes repetidas no mesmo ponto indicam
  frustração. Não há números publicados.
- **Cozy:** em *A Short Hike*, mover e planar foram feitos para serem divertidos por si
  só. Quedas sem punição, volta rápida ao chão seguro e planeio como rede de segurança
  são hipóteses de design. Observe se as pessoas se movem só por diversão.

## Dispositivo

Deadzone, curva e layout são trabalho dos controles. Aqui, importam os efeitos no
movimento:

| Dispositivo | O que muda | Teste |
|---|---|---|
| **Teclado** | Direções digitais e mudanças bruscas; pode haver limite de teclas simultâneas | Teclas opostas, diagonais e várias teclas. Uma curva de aceleração pode ajudar, mas atrasar a precisão |
| **Gamepad** | Direção e intensidade; ruído, excesso e retorno da mola | Centro, diagonais e soltura. Uma defesa curta contra a inversão indesejada ao soltar custa tempo em inversões reais |
| **Toque** | Pouco tato; o polegar cobre a tela e muda de posição | Alcance, áreas seguras, perda do dedo e vários tamanhos de tela. Só aumente o buffer se os dados mostrarem toques cedo demais |

- **Troca durante o jogo:** uma pequena perda de precisão não deve zerar a velocidade,
  reiniciar janelas ou transformar um botão já pressionado em um novo toque. Em PvP,
  registre quais assistências estavam ativas.
- **Acessibilidade:** quando o jogo permitir, deixe ajustar separadamente movimento,
  janelas, repetição ao segurar e força da câmera. "Mais assistência" não é uma só
  escala.

## Evidência sobre controles e toque

- Um estudo de 2016 testou **três controles**, um de cada modelo: Xbox One, PS4 e Xbox
  360. O módulo máximo lido passou de 1: 1,264, 1,100 e 1,277. Limite-o a 1.
- O maior retorno da mola na horizontal foi de 0,777, no Xbox One testado. Em alguns
  testes, quatro jogos viraram o personagem ao soltar. **Não use 0,777 como deadzone:**
  isso acabaria com quase toda a faixa útil.
- O mesmo estudo mediu deadzones de 0,358 em *Limbo* e 0,5 em *Super Meat Boy*. São
  medidas históricas, não recomendações.
- Em 2010, 12 pessoas morreram 150% mais no iPhone 3G que no Nintendo DS Lite, e
  terminaram a fase 42% mais rápido no DS. São aparelhos antigos e diferentes; a
  diferença não pode ser atribuída só ao toque nem aplicada a celulares atuais.
- Em um jogo com dois sticks, outro estudo teve melhor resultado com toque. Mover por
  inclinação e mirar por toque chegou perto, mas mirar por inclinação atrapalhou a
  navegação em alguns casos. Só o resumo foi lido. **O melhor controle depende da
  tarefa.**
- Não foram encontrados dados atuais que comparem teclado, gamepad e toque no mesmo
  pulo, nem parâmetros comparáveis para todos os gêneros.
