# Temporada 1 · EP 07 — O OUTRO LADO DA MOEDA

> Este guia conta a história do episódio.

A mesma noite do EP 06, vista pelo Brayan.

## Capítulos

| Arquivo | Capítulo | Tipo | O que acontece |
|---|---|---|---|
| [cap-01-a-reuniao.js](cap-01-a-reuniao.js) | 1. A reunião | Cutscene | O Brayan e a organização falam sobre quem atacou o bunker. |
| [cap-02-as-ruas-da-cidade.js](cap-02-as-ruas-da-cidade.js) | 2. As ruas da cidade | Jogável | O Brayan atravessa a cidade. |
| [cap-03-o-bebado.js](cap-03-o-bebado.js) | 3. O bêbado | Cutscene | Um bêbado reclama do gelo e a confusão começa. |
| [cap-04-confusao-no-bar.js](cap-04-confusao-no-bar.js) | 4. Confusão no bar | Luta | Briga geral no bar. |
| [cap-05-o-inconveniente.js](cap-05-o-inconveniente.js) | 5. O inconveniente | Luta | Luta contra o Bêbado. |
| [cap-06-o-ringue.js](cap-06-o-ringue.js) | 6. O ringue | Cutscene | O Brayan chega à arena e vê o 17 lutando. |
| [cap-07-ligando-os-pontos.js](cap-07-ligando-os-pontos.js) | 7. Ligando os pontos | Cutscene | O Brayan entende quem é o lutador de terno. |
| [cap-08-encerramento.js](cap-08-encerramento.js) | 8. Encerramento | Cutscene | O fim da noite do Brayan. |

## Outros arquivos

| Arquivo | O que tem |
|---|---|
| [brigas-de-rua.js](brigas-de-rua.js) | Os homens comuns, o Bêbado e os golpes do Brayan |
| [dados.js](dados.js) | Medidas dos mapas, objetos e bonecos. Gerado pelo ateliê, não edite à mão |
| [pecas.js](pecas.js) | Peças das cenas deste episódio: cenários, objetos, animações e personagens. Os capítulos usam estas peças |

## Imagens (`img/`)

5 imagens usadas só neste episódio: `fundoreun`, `homens7`, `lut_beb`, `mesa7`, `reun7`.

As imagens que aparecem em mais de um episódio ficam em [`motor/img`](../../motor/img).

## Para testar

```
node ferramentas/robo.js 7 0
```

O primeiro número é o do episódio na lista do jogo (7); o segundo, o capítulo contando do zero.
