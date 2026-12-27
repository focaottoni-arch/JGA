# Temporada 2 · EP 02 — QUEM É DANIEL?

> Este guia conta a história do episódio.

No barco, o 17 lembra do Daniel. O Daniel conta como conheceu o Brayan numa prisão.

## Capítulos

| Arquivo | Capítulo | Tipo | O que acontece |
|---|---|---|---|
| [cap-01-daniel.js](cap-01-daniel.js) | 1. Daniel... | Cutscene | No barco, o 17 lembra do Daniel e o primeiro flashback começa. |
| [cap-02-o-banco-da-praca.js](cap-02-o-banco-da-praca.js) | 2. O banco da praça | Cutscene | À noite, o Daniel chama o 17 para o banco da praça e fala da carta e das instruções. |
| [cap-03-a-prisao.js](cap-03-a-prisao.js) | 3. A prisão | Exploração | Flashback do Brayan na CCA: entrar na prisão pela lavanderia até a sala de controle. |
| [cap-04-a-ala-especial.js](cap-04-a-ala-especial.js) | 4. A ala especial | Exploração e luta | Abrir as grades, chegar à cela E5 e enfrentar Cícero Vance. |
| [cap-05-reforcos.js](cap-05-reforcos.js) | 5. Reforços | Luta | O alarme toca e os reforços chegam: ala especial, refeitório e lavanderia. A rota leva de volta à cela A3. |
| [cap-06-o-esgoto.js](cap-06-o-esgoto.js) | 6. O esgoto | Jogável e luta | O Brayan encontra o Daniel na cela A3. Os dois passam pelo banheiro antes de descer ao esgoto: vapor, válvulas, luta e enchente. |
| [cap-07-o-inicio-de-uma-amizade.js](cap-07-o-inicio-de-uma-amizade.js) | 7. O início de uma amizade | Cutscene | Na rua, os dois se cumprimentam e vão embora de carro. |
| [cap-08-retorno-a-praca.js](cap-08-retorno-a-praca.js) | 8. Retorno à praça | Cutscene | De volta à praça: a promessa e o pedido de um barco. |
| [cap-09-retorno-ao-presente.js](cap-09-retorno-ao-presente.js) | 9. Retorno ao presente | Cutscene | De volta ao barco. O destino continua em segredo. |

## Outros arquivos

| Arquivo | O que tem |
|---|---|
| [dados.js](dados.js) | Medidas dos mapas, objetos e bonecos. Gerado pelo ateliê, não edite à mão |
| [dados-cela.js](dados-cela.js) | Mapa e colisões da cela A3, gerados por `atelie/cela15.py`. |
| [pecas.js](pecas.js) | Peças das cenas deste episódio: cenários, objetos, animações e personagens. Os capítulos usam estas peças |

## Imagens (`img/`)

21 imagens usadas só neste episódio: `avenida15`, `bustos15`, `bustos15r`, `carlado15`, `carta15`, `cela15`, `esgoto15`, `fundoesg15`, `fundolav15`, `fundomanha15`, `fundopraca15`, `fundopris15`, `fundorua15`, `gente15`, `gente15b`, `objetos15`, `praca15`, `prisao15`, `prisao15g`, `rua15d`, `rua15n`.

As imagens que aparecem em mais de um episódio ficam em [`motor/img`](../../motor/img).

## Para testar

```
node ferramentas/robo.js 15 0
```

O primeiro número é o do episódio na lista do jogo (15); o segundo, o capítulo contando do zero.
