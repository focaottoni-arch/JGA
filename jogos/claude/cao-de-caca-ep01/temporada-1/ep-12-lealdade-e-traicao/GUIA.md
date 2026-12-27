# Temporada 1 · EP 12 — LEALDADE E TRAIÇÃO

> Este guia conta a história do episódio.

O 17 invade a sede da organização e fica frente a frente com o Brayan.

## Capítulos

| Arquivo | Capítulo | Tipo | O que acontece |
|---|---|---|---|
| [cap-01-a-localizacao.js](cap-01-a-localizacao.js) | 1. A localização | Cutscene e jogável | Válvula acha a sede principal da organização. |
| [cap-02-os-galpoes.js](cap-02-os-galpoes.js) | 2. Os galpões | Luta | Combate no pátio dos galpões. |
| [cap-03-o-deposito.js](cap-03-o-deposito.js) | 3. O depósito | Luta | Combate no depósito. |
| [cap-04-a-administracao.js](cap-04-a-administracao.js) | 4. A administração | Luta | Combate na administração. |
| [cap-05-17-contra-brayan.js](cap-05-17-contra-brayan.js) | 5. 17 contra Brayan | Cutscene | O 17 e o Brayan se encontram. |
| [cap-06-o-unico-alvo.js](cap-06-o-unico-alvo.js) | 6. O único alvo | Cutscene e luta | O 17 enfrenta o Brayan. |
| [cap-07-lealdade-e-traicao.js](cap-07-lealdade-e-traicao.js) | 7. Lealdade e traição | Cutscene e luta | A última parte do confronto. |

## Outros arquivos

| Arquivo | O que tem |
|---|---|
| [dados.js](dados.js) | Medidas dos mapas, objetos e bonecos. Gerado pelo ateliê, não edite à mão |
| [pecas.js](pecas.js) | Peças das cenas deste episódio: cenários, objetos, animações e personagens. Os capítulos usam estas peças |
| [pistolas-e-duelo.js](pistolas-e-duelo.js) | As pistolas douradas, o cenário que quebra e o duelo com o Brayan |

## Imagens (`img/`)

8 imagens usadas só neste episódio: `adm12`, `carga12`, `dep12`, `estrada12`, `lut_lid12`, `mala12`, `sede12a`, `sede12b`.

As imagens que aparecem em mais de um episódio ficam em [`motor/img`](../../motor/img).

## Para testar

```
node ferramentas/robo.js 12 0
```

O primeiro número é o do episódio na lista do jogo (12); o segundo, o capítulo contando do zero.
