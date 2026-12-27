# Temporada 1 · EP 06 — O PREÇO DA INFORMAÇÃO

> Este guia conta a história do episódio.

O 17 entra na arena e luta cinco vezes para poder fazer uma pergunta.

## Capítulos

| Arquivo | Capítulo | Tipo | O que acontece |
|---|---|---|---|
| [cap-01-o-quarto.js](cap-01-o-quarto.js) | 1. O quarto | Cutscene | O 17 no quarto dele. |
| [cap-02-novas-informacoes.js](cap-02-novas-informacoes.js) | 2. Novas informações | Cutscene e jogável | Válvula passa uma pista e o 17 vai até o bar. |
| [cap-03-o-bar.js](cap-03-o-bar.js) | 3. O bar | Cutscene | O 17 faz o pedido certo ao balconista e a porta se abre. |
| [cap-04-a-arena.js](cap-04-a-arena.js) | 4. A arena | Cutscene | O organizador só responde se o 17 vencer cinco lutas. |
| [cap-05-martelo.js](cap-05-martelo.js) | 5. Martelo | Luta | Primeira luta, contra o Martelo. |
| [cap-06-vertice.js](cap-06-vertice.js) | 6. Vértice | Luta | Segunda luta, contra o Vértice. |
| [cap-07-mandinga.js](cap-07-mandinga.js) | 7. Mandinga | Luta | Terceira luta, contra o Mandinga. |
| [cap-08-tita.js](cap-08-tita.js) | 8. Titã | Luta | Quarta luta, contra o Titã. |
| [cap-09-imperador.js](cap-09-imperador.js) | 9. Imperador | Luta | Quinta luta, contra o Imperador. |
| [cap-10-a-pergunta.js](cap-10-a-pergunta.js) | 10. A pergunta | Cutscene | O 17 ganha o direito de perguntar. |

## Outros arquivos

| Arquivo | O que tem |
|---|---|
| [dados.js](dados.js) | Medidas dos mapas, objetos e bonecos. Gerado pelo ateliê, não edite à mão |
| [lutadores-da-arena.js](lutadores-da-arena.js) | Golpes, defesas e ritmo dos cinco lutadores |
| [pecas.js](pecas.js) | Peças das cenas deste episódio: cenários, objetos, animações e personagens. Os capítulos usam estas peças |

## Imagens (`img/`)

11 imagens usadas só neste episódio: `fundonoite`, `lut_des`, `lut_man`, `lut_mar`, `lut_ver`, `luva6`, `mascara6`, `punho6`, `rua6`, `sala6`, `sapato6`.

As imagens que aparecem em mais de um episódio ficam em [`motor/img`](../../motor/img).

## Para testar

```
node ferramentas/robo.js 6 0
```

O primeiro número é o do episódio na lista do jogo (6); o segundo, o capítulo contando do zero.
