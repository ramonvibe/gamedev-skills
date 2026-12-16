# Fixa e trilho: técnicas

Recomendações de design, com as fontes citadas no texto.

**Sumário:** custos · fixa e trilho · testes · manter a direção do input

## Custos

| Vista | Fase e arte | Combate e UI |
|---|---|---|
| **Fixa ou em trilho** | Cada área precisa de câmera, ida e volta | Alvos podem sair; um corte pode mudar o controle |

## Fixa e trilho

- Teste a entrada por **todos os lados**. Antes do corte, mostre a saída e um ponto em
  comum. Depois, mantenha a direção do controle e dê tempo para entender a nova vista.
- Áreas sobrepostas precisam de histerese para a câmera não ir e voltar.
- Para um trilho, ache o ponto mais próximo em uma curva ou transforme uma área em um
  valor de 0 a 1. Ele pode controlar posição, direção e animação. *God of War III* liga
  o ponto mais próximo da curva ao tempo da animação da câmera.
- A curva pode ser exata ou um objetivo com folga. Um limite rígido pode causar trancos.

## Testes

- Vá e volte, entre por áreas sobrepostas, caia, use elevadores e morra em uma transição.
- Cruze várias zonas seguidas sem soltar o stick e entre em cada zona por todos os lados.
- Morra, renasça e carregue o jogo dentro de cada zona.

## Manter a direção do input

Solução recorrente de praticantes, não de estúdios:

1. Guarde a orientação da câmera anterior e continue usando-a enquanto o stick apontar
   para a mesma direção.
2. Troque para a câmera nova quando o stick voltar ao neutro ou girar além de um limite,
   como 45° a 90°.
3. Ou troque só se a câmera girou mais que um limite.

```text
se |input| < neutro: referencia = nenhuma
senao:
    se referencia == nenhuma: referencia = yaw(camera_atual)
    se angulo(input, input_anterior) > limite: referencia = yaw(camera_atual)
    direcao_mundo = girar(input, referencia)
```

Falhas relatadas: a referência se perde ao cruzar várias zonas e o personagem vira assim
que a câmera troca. Teste os dois casos.
