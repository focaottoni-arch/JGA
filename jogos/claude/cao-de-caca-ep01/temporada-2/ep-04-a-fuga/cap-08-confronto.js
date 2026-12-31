function* confrontacao17() {
  palcoFuga17('cais-fuga', 440, 224);
  HEROI = 'l16';
  const j = J(340, 229, 2);
  L.local = 1;
  L.semFoco = 1;
  const eu = ator('l16', 308, 229, 2, { an:'parado:0' });
  j.desenha = () => true;
  const guarda = ator('n16', 538, 232, 3, { an:'surpresa:2' });
  yield abre(.45);
  yield junto(passos16(eu,340,229,.55), passos16(guarda,505,232,.55));
  yield fala('pol', 'Foi você!');
  cena.at = [];
  j.desenha = null;
  const e = poe(L, 'n16', 505, 232);
  e.dir = 3;
  const duelo = combate([], 'CONFRONTO');
  duelo.rev = () => { e.hp = 0; e.st = 'caido'; };
  yield duelo;
  MODO = 'cut';
  ONDA = null;
  while (e.st === 'nocaute') {
    yield .08;
    e.t += .08;
    if (e.t >= .62) muda(e,'caido');
  }
  yield .66;
  yield some2(.5);
  if (!REVER) comeca(CAP_CONCLUSAO17);
}
