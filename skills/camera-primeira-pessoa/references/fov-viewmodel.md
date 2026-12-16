# Primeira pessoa e FOV

Contas de FOV e FOV da tela refeitas em 01/12/2026. O que não cita uma fonte é uma
recomendação de design. Nenhum valor aqui é um padrão.

**Sumário:** custos · FOV · tela e FOV · view model · camadas · bob, sway e pouso ·
mira · testes

## Custos

- **Fase:** use pontos de referência e cuide das ameaças atrás do jogador.
- **Combate:** a mira fica quase no centro da câmera, mas é mais difícil perceber os
  lados e ver os próprios pés.
- **Arte:** mãos e armas aparecem de perto. Outros jogadores, sombras e reflexos podem
  precisar de outro modelo.
- **UI:** mostre a direção do dano. Evite usá-la se o jogo depende de ver o corpo ou os
  pés em um cerco.

Em um estudo, 40 pessoas jogaram *Skyrim* por 15 minutos e relataram mais imersão em
primeira pessoa. Isso não prova que ela seja melhor em outros gêneros, sessões longas ou
no desempenho.

## FOV

Informe sempre **qual eixo** o número representa: vertical, horizontal ou diagonal. Com
proporção `a = largura/altura`:

```text
h = 2·atan(a·tan(v/2))          v = 2·atan(tan(h/2)/a)
```

Use radianos nas funções. **Não converta graus com regra de três.** Esta tabela mostra
a diferença entre manter o FOV vertical (Hor+) e o horizontal (Vert− ao alargar):

| Regra | 4:3 | 16:10 | 16:9 | 2,333:1 | 32:9 |
|---|---:|---:|---:|---:|---:|
| Mantém `v = 58,7°`; resultado em `h` | 73,7° | 84,0° | 90,0° | 105,4° | 126,9° |
| Mantém `h = 90°`; resultado em `v` | 73,7° | – | 58,7° | 46,4° | – |

- Use a proporção de **cada viewport**. Muitos monitores "21:9" têm outra proporção.
- Hor+ mostra mais dos lados em telas largas. Em PvP, isso também é justiça. Limite ou
  adapte a projeção e o HUD se as bordas ficarem muito distorcidas.
- Mostre o eixo, a proporção, o valor convertido e uma prévia. Separe o FOV base das
  mudanças em sprint, mira, veículos e cutscenes.
- Uma mudança rápida altera o tamanho e o fluxo da imagem. Faça uma transição limitada
  e deixe desligar.

**Não há consenso sobre conforto.** Game Accessibility Guidelines cita cerca de 60° em
TVs e 90° em monitores, sem informar o eixo nem apresentar um experimento na página. XAG
117 relaciona FOV **menor** a menos distorção e enjoo. Já Nesky alerta que FOV
**pequeno** amplia o movimento na tela. Um artigo de 2005 ligou cerca de 90° à distorção
e ao enjoo, sem apresentar um experimento. **Permita aumentar e reduzir.**

Em uma rotação de 180°/s, 10° horizontais equivalem a 18 telas/s, e 60°, a 3 telas/s.
Ao andar, um FOV alto também pode aumentar o fluxo da imagem. Portanto, aumentar o FOV
não reduz todo tipo de movimento.

## Tela e FOV

O espaço ocupado por uma tela plana é `2·atan(largura/(2·distância))`, com os olhos no
centro. Uma tela 16:9 de 27" a 0,6 m ocupa cerca de 53,0°. Uma de 55" a 2,5 m ocupa
27,4°. **Isso é só geometria. Não é o FOV que o jogo deve usar.**

Não use a proporção entre FOV da câmera e da tela do VIMS 2007: as medidas impressas no
artigo não fecham. Para movimento automático da câmera, siga as regras de conforto da
skill `camera-base`.

## View model

Braços e armas podem ter FOV ou escala próprios. Para imitar o FOV `fv` em uma câmera de
FOV `fw`, no **mesmo eixo**, mude `x` e `y` no espaço da câmera e preserve `z`:

```text
k = tan(fw/2) / tan(fv/2)
```

- Aumentar `x`, `y` e `z` juntos ao redor da câmera muda a profundidade, mas não a
  projeção. Isso pode reduzir clipping sem mudar a imagem.
- Flashes, traçantes e acessórios visíveis precisam usar o mesmo espaço visual. Para
  regras e outros jogadores, use o ponto no mundo.
- Sombras, reflexos e visão dos outros podem exigir um modelo separado. Teste braços,
  armas longas e paredes.

## Camadas

Mantenha a câmera **separada do osso da cabeça** e filtre degraus na vertical. Martel
considera ligá-la à cabeça uma opção mais realista, então isso é uma escolha de tom. O
volume do personagem deve conter a câmera e o near plane. Mesmo assim, objetos que não
usam essa colisão ou têm imagem fora do collider podem aparecer por dentro.

```text
yaw e pitch → cabeça estabilizada → recoil que muda a mira → efeitos visuais
```

Comece pelos efeitos no view model, não na câmera. **Nunca atrase o olhar para deixar a
animação mais suave.**

## Bob, sway e pouso

- **Bob:** use distância percorrida ou contatos dos pés, não só o tempo. Leve a
  amplitude a zero parado, no ar e mirando. Separe opções da câmera e da arma. Não
  transforme uma faixa de frequência estudada em outra condição em limite geral.
- **Sway:** se ele muda a mira, é mecânica. Mostre a direção real do tiro e ofereça uma
  alternativa acessível. Se for só visual, não mude o tiro.
- **Pouso:** use a velocidade contra o chão **antes** que a física a zere. Ignore
  degraus e contatos repetidos, limite o impulso e evite acumulá-lo. Prefira arma, som e
  corpo. O movimento da câmera deve ser opcional. Reduza-o se esconder a mira ou a
  próxima plataforma.

Não foi encontrado um bom estudo em desktop que isole o FOV do view model, o sway ou o
pouso. Esta referência não recomenda amplitudes, frequências ou durações.

## Mira

Mesmo em primeira pessoa, câmera e arma podem apontar para lugares diferentes,
principalmente perto do jogador. Se um efeito mover a vista, faça o tiro acompanhar a
retícula **ou** mantenha estáveis a mira e o ponto mostrado. Teste a diferença de perto e
com cada FOV.

## Testes

- Teste cada proporção, o viewport real, sprint, mira, veículos e tela dividida.
- Confira cabeça e near plane em paredes, portas, tetos e objetos que não colidem.
- Pare, ande, corra, suba degraus, caia e mire. Desligue cada efeito separadamente.
- Compare retícula, arma, cano e impacto a várias distâncias.
- Em cada FOV, confirme que alvos, bordas, HUD e controles continuam claros.
