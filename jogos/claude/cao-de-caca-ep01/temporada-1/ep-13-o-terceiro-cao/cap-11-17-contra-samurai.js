// EP 13 · Capítulo 11: 17 contra Samurai
// ==== 11 · 17 contra Samurai ====
function* samurai13() {
  HEROI = 'l13r'; const v = volta13(), fase = v > 0 && v < 4 ? v - 1 : 0, E = { fila: [] }; sag13(560, 420, 1.2); Som.musica(fase > 1 ? 'chefe13b' : 'chefe13'); E.cv = conversa12(E); preto = 1; if (fase > 1) for (const o of cena.obj) if (o.n === 'coluna13') o.n = 'colq13'; if (!v) { ator('l13r', 560, 340, 0, { an: 'g0' }); ator('sam', 560, 470, 1, { an: 'g0' }); } yield abre(.25); if (!v) { yield apresenta('SAMURAI', '#05-6  ·  O TERCEIRO CÃO', 6); } cena.at = []; J(560, 500, 1); if (!v) dica('Cada corte deixa uma marca em você. O SAQUE abre todas de uma vez', 5); yield* duelo13(E, fase); Som.musica(null); yield* fimSam13();
}
