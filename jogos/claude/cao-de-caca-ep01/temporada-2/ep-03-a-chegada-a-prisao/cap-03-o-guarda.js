// O confronto usa o motor do jogo, sem armas. O ponto salvo é o terraço.
function* guarda16() {
  cenario('terraco16', 423, 203, .88);
  Som.musica(null);
  Som.mar(.035);
  Som.brisa(.49);
  cena.extra = luzTerraco16;
  ROT.semPular = 1;
  const j = J(353, 212, 2);
  L.local = 1;
  L.semFoco = 1;
  HEROI = 'l16';
  L.cam12 = c => {
    c.ax = 432 + (j.x - 432) * .36;
    c.ay = 204 + (j.y - 212) * .2;
    c.az = .87;
  };
  const e = poe(L, 'n16', 526, 216);
  e.dir = 3;
  L.ini = [];
  const a = ator('l16', 313, 213, 2);
  const b = ator('n16', 561, 216, 3);
  j.desenha = () => true;
  yield abre(.5);
  yield junto(passos16(a, 353, 212, .66), passos16(b, 526, 216, .66));
  b.an = 'surpresa:1';
  som('guarda16');
  yield .13;
  b.an = 'surpresa:2';
  yield .20;
  b.an = 'surpresa:4';
  a.an = 'defesa:1';
  yield .22;
  cena.at = [];
  j.desenha = null;
  e.cd = .8;
  L.ini = [e];
  MODO = 'luta';
  ONDA = { rot: 'CONFRONTO', falta: 0 };
  const duelo = combate([], 'CONFRONTO');
  duelo.rev = () => {
    e.st = 'caido';
    e.hp = 0;
    j.x = 455;
  };
  yield duelo;
  MODO = 'cut';
  ONDA = null;
  j.mov = 0;
  guardaEst();
  while (e.st === 'nocaute') {
    yield .08;
    e.t += .08;
    if (e.t >= .62) muda(e, 'caido');
  }
  yield* asQuatroHoras16(j, e);
}

function passos16(a, x, y, duracao, corre = false) {
  const x0 = a.x, y0 = a.y;
  const dx = x - x0, dy = y - y0;
  a.d = Math.abs(dx) >= Math.abs(dy) ? (dx < 0 ? 3 : 2) : (dy < 0 ? 1 : 0);
  let t = 0, anterior = -1;
  return {
    p(dt) {
      t += dt;
      const k = cl(t / duracao, 0, 1);
      a.x = entre(x0, x, k);
      a.y = entre(y0, y, k);
      a.an = quadroAcao16(a.e, corre ? 'correndo' : 'andando', t, corre ? 13 : 9);
      const i = Math.floor(t * (corre ? 5 : 3));
      if (i !== anterior) { anterior = i; som('passoNoAlto16', corre ? 1 : .7); }
      if (k < 1) return false;
      a.an = 'parado:0';
      return true;
    },
    fim() { a.x = x; a.y = y; a.an = 'parado:0'; },
  };
}
