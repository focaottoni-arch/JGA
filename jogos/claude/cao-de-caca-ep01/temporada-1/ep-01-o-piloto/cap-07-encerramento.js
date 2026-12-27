// EP 01 · Capítulo 7: Encerramento
function* noite() {
  Som.musica(null); cenario('rua', 420, 556, 1.2); preto = 1; cena.obj = MP.rua.postes.map(([x, y]) => ({ n: 'poste', x, y })); Som.clima(1); const e = ator('d17', 376, 557, 2, { luz: 0 }), carro = { on: 0, o: { n: 'carro', x: 150, y: 646 } }; cena.extra = noiteViva(e, carro); cena.obj.push(carro.o);
  const passa = { p(dt) { if (!carro.on) { carro.on = 1; som('carro'); } carro.o.x += 210 * dt; return carro.o.x > 1000; }, fim() { carro.on = 0; carro.o.x = -400; } }; yield 1;
  yield junto(abre(2.4), vai(e, 590, 557, 40), depois(1.2, passa), move(5.3, k => corta(e.x + 46 - 40 * k, 566 - 8 * k, entre(1.1, 1.75, k)))); carro.on = 0; carro.o.x = -400;
  som('vibra'); yield .75; som('vibra'); yield .4; e.d = 0; yield .4; e.an = 'bo'; som('assobio', .4); yield .6; e.an = 'ce'; som('tique', 1.2); yield junto(move(1.3, k => { e.luz = k; corta(entre(596, 590, k), entre(558, 556, k), entre(1.75, 3.1, k)); }));
  yield celularDePerto(); e.luz = 0; yield .5; e.an = 'bo'; som('assobio', .4); yield .6; e.an = 'id'; yield .7; e.d = 2; yield .35; Som.musica('misterio');
  let v = 0; yield junto(vai(e, 1030, 557, 37), move(11.8, (k, t) => { corta(e.x - 70 * k, entre(556, 604, k), entre(3.1, .66, 1 - (1 - k) ** 1.6)); if (t > 7.2 && !v) { v = 1; pretoV = 1 / 4.4; } })); preto = 1; pretoV = 0; yield .8; yield telaFinal(); paraMenu();
}
