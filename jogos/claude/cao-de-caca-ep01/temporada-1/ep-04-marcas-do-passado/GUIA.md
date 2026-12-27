# Temporada 1 · EP 04 — MARCAS DO PASSADO

> Este guia conta a história do episódio.

O detetive Michael Aurora entra na história e investiga o bunker.

## Capítulos

| Arquivo | Capítulo | Tipo | O que acontece |
|---|---|---|---|
| [cap-01-a-investigacao.js](cap-01-a-investigacao.js) | 1. A investigação | Cutscene | O detetive Aurora chega à fábrica e examina a cena. |
| [cap-02-a-assinatura.js](cap-02-a-assinatura.js) | 2. A assinatura | Cutscene | A perita mostra a marca riscada nos cartuchos. |
| [cap-03-as-gravacoes.js](cap-03-as-gravacoes.js) | 3. As gravações | Cutscene | O detetive assiste à gravação da rua. |

## Outros arquivos

| Arquivo | O que tem |
|---|---|
| [dados.js](dados.js) | Medidas dos mapas, objetos e bonecos. Gerado pelo ateliê, não edite à mão |
| [pecas.js](pecas.js) | Peças das cenas deste episódio: cenários, objetos, animações e personagens. Os capítulos usam estas peças |

## Imagens (`img/`)

3 imagens usadas só neste episódio: `fundoarm`, `fundorec`, `salarec`.

As imagens que aparecem em mais de um episódio ficam em [`motor/img`](../../motor/img).

## Para testar

```
node ferramentas/robo.js 4 0
```

O primeiro número é o do episódio na lista do jogo (4); o segundo, o capítulo contando do zero.
