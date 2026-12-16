# Rampas, degraus e plataformas

O que não cita um jogo é recomendação de engenharia e precisa de teste na engine.

**Sumário:** contato com o chão · rampas · degraus · plataformas atravessáveis ·
plataformas móveis · testes

## Contato com o chão

Guarde três informações separadas: **tocou algo**, **está apoiado** e **pode pular**.
Um toque lateral ou uma sobreposição não é chão. Um único raio no centro falha em
bordas, então use um volume varrido ou vários testes e confira a inclinação.

Na subida, não renove o direito de pular. *Celeste*, por exemplo, só procura chão
quando a velocidade vertical é zero ou para baixo. Em rampas e plataformas que sobem,
essa regra exata pode falhar. Use a velocidade **relativa à superfície** ou só aceite
chão de novo depois de uma separação real.

## Rampas

- **Regra de velocidade:** manter a velocidade **ao longo da rampa** reduz a parte
  horizontal. Manter a **horizontal** multiplica a velocidade na rampa por `1/cosθ`. As
  duas são válidas, mas mudam o tempo de percurso e a sensação.
- **Direção do pulo:** usar o eixo vertical do mundo torna a altura mais previsível.
  Usar a normal do chão aproveita o momentum. *Action Henk* escolhe uma direção entre as
  duas, aplica metade da força na hora e o resto por até 0,2 s, se o botão continuar
  pressionado.
- **Ground snap:** puxa o personagem para o chão em descidas e junções. Desligue-o no
  pulo e em lançamentos intencionais até haver separação segura, senão ele cancela o
  salto.
- **Quicar na descida:** se só a gravidade move o personagem para baixo, o deslocamento
  por passo pode ser menor que a descida da rampa. Projete o movimento na superfície ou
  ajuste o snap. Em tiles, trate também os blocos sólidos perto das junções.
- **Inclinação máxima:** `normal · cima ≥ limite`. *Quake III* usa 0,7, cerca de 45,6°
  da horizontal. Perto do limite, use uma margem para a regra não alternar a cada passo.
- *Quake III* deixa de tratar o personagem como no chão se ele sobe e sua velocidade
  **na direção da normal** passa de 10 u/s. Assim, um lançamento não gruda na rampa.

## Degraus

O degrau pode subir a cápsula de uma vez. **Suavize o modelo e a câmera, não a
cápsula**, que precisa continuar certa para as colisões.

Um método, usado em linhas gerais por *Quake III*:

1. Tente deslizar normalmente.
2. Se bater, veja se há espaço acima para o degrau.
3. Repita o movimento mais alto, com o volume inteiro.
4. Desça e confirme um piso em que dá para andar.
5. Compare com o movimento sem degrau e fique com o resultado válido.

A comparação do passo 5 é uma recomendação geral, não uma descrição daquele código. Em
geral, *Quake III* **não sobe degraus com velocidade vertical positiva**, salvo quando
há chão logo abaixo. Sem um limite desses, subir degraus no ar pode virar uma ajuda de
borda sem querer. Teste teto baixo, diagonal, rampa seguida de degrau e degrau móvel.

Não foram encontrados valores confiáveis para degraus em um jogo moderno de plataforma
ou ação em 3D. Use as métricas do projeto.

## Plataformas atravessáveis (one-way)

Verificar só se o personagem está caindo não basta. Ele precisa ter começado o movimento
**inteiramente acima** da plataforma, senão pode grudar sem que os pés alcancem o topo.
Se ele descer de propósito, remova o direito ao coyote ou não o crie.

## Plataformas móveis

Use uma ordem fixa: **plataforma → personagem → novos contatos**. Durante o contato, use
o movimento da plataforma **no ponto de contato**, com rotação.

- **Nunca aplique o deslocamento da plataforma e sua velocidade no mesmo intervalo.**
  Isso dobra o movimento.
- *Celeste* e *TowerFall* listam quem está em cima **antes** de mover a plataforma e
  desligam a colisão dela durante a resolução. Se ela entra no personagem, **empurra só
  a diferença**. Senão, carrega quem está em cima pelo deslocamento completo.
  **Empurrar vem antes de carregar.** Esmagar precisa de regra própria.
- Ao sair, escolha herdar tudo, parte, o maior valor recente ou nada, com limite e
  prazo. Guarde origem, velocidade e tick, e aplique uma só vez.
- Em *Celeste*, o pulo herda até 250 px/s na horizontal e 130 px/s para cima. O impulso
  continua disponível por alguns frames depois que a plataforma para. Velocidade para
  baixo **não é herdada**. A resolução é 320×180.
- Interpole só a imagem. Se a física usar a posição interpolada, o contato pode atrasar.

## Testes

- Rampas abaixo, no limite e acima do ângulo máximo, subindo e descendo.
- Emendas de piso, quinas, teto baixo e degraus em várias direções e velocidades.
- Plataforma parada, acelerando, parando, girando, invertendo, subindo e descendo.
- Pular no tick anterior, no mesmo tick e no seguinte a cada mudança da plataforma.
- Esmagamento entre plataforma e parede ou teto.
- **No mesmo tick**, compare a posição da plataforma e do personagem. Depois, desligue
  só a interpolação visual.
