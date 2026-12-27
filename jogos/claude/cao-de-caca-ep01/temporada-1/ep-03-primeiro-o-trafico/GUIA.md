# Temporada 1 · EP 03 — PRIMEIRO, O TRÁFICO

> Este guia conta a história do episódio.

O 17 ataca o tráfico primeiro e enfrenta o homem careca dentro do bunker.

## Capítulos

| Arquivo | Capítulo | Tipo | O que acontece |
|---|---|---|---|
| [cap-01-alerta-geral.js](cap-01-alerta-geral.js) | 1. Alerta geral | Luta | O 17 é visto do alto e o bunker inteiro fecha. |
| [cap-02-a-nova-ala.js](cap-02-a-nova-ala.js) | 2. A nova ala | Luta | Combate na ala nova. |
| [cap-03-casa-de-maquinas.js](cap-03-casa-de-maquinas.js) | 3. Casa de máquinas | Luta | Combate na casa de máquinas. |
| [cap-04-o-homem-careca.js](cap-04-o-homem-careca.js) | 4. O homem careca | Cutscene | O homem careca manda parar e propõe uma luta sem arma. |
| [cap-05-um-contra-um.js](cap-05-um-contra-um.js) | 5. Um contra um | Luta | A luta contra o homem careca. |
| [cap-06-a-confianca.js](cap-06-a-confianca.js) | 6. A confiança | Cutscene e luta | O careca começa a perder a confiança. |
| [cap-07-a-pergunta.js](cap-07-a-pergunta.js) | 7. A pergunta | Cutscene | O 17 pergunta onde está o 12. |
| [cap-08-a-saida.js](cap-08-a-saida.js) | 8. A saída | Cutscene | O careca cumpre a palavra e deixa o 17 sair. |
| [cap-09-ao-vivo.js](cap-09-ao-vivo.js) | 9. Ao vivo | Cutscene | O telejornal entrevista o detetive. |

## Outros arquivos

| Arquivo | O que tem |
|---|---|
| [dados-investigadores.js](dados-investigadores.js) | Bonecos da reportagem. Gerado pelo ateliê |
| [dados-rua.js](dados-rua.js) | A rua em frente à fábrica. Gerado pelo ateliê |
| [dados.js](dados.js) | Medidas dos mapas, objetos e bonecos. Gerado pelo ateliê, não edite à mão |
| [pecas.js](pecas.js) | Peças das cenas deste episódio: cenários, objetos, animações e personagens. Os capítulos usam estas peças |
| [telejornal.js](telejornal.js) | O telejornal, a sala com a TV e as legendas |

## Imagens (`img/`)

6 imagens usadas só neste episódio: `atores3`, `cabeca17`, `entrada`, `frente17`, `frentefab`, `sentado`.

As imagens que aparecem em mais de um episódio ficam em [`motor/img`](../../motor/img).

## Para testar

```
node ferramentas/robo.js 3 0
```

O primeiro número é o do episódio na lista do jogo (3); o segundo, o capítulo contando do zero.
