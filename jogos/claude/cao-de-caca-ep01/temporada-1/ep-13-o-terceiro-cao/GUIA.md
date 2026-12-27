# Temporada 1 · EP 13 — O TERCEIRO CÃO

> Este guia conta a história do episódio.

O fim da primeira temporada: a perda do Brayan, a prisão do 17, o Samurai e a entrevista ao vivo.

## Capítulos

| Arquivo | Capítulo | Tipo | O que acontece |
|---|---|---|---|
| [cap-01-o-mesmo-segundo.js](cap-01-o-mesmo-segundo.js) | 1. O mesmo segundo | Luta | A luta continua do mesmo segundo em que o EP 12 parou. |
| [cap-02-a-luz-se-apaga.js](cap-02-a-luz-se-apaga.js) | 2. A luz se apaga | Cutscene | A munição acaba e a luz também. |
| [cap-03-o-primeiro-sentimento.js](cap-03-o-primeiro-sentimento.js) | 3. O primeiro sentimento | Cutscene | O 17 sente alguma coisa pela primeira vez. |
| [cap-04-antes-da-cca.js](cap-04-antes-da-cca.js) | 4. Antes da CCA | Cutscene | A lembrança da mãe, antes da CCA. O nome do 17 fica tarjado. |
| [cap-05-a-lagrima.js](cap-05-a-lagrima.js) | 5. A lágrima | Cutscene | A despedida do Brayan. |
| [cap-06-a-denuncia.js](cap-06-a-denuncia.js) | 6. A denúncia | Cutscene e jogável | O 17 liga para a polícia e é preso pelo detetive. |
| [cap-07-o-interrogatorio.js](cap-07-o-interrogatorio.js) | 7. O interrogatório | Cutscene | O interrogatório. |
| [cap-08-a-invasao.js](cap-08-a-invasao.js) | 8. A invasão | Cutscene e jogável | A energia da delegacia cai e o Samurai entra. |
| [cap-09-o-corredor.js](cap-09-o-corredor.js) | 9. O corredor | Cutscene | O 17 no corredor, com as mãos presas. |
| [cap-10-o-despertar.js](cap-10-o-despertar.js) | 10. O despertar | Cutscene | O 17 desperta. |
| [cap-11-17-contra-samurai.js](cap-11-17-contra-samurai.js) | 11. 17 contra Samurai | Luta | 17 contra Samurai. |
| [cap-12-uma-nova-missao.js](cap-12-uma-nova-missao.js) | 12. Uma nova missão | Cutscene e jogável | O 17 sai da delegacia por conta própria. |
| [cap-13-ao-vivo.js](cap-13-ao-vivo.js) | 13. Ao vivo | Cutscene | O epílogo: a entrevista ao vivo e os créditos. |

## Outros arquivos

| Arquivo | O que tem |
|---|---|
| [chefe-samurai.js](chefe-samurai.js) | O Samurai como chefe |
| [coberta.js](coberta.js) | A coberta desenhada em cima do Brayan. Gerado pelo ateliê |
| [dados.js](dados.js) | Medidas dos mapas, objetos e bonecos. Gerado pelo ateliê, não edite à mão |
| [epilogo.js](epilogo.js) | Peças do epílogo e dos créditos |
| [palco-das-cutscenes.js](palco-das-cutscenes.js) | Cutscenes vistas de lado, com o corpo inteiro. Serve para qualquer episódio |
| [pecas.js](pecas.js) | Peças das cenas deste episódio: cenários, objetos, animações e personagens. Os capítulos usam estas peças |

## Imagens (`img/`)

16 imagens usadas só neste episódio: `bustos13`, `bustos13r`, `casa13`, `deleg13`, `fundocasa13`, `fundodel13`, `fundoint13`, `fundoquin13`, `fundosag13`, `gente13`, `interr13`, `lut_l13`, `objetos13`, `palma13`, `punhos13`, `saguao13`.

As imagens que aparecem em mais de um episódio ficam em [`motor/img`](../../motor/img).

## Para testar

```
node ferramentas/robo.js 13 0
```

O primeiro número é o do episódio na lista do jogo (13); o segundo, o capítulo contando do zero.
