# Técnicas da câmera lateral e de grupo

As técnicas laterais vêm da análise de Itay Keren. Só o caso de *Mushroom 11* é relato
do próprio desenvolvedor. O restante sem fonte é recomendação de design.

**Sumário:** custos · técnicas laterais · dead zone e look-ahead · plataformas, regiões e
limites · pixel art · grupo e tela dividida · testes

## Custos

| Vista | Fase e arte | Combate e UI |
|---|---|---|
| **Lateral** | Controle a rota visível e use silhuetas laterais fortes | Mostre bem os dois eixos. Deixe pouco HUD na direção do avanço |
| **Grupo ou tela dividida** | Defina a distância máxima entre jogadores | Deixe zoom, HUD e áreas seguras justos; a cena pode ser desenhada várias vezes |

## Técnicas laterais

| Técnica | Vantagem | Cuidado |
|---|---|---|
| Travar no personagem | Previsível e igual dos dois lados | Repete saltos e ruído; mostra pouco à frente |
| Janela ou dead zone | Move menos e pode conter um salto | O personagem pode ficar na borda; começar a mover pode dar tranco |
| Limite da fase | Não mostra fora da fase | Muda a posição do alvo e reduz o espaço à frente |
| Recentralizar a janela | Devolve o personagem ao centro | Pode disputar com o input |
| Ajustar ao pousar | Ignora a altura do salto | Precisa de outra regra para queda longa, voo e jetpack |
| Suavizar | Reduz trancos | Um personagem rápido ou grande pode chegar à borda |
| Simular velocidade | Acelera e freia a câmera | Pode demorar ou passar do ponto |
| Zonas que puxam ou empurram | Aceleram perto da borda | Definem quanto o personagem pode se afastar |
| Foco fixo à frente | Mostra a direção principal | Mostra pouco ao voltar |
| Foco dos dois lados | Muda com a direção | Sem histerese, treme ao virar |
| Foco pela velocidade | Antecipa o movimento | Erra saltos e aumenta ruído |
| Foco no input ou ponteiro | Segue a intenção | Pode mover demais se o alvo oscila |
| Região + personagem | Mostra o puzzle e ainda reage | Regiões em conflito disputam a câmera |
| Ponto de atração | Dá mais peso a um elemento | Precisa de filtro e saída; pode tirar a atenção |
| Caminho ou trilho | Planeja, revela e antecipa | Ida, volta e exploração precisam funcionar |
| Média e zoom | Mantém o grupo na tela | Pode deixar personagens pequenos ou favorecer alguém |

Alguns exemplos de Keren, **não padrões**: em *Defender*, o foco fica cerca de 25% à
frente; em *Super Mario Bros.*, o limite fica a 25% do centro; em *Bonanza Bros.*, a troca
do foco usa cerca de 2× a velocidade do jogador. A janela de *Rastan* cobre a altura do
salto. A de *Sonic* usa largura e altura diferentes.

*Mushroom 11* usa dezenas de regiões por fase, com caminho e zoom. Algumas seguem a
média das peças, e outras, a mais avançada. A suavização muda com a velocidade. Como não
há salto, o foco pela velocidade funciona melhor. Segundo Keren, em *Vessel*, um pequeno
movimento pelo jogador dá sensação de controle e prepara a saída da região.

## Dead zone e look-ahead

```text
erro = posicao_na_tela − posicao_desejada
fora = sinal(erro)·max(|erro| − meia_largura, 0)
```

Corrija só `fora`. Suavize a resposta perto da borda para evitar tranco. Use um limite
independente para não perder o alvo. Meça de novo após mudar o FOV, a resolução ou as
barras pretas.

```text
look_ahead = direcao·maximo·limitar(velocidade/referencia, 0, 1)
```

Prefira a direção pretendida e use limites diferentes para entrar e sair. Ao inverter,
compare segurar, voltar ao centro antes ou mudar logo para mostrar o perigo. Previsão
aumenta ruído, e filtrar esse ruído aumenta o atraso. Você pode ignorar o eixo vertical.

## Plataformas, regiões e limites

- **Ajuste ao pousar:** mude a referência vertical ao pousar ou sair da janela. Em uma
  queda abaixo do limite, siga logo. Em elevadores, use a velocidade da plataforma.
  Degraus e coyote time precisam de chão estável para não alternar a câmera.
- **Regiões:** use entradas e saídas separadas, prioridade e desempate estáveis. Se elas
  se sobrepõem, escolha uma ou use pesos normalizados, não os dois sem uma regra. Preserve
  a velocidade ao trocar. Restaure após respawn, streaming e troca de fase.
- **Limite em vista ortográfica alinhada:** com `w = meia_altura·proporcao`, use
  `x = limitar(x, minimo + w, maximo − w)`. Se a área for menor que a tela, centralize.
  Com perspectiva ou rotação, calcule a área visível no plano do jogo.

## Pixel art

Use uma só grade para sprites, tiles e câmera ou desenhe em uma tela virtual e mova a
imagem final em pixels da tela. Segundo Keren, *Hyper Light Drifter* usa a segunda ideia.
**Arredonde a saída, não a simulação.** Só arredondar a câmera pode causar passos e
shimmer. Teste movimento lento, escalas não inteiras, parallax e várias resoluções.

## Grupo e tela dividida

Decida o que acontece quando os jogadores se afastam: impedir, deixar sair, eliminar,
teleportar, arrastar, dar zoom ou dividir a tela. **Isso é regra de jogo, não só de
câmera.**

- Uma média muda de repente quando alguém morre, aparece ou teleporta. Mude pesos aos
  poucos, use uma janela compartilhada ou um líder. Priorizar alguém muda a justiça.
- Ajuste posição ou rotação e distância, FOV ou ambos. **Escolha um dono para o
  tamanho** e limite distância e FOV.
- Defina o zoom mínimo pelo tamanho em **pixels do menor viewport** de personagens,
  ataques e plataformas. Se não couber, separe os jogadores ou adapte a fase.
- Eiserloh considera que só a tela dividida preserva todo o jogo, mas cada jogador vê
  uma área menor. Em uma divisão simples, ela cai para 50% com dois jogadores ou 25% com
  quatro.
- Na divisão Voronoi dinâmica, as telas acompanham as posições. Faça a transição entre
  uma distância menor e outra maior, ou elas podem se juntar de repente. Três ou quatro
  jogadores são possíveis, mas mais difíceis.
- Com tela dividida, cada animação pode aparecer por mais ângulos. A Hazelight cita que
  a cena é desenhada duas vezes e há menos formas de esconder pés deslizando ou
  teleportes. Teste FOV, HUD e áreas seguras em **cada** viewport.
- Não foi encontrado um estudo que compare tela compartilhada, fixa e Voronoi em
  desempenho, justiça ou conforto.

## Testes

- Vá e volte, entre por áreas sobrepostas, caia, use elevadores e morra em uma transição.
- Teste velocidade máxima, limites pequenos, mudança de direção e FPS irregular.
- Separe, mate, remova e teleporte jogadores no pior zoom e em todas as telas.
