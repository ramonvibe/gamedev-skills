# Enquadramento e controle do jogador

As contas para encaixar esferas foram refeitas em 01/12/2026. O que não cita uma fonte
é uma recomendação de design.

**Sumário:** o que mostrar · zonas · vários alvos · encaixar esferas · ordem de ajuste ·
alvos que entram e saem · conflitos · câmera planejada ou automática · tirar o controle ·
testes

## O que mostrar

Separe em três grupos:

| Grupo | Exemplos | Regra |
|---|---|---|
| **Obrigatório** | Personagem, chão necessário e alvo de uma ação crítica | Aplique por último; se não couber, use o plano B |
| **Secundário** | Atacante, objetivo e outro jogador | Peso suave e limite total |
| **Opcional** | Paisagem, loot e pista da história | Só influencia quando sobra espaço |

Mostre também o chão próximo, o destino e pontos de referência. Em movimento, deixar o
personagem sempre no centro pode desperdiçar espaço.

## Zonas

- **Dead zone:** o alvo pode se mover sem mover a câmera.
- **Soft zone:** a câmera volta aos poucos.
- **Limite rígido:** o alvo não pode sair.

Use regras diferentes para girar e mover. Um ajuste que só gira não corrige uma posição
ruim, e vice-versa. **Confira as unidades da tela na sua versão:** as páginas da
Cinemachine 3.1 discordam entre ±0,5 e ±1 nas bordas.

Ossos animados vibram. Em *God of War* clássico, a solução foi ter uma zona interna
livre, correção gradual e limite externo sem atraso. O herói usava um ponto da cápsula a
cerca de 1,5 m da base, em um volume de 2,25 m, sem outro filtro. São medidas **desse
jogo**.

## Vários alvos

**A média pode perder o personagem.** Ela também ignora o tamanho e a distância entre os
alvos. Em *God of War* clássico, a equipe trocou médias com pesos por este método:

1. Trate cada alvo como uma **esfera**.
2. Comece pelo menos importante e faça o menor ajuste que mostre cada um.
3. Termine pelo mais importante.
4. Depois, ajuste a distância.

Martel usa uma ideia parecida em combate. Ele ajusta os inimigos próximos e termina pelo
personagem. O *sweet spot* dele é desligado e volta ao centro quando o jogador gira a
câmera.

Para pontos de interesse, Eiserloh usa `peso = proximidade × importancia`. A proximidade
muda suavemente entre dois raios.

```text
objetivo = base_do_modo
para alvos secundarios e opcionais validos:
    somar influencia suave, com limite total
limitar a mudanca e usar o menor ajuste util
aplicar os obrigatorios por ultimo; se for impossivel, usar o plano B e avisar
```

## Encaixar esferas

No espaço da câmera, considere o centro `(x, z)`, o raio `r` e a meia-abertura `θ`. Para
a esfera caber em um eixo:

```text
z ≥ (|x| + r/cos θ) / tan θ
recuo = max(0, (|x_i| + r_i/cos θ)/tan θ − z_i)    # todos os alvos e os dois eixos
```

- Supõe projeção simétrica, câmera sem girar, recuo reto e esferas inteiras na frente do
  near plane.
- Em áreas seguras assimétricas, use a abertura de cada lado.
- **Verifique de novo** depois de girar, mover ou resolver a colisão.

O Toric Space pode resolver exatamente o enquadramento de dois ou três alvos. Com mais,
em geral não há uma solução exata. Nesse caso, priorize dois e reduza o erro dos outros.
A pesquisa leu a página do autor, não o artigo inteiro.

## Ordem de ajuste

Uma ordem inicial é: **deslocamento pequeno → recuo → FOV → rotação assistida → outra
solução**. Mude a ordem conforme o caso:

- Para algo **próximo**, deslocar a câmera costuma desorientar menos.
- Para algo **distante**, deslocar quase não muda a imagem, então gire.
- Na mira, preserve o centro da tela.
- Se o personagem cobrir o alvo, mova-o na tela ou incline um pouco a câmera.

Quando um ajuste chegar ao limite, **não deixe distância e FOV disputarem**.

## Alvos que entram e saem

- Faça um alvo novo começar na posição do mais importante e mova **posição e tamanho**
  aos poucos. Isso evita saltos.
- Ao remover um alvo, reduza seu peso aos poucos. Defina regras para morte e teleporte.
- Um alvo que passa atrás da câmera pode alternar entre +180° e −180°. Manter sua posição
  lógica na frente resolveu isso em *God of War* clássico.

## Conflitos

- Restrições rígidas podem se opor e causar oscilação. No jogo de Wilkins, trocar 0°
  por 5° às vezes resolveu. **Não copie esse valor:** deixe uma pequena folga e teste.
- Evite vários filtros em sequência, como posição, composição e colisão. Eles somam
  atraso e podem desfazer a colisão. Dê um dono a cada parâmetro.
- Mostre separadamente o alvo bruto, o objetivo, a saída filtrada, a colisão e a câmera
  final.

## Câmera planejada ou automática

Uma câmera automática não sabe o que importa na fase. Dicas criadas pelo designer ajudam
em lugares apertados. *Uncharted 3* usa esta prioridade: comum < designer < especiais,
como mira e morte. Os pedidos do designer continuam ativos até serem desligados.

Nesky alerta contra um algoritmo difícil de entender que tenta resolver tudo. Você pode
usar otimização, mas deixe os **pesos visíveis, explique o resultado e tenha um plano
B**.

## Tirar o controle

Dar controle e depois tirá-lo pode frustrar. Só tire o controle se:

1. houver informação **nova e necessária**;
2. o jogador estiver seguro ou o tempo parar de forma justa;
3. som, luz ou composição não resolverem;
4. der para pular ou interromper, quando possível.

Depois:

- Mostre logo o que importa. Limite grandes rotações e, depois de um corte, dê tempo
  para entender a nova vista.
- Inclua limite de tempo, saída por dano, regra de multiplayer e limpeza do estado.
- **Devolva a câmera sem trocar a direção do movimento.** Se precisar mudá-la, use a
  direção antiga até o jogador soltar ou mudar o input. Um corte pode confundir até
  quando o controle continua certo.
- Uma dica **não** começa assim que o jogador solta o stick nem interrompe a exploração
  várias vezes.

## Testes

- Um a muitos alvos, perto, longe, acima, atrás da câmera e fora da área segura.
- Alvos que morrem, aparecem, teleportam e trocam de prioridade no mesmo frame.
- Paredes e limites de distância e FOV ao mesmo tempo.
- Menor viewport: meça em **pixels** o personagem, o ataque e a área de pouso.
- Tomada de controle com stick pressionado, dano, morte, desconexão e opção de pular.
- Pergunte aos jogadores: "O que você tentou olhar?" e "Quando a câmera agiu por você?".
