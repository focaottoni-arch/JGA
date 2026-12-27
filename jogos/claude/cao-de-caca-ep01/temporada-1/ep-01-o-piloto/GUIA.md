# Temporada 1 · EP 01 — O PILOTO

> Este guia conta a história do episódio.

O 17 cumpre um serviço dentro de um restaurante e precisa sair vivo de lá.

## Capítulos

| Arquivo | Capítulo | Tipo | O que acontece |
|---|---|---|---|
| [cap-01-prologo.js](cap-01-prologo.js) | 1. Prólogo | Cutscene | A abertura do jogo. |
| [cap-02-o-restaurante.js](cap-02-o-restaurante.js) | 2. O restaurante | Cutscene e jogável | O 17 chega ao restaurante, senta e observa o ambiente. Uma taça de vinho cria a confusão. |
| [cap-03-bastidores.js](cap-03-bastidores.js) | 3. Bastidores | Cutscene | O 17 entra pela cozinha e encontra o chefe. |
| [cap-04-o-chefe.js](cap-04-o-chefe.js) | 4. O chefe | Luta | Luta contra o chefe de cozinha, o primeiro alvo. |
| [cap-05-a-saida.js](cap-05-a-saida.js) | 5. A saída | Luta | O 17 abre caminho pela cozinha até a saída. |
| [cap-06-perseguicao.js](cap-06-perseguicao.js) | 6. Perseguição | Luta | Fuga pela rua, com os seguranças atrás. |
| [cap-07-encerramento.js](cap-07-encerramento.js) | 7. Encerramento | Cutscene | O 17 anda na chuva, lê a mensagem da CCA e a tela final aparece. |

## Imagens (`img/`)

3 imagens usadas só neste episódio: `cozinha`, `restaurante`, `servico`.

As imagens que aparecem em mais de um episódio ficam em [`motor/img`](../../motor/img).

## Para testar

```
node ferramentas/robo.js 1 0
```

O primeiro número é o do episódio na lista do jogo (1); o segundo, o capítulo contando do zero.
