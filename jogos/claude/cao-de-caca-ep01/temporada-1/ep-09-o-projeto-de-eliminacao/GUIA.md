# Temporada 1 · EP 09 — O PROJETO DE ELIMINAÇÃO

> Este guia conta a história do episódio.

No banco da praça, o Brayan conta ao 17 o que achou numa ilha da CCA.

## Capítulos

| Arquivo | Capítulo | Tipo | O que acontece |
|---|---|---|---|
| [cap-01-o-banco.js](cap-01-o-banco.js) | 1. O banco | Cutscene | O Brayan senta ao lado do 17 na praça, com dois sorvetes. |
| [cap-02-mar-aberto.js](cap-02-mar-aberto.js) | 2. Mar aberto | Exploração | Um ano antes: o Brayan chega à ilha de barco. |
| [cap-03-a-praia.js](cap-03-a-praia.js) | 3. A praia | Exploração | Entrada escondida pela praia. |
| [cap-04-os-galpoes.js](cap-04-os-galpoes.js) | 4. Os galpões | Exploração | Os galpões, a casa de força e o cartão. |
| [cap-05-o-administrativo.js](cap-05-o-administrativo.js) | 5. O administrativo | Exploração | O prédio administrativo, o cofre e o arquivista. |
| [cap-06-a-lista.js](cap-06-a-lista.js) | 6. A lista | Cutscene | O Brayan lê a lista. |
| [cap-07-a-saida-da-ilha.js](cap-07-a-saida-da-ilha.js) | 7. A saída da ilha | Exploração e luta | O alarme toca e o Brayan foge da ilha. |
| [cap-08-a-escolha.js](cap-08-a-escolha.js) | 8. A escolha | Cutscene | O Brayan desobedece à central. |
| [cap-09-o-comeco-do-jogo.js](cap-09-o-comeco-do-jogo.js) | 9. O começo do jogo | Cutscene | De volta à praça, os dois decidem o que fazer. |

## Outros arquivos

| Arquivo | O que tem |
|---|---|
| [dados.js](dados.js) | Medidas dos mapas, objetos e bonecos. Gerado pelo ateliê, não edite à mão |
| [exploracao-da-ilha.js](exploracao-da-ilha.js) | Furtividade, guardas, barco, nado e minigames. A prisão da temporada 2 também usa |
| [pecas.js](pecas.js) | Peças das cenas deste episódio: cenários, objetos, animações e personagens. Os capítulos usam estas peças |

## Imagens (`img/`)

9 imagens usadas só neste episódio: `adm9`, `fundoarq9`, `fundoilha9`, `fundomar9`, `fundopraca`, `galp9`, `ilha9`, `ilha9g`, `ilha9h`.

As imagens que aparecem em mais de um episódio ficam em [`motor/img`](../../motor/img).

## Para testar

```
node ferramentas/robo.js 9 0
```

O primeiro número é o do episódio na lista do jogo (9); o segundo, o capítulo contando do zero.
