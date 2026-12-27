# Temporada 1 · EP 11 — SAMURAI

> Este guia conta a história do episódio.

O Samurai aparece, passa pela cidade e enfrenta o Imperador.

## Capítulos

| Arquivo | Capítulo | Tipo | O que acontece |
|---|---|---|---|
| [cap-01-uma-semana-atras.js](cap-01-uma-semana-atras.js) | 1. Uma semana atrás | Cutscene | O Samurai recebe o serviço por telefone. |
| [cap-02-o-alto-do-predio.js](cap-02-o-alto-do-predio.js) | 2. O alto do prédio | Cutscene | Do alto do prédio, ele encontra o 17 e o Brayan. |
| [cap-03-a-cidade.js](cap-03-a-cidade.js) | 3. A cidade | Jogável | O Samurai anda pela cidade. |
| [cap-04-fechado.js](cap-04-fechado.js) | 4. Fechado | Cutscene | O bar está fechado. Ele entra mesmo assim. |
| [cap-05-o-campeao.js](cap-05-o-campeao.js) | 5. O campeão | Cutscene | O encontro com o Imperador na arena vazia. |
| [cap-06-samurai-contra-imperador.js](cap-06-samurai-contra-imperador.js) | 6. Samurai contra Imperador | Luta | Samurai contra Imperador. |
| [cap-07-nao-foi-o-suficiente.js](cap-07-nao-foi-o-suficiente.js) | 7. Não foi o suficiente | Cutscene | O Samurai sai. Faltam dois. |

## Outros arquivos

| Arquivo | O que tem |
|---|---|
| [dados.js](dados.js) | Medidas dos mapas, objetos e bonecos. Gerado pelo ateliê, não edite à mão |
| [luta-do-samurai.js](luta-do-samurai.js) | O jeito de lutar do Samurai |
| [pecas.js](pecas.js) | Peças das cenas deste episódio: cenários, objetos, animações e personagens. Os capítulos usam estas peças |

## Imagens (`img/`)

19 imagens usadas só neste episódio: `agua11`, `cabine11`, `cach11`, `ceu11`, `corte11`, `costas11`, `fundocach11`, `fundorua11`, `fundotopo`, `janela11`, `jato11`, `lut_impx`, `monte11a`, `monte11b`, `monte11c`, `nuvem11`, `poltrona11`, `rua11`, `topo11`.

As imagens que aparecem em mais de um episódio ficam em [`motor/img`](../../motor/img).

## Para testar

```
node ferramentas/robo.js 11 0
```

O primeiro número é o do episódio na lista do jogo (11); o segundo, o capítulo contando do zero.
