# Temporada 2 · EP 01 — INTRODUÇÃO

> Este guia conta a história do episódio.

O 17 se prepara, dirige até o litoral e parte de barco.

## Capítulos

| Arquivo | Capítulo | Tipo | O que acontece |
|---|---|---|---|
| [cap-01-a-parede.js](cap-01-a-parede.js) | 1. A parede | Cutscene | O 17 diante da parede com as armas e a investigação. |
| [cap-02-o-detetive.js](cap-02-o-detetive.js) | 2. O detetive | Cutscene | O detetive na sala dele, de madrugada, com café. |
| [cap-03-a-preparacao.js](cap-03-a-preparacao.js) | 3. A preparação | Jogável | Trocar de roupa, pegar as pistolas e a katana e sair. |
| [cap-04-dirigindo.js](cap-04-dirigindo.js) | 4. Dirigindo | Jogável | Dirigir pela cidade, desviando do trânsito. |
| [cap-05-o-litoral.js](cap-05-o-litoral.js) | 5. O litoral | Cutscene | O 17 chega ao litoral. |
| [cap-06-daniel-ottoni.js](cap-06-daniel-ottoni.js) | 6. Daniel Ottoni | Cutscene | O Daniel Ottoni aparece no porto. |
| [cap-07-a-partida.js](cap-07-a-partida.js) | 7. A partida | Cutscene | O 17 parte de barco. |

## Outros arquivos

| Arquivo | O que tem |
|---|---|
| [dados-porto.js](dados-porto.js) | Medidas do porto. Gerado pelo ateliê |
| [dados.js](dados.js) | Medidas dos mapas, objetos e bonecos. Gerado pelo ateliê, não edite à mão |
| [direcao-do-carro.js](direcao-do-carro.js) | As regras da direção: faixas, trânsito e ultrapassagem |
| [mar-e-barco.js](mar-e-barco.js) | O mar, o barco, o carro e o porto. O EP 02 também usa |
| [pecas.js](pecas.js) | Peças das cenas deste episódio: cenários, objetos, animações e personagens. Os capítulos usam estas peças |

## Imagens (`img/`)

19 imagens usadas só neste episódio: `armas14`, `bustosdan`, `bustosdanr`, `cabine14`, `carlado14`, `costas14`, `escrit14`, `fachadas14`, `fundoesc14`, `fundoporto14`, `fundosala14`, `gente14`, `mesa14`, `mirante14`, `painel14`, `porto14`, `sala14`, `volante14`, `xicara14`.

As imagens que aparecem em mais de um episódio ficam em [`motor/img`](../../motor/img).

## Para testar

```
node ferramentas/robo.js 14 0
```

O primeiro número é o do episódio na lista do jogo (14); o segundo, o capítulo contando do zero.
