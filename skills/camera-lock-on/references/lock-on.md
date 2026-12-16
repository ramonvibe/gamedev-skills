# Lock-on e troca de alvo

A conta de giro próximo foi refeita em 01/12/2026. O que não cita uma fonte é uma
recomendação de design. Não foram encontrados os pesos completos de um jogo AAA nem um
estudo controlado sobre flick, cooldown ou lock forte e fraco.

**Sumário:** quatro partes · estados · escolher · trocar · manter e soltar ·
enquadramento · alvo muito próximo · chefe e voo · grupos · movimento · mira e online ·
patentes · testes

## Quatro partes

**Seleção, câmera, orientação e movimento** são sistemas separados. Separe também:

- `visualLock`: alvo enquadrado pela câmera;
- `attackTarget`: alvo usado pelo ataque;
- `softAimHint`: sugestão para a mira.

Eles podem ser o mesmo alvo, mas o jogador precisa saber quando não são. Em *Armored
Core VI*, o *Target Assist* alinha a câmera e o mecha, enquanto as armas demoram a se
alinhar. Ele pode ser desligado. **Câmera travada não garante acerto.** Regras de aim assist
ficam fora desta skill.

## Estados

Use `Livre`, `Adquirindo`, `Travado`, `Oculto` (com tempo de tolerância), `Trocando` e
`Liberando`. Guarde **ID estável**, último ponto visto, motivo, tempo, input e câmera
anterior.

Defina uma saída para morte, remoção, fase do chefe, teleporte, troca de cena, cutscene,
troca de time e respawn. **Nunca guarde só uma referência que possa apontar para um
objeto reutilizado.**

## Escolher

```text
para cada alvo possivel:
    validar ID, vida, time, alcance, fase e regra de visao
    se o ponto principal nao servir, testar outro (se permitido)
    tela      = proximidade do foco na tela           # 0..1; alvo na frente
    direcao   = alinhamento com a intencao            # separado de "tela"
    distancia = 1 − limitar(dist/alcance, 0, 1)
    nota = soma(peso_do_modo_i · valor_i)
    registrar cada parte e o motivo da recusa
se nenhum for valido: usar uma regra clara; nao manter um ID antigo por acidente
desempatar por nota e depois por ID; exigir vantagem sobre o alvo atual
```

- **Condição e nota são diferentes.** Em *Psychonauts 2*, um exemplo de pegar objetos
  usa peso 1 para a tela, 3 para a distância e **0 para a linha de visão**. Ela bloqueia
  o alvo, mas não dá pontos. Outro modo dá mais peso à tela. O jogo usou cerca de 70
  buscas e 90 condições. **Isso mostra o tamanho desse projeto, não uma meta.**
- Use a mesma escala nas notas. Direção e centro da tela podem contar a mesma intenção
  duas vezes.
- **Calcule a direção antes do giro causado pelo lock-on.** Se o alvo muda a câmera e a
  câmera muda a nota, o sistema pode se alimentar sozinho.
- Um devlog indie usa a direção do stick, um cone, distância normalizada, margem e
  cooldown. Direção pesa mais que distância, e o alvo não troca com o stick parado. Um
  cooldown longo pode impedir uma troca urgente.
- Um resumo automático da palestra sobre *God of War* (2018) cita a mistura de movimento
  e câmera e a regra de não escolher alvos fora da tela. Também cita a preferência por
  um alvo válido em vez de um golpe no vazio. A palestra completa não foi vista: **use
  como pista**.

No debug, mostre alcance, área na tela, notas, IDs e **motivos de recusa**.

## Trocar

- O flick vale ao passar de um limite. Para usar outro, o stick precisa voltar a uma
  zona neutra **menor**.
- Compare os alvos na tela **no momento do input**, só no lado pedido. Escolha pelo
  ângulo, depois pela distância e prioridade.
- Se não houver outro alvo, mantenha o atual e avise. Só dê a volta na lista se essa for
  uma regra clara.
- A troca **manual** vence a margem do sistema automático. Um buffer pequeno pode juntar
  eventos de frames diferentes.
- Adapte para teclado, mouse, gamepad e toque.

## Manter e soltar

- **Adquirir não é manter.** Use um alcance de saída maior que o de entrada, histerese na
  tela e tolerância à oclusão. O alvo não precisa continuar no centro.
- Uma coluna fina não deve soltar o alvo na hora. Uma parede pode bloquear o ataque
  **sem** tirar o alvo da câmera.
- Quando o alvo morre, escolha entre soltar, esperar ou trocar. Só troque sozinho se a
  próxima ameaça for clara e o movimento da câmera for pequeno ou opcional.
- Depois de soltar manualmente, não trave de novo com o mesmo input.

## Enquadramento

Garanta espaço para o personagem, o chão e a área do ataque. Depois, inclua as partes
**úteis** do alvo. O pitch é `atan2(altura, distancia_horizontal)`. Limite o pitch, a
velocidade angular e a área visível. Depois de mudar ombro ou distância, verifique a
colisão.

## Alvo muito próximo

Com velocidade lateral relativa `s` e distância horizontal `d`, a direção gira a `s/d`.
A 6 m/s e 1 m, são 6 rad/s, cerca de **344°/s**.

Não force a câmera a acompanhar isso. Em uma **zona próxima**, segure ou reduza a
influência do yaw. Saia dela a uma distância maior, faça um blend e aceite input manual.
O corpo pode olhar para o alvo mesmo quando a câmera está limitada.

## Chefe e voo

- Use vários pontos, como cabeça, tronco e ponto fraco. Cada um precisa de peso,
  visibilidade e histerese. Mude o foco da câmera **sem mudar a hitbox**.
- Antes do limite de altura, afaste a câmera se houver espaço. Depois, mostre o ataque e
  o chão, use um indicador e deixe o resto do corpo sair da tela. **Não mostre o chefe
  inteiro se isso deixar o personagem e os ataques difíceis de ver.**
- Quando o alvo estiver quase acima, mantenha o último yaw estável.
- **Projete câmera e arena juntas.** A equipe de *Skyward Sword* citou o conflito entre
  uma câmera boa para lutar e um chefe enorme. A arena em espiral mostra o chefe subindo
  por cima, e a câmera teve uma solução própria.
- Um artigo critica a câmera de *Dark Souls III* por focar as pernas de chefes enormes.
  É análise do autor, não declaração do estúdio.
- A pesquisa não encontrou um algoritmo comprovado para voo ou grandes alturas. Teste
  essa parte com mais cuidado.

## Grupos

- O alvo travado não deve esconder outras ameaças. Combine IA, setas, som e tempo de
  reação. **Não gire a câmera para cada ameaça.**
- Em *Ocarina of Time*, os outros inimigos esperavam enquanto um lutava, e a trava depois
  passava para o próximo. Os desenvolvedores explicaram isso anos depois. Não prova que
  todo jogo deva ter um atacante por vez.
- O resumo de *God of War* cita agressores em uma área visível e setas para os que estão
  fora da tela: vermelha para ataque e branca para inimigo parado. Use como pista.
- No PvP, número de atacantes, ajuda e indicadores afetam o equilíbrio. O servidor não
  deve enviar dados que o jogador não pode ter.

## Movimento

Esquerda e direita podem seguir a **câmera** ou uma **órbita em volta do alvo**. Deixe
essa regra clara. Para orbitar:

- Use `radial = normalizar(alvo − jogador)` no chão e a direção perpendicular a ela.
- Perto de zero, mantenha a direção anterior ou volte à câmera.
- Passos retos aumentam o raio da órbita. Corrija isso **com limite**, sem atravessar
  paredes nem cancelar recuos.
- Defina quando a referência fica fixa em saltos, esquivas, root motion e rede.

## Mira e online

Ver um alvo e poder atacá-lo são testes diferentes. O servidor confirma alvo, linha de
visão, alcance e tempo. **A câmera do cliente não prova um acerto.**

## Patentes

A pesquisa achou patentes da Nintendo sobre atirar em outro alvo mantendo o principal e
orbitar (**US 8.834.245**) e outra patente sobre câmera e troca de ombro (**US
9.327.191**). O Google Patents as mostrava ativas até 27/04/2031 e 06/10/2033. Esses
dados podem mudar ou estar incompletos. **Não copie o método descrito nelas.** Se o
jogo usar algo parecido, peça uma análise jurídica. Isto não é orientação jurídica.

## Testes

- Nenhum, um, dois quase iguais e muitos alvos; IDs que mudam; alvo morto ou reutilizado.
- Flick leve, forte, repetido e durante giro, em cada dispositivo.
- Oclusão curta e longa, limites de entrada e saída, e soltar e travar de novo.
- Alvo muito perto, acima, voando, gigante, com vários pontos e atrás de uma parede.
- Esquiva, recuo, salto, root motion, morte, teleporte, fase do chefe e cutscene.
- Meça trocas **com e sem intenção**, tempo até travar, flicks certos, perdas e giro
  máximo.
