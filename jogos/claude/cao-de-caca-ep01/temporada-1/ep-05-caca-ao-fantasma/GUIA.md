# Temporada 1 · EP 05 — CAÇA AO FANTASMA

> Este guia conta a história do episódio.

O detetive persegue o 17 a pé pela cidade.

## Capítulos

| Arquivo | Capítulo | Tipo | O que acontece |
|---|---|---|---|
| [cap-01-o-suspeito.js](cap-01-o-suspeito.js) | 1. O suspeito | Cutscene | O detetive procura testemunhas e vê o suspeito. |
| [cap-02-perseguicao.js](cap-02-perseguicao.js) | 2. Perseguição | Jogável | Perseguição a pé, no controle do detetive. |
| [cap-03-o-predio.js](cap-03-o-predio.js) | 3. O prédio | Cutscene | A subida pelo prédio. |
| [cap-04-o-salto.js](cap-04-o-salto.js) | 4. O salto | Cutscene | Encurralado no telhado, o 17 pula para o prédio do outro lado. |
| [cap-05-o-radio.js](cap-05-o-radio.js) | 5. O rádio | Cutscene | O detetive descreve o suspeito pelo rádio. |

## Outros arquivos

| Arquivo | O que tem |
|---|---|
| [dados.js](dados.js) | Medidas dos mapas, objetos e bonecos. Gerado pelo ateliê, não edite à mão |
| [pecas.js](pecas.js) | Peças das cenas deste episódio: cenários, objetos, animações e personagens. Os capítulos usam estas peças |

## Imagens (`img/`)

13 imagens usadas só neste episódio: `cabecas17`, `cima17`, `fundorua`, `gesto17`, `lado17`, `ladodet`, `percurso`, `percurso2`, `perfil`, `poente`, `queda`, `sapato`, `telhados`.

As imagens que aparecem em mais de um episódio ficam em [`motor/img`](../../motor/img).

## Para testar

```
node ferramentas/robo.js 5 0
```

O primeiro número é o do episódio na lista do jogo (5); o segundo, o capítulo contando do zero.
