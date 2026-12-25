// Regras do Chronos, Razek, Capitão Caos, General Breu e Pavio. Como o jogo.js, aqui nada desenha.
const oval = (x, y, R, f, k = .5) => { for (const e of [...J.bi]) if (e.h > 0 && Math.hypot(e.x - x, (e.y - y) / k) < R + e.r * .6) f(e); };
const para = (e, t) => { if (e.h > 0) e.pa = Math.max(e.pa || 0, t); };
const tonto = (e, t) => { if (e.h <= 0 || e.imu > J.t) return; e.st = Math.max(e.st, e.boss ? t * .3 : t); e.imu = J.t + t + 2; };
const recua = (e, d) => { if (e.h > 0 && !(e.pa > 0)) { e.s = Math.max(0, e.s - d * (e.boss ? .12 : 1)); e.pulo = .4; } };
const lerdo = (e, l, t) => { if (e.boss) l *= .45; if (l >= e.le || e.leT <= 0) e.le = l; e.leT = Math.max(e.leT, t); };
// pontos do caminho dentro do alcance, com um espaço entre eles
function trilha(x, y, al, vao) { const P = []; J.cams.forEach((c, ci) => c.p.forEach(p => { if (p[0] > camEsq() && p[0] < 800 - camEsq() && p[1] > 34 && p[1] < 306 && dist(p[0], p[1], x, y) < al && !P.some(q => dist(q.x, q.y, p[0], p[1]) < vao)) P.push({ c: ci, s: p[2], x: p[0], y: p[1] }); })); return P; }
const camEsq = () => (800 - VW) / 2 + 14, tem_ = (t, u) => J.ch.some(c => c.t === t && c.u === u);
function maisCheio(r) { let m = null, n = 0; for (const e of J.bi) { if (e.h <= 0) continue; let k = 0; for (const q of J.bi) if (q.h > 0 && dist(q.x, q.y, e.x, e.y) < r) k += q.boss ? 6 : 1; if (k > n) { n = k; m = e; } } return m; }
function pertinho(x, y, r, u, ja) { let m = null, d = r; for (const e of J.bi) if (e.h > 0 && !(ja && ja.has(e.id)) && ve(u, e)) { const z = dist(e.x, e.y - 6, x, y) - (e.boss ? 20 : 0); if (z < d) { d = z; m = e; } } return m; }
const refaz = u => { u.s = calcula(u.id, u.a); if (u.dob) u.s.al *= 2; };
const empilha = (e, u, d) => { e.qs = Math.min(3, (e.qT > 0 ? e.qs || 1 : 0) + 1); e.q = Math.max(e.q, d * u.s.q * .8 * e.qs); e.qT = Math.max(e.qT, u.s.qd); e.qu = u; };

// ---- tropa de porcelana: 0 soldado, 1 cavaleiro, 2 gigante ----
const TROPA = [{ h: 20, d: 1, v: .6, s: 30, r: 16, a: 8 }, { h: 34, d: 2, v: .6, s: 62, r: 20, a: 13 }, { h: 110, d: 4, v: 1.5, s: 17, r: 30 }], TERR = [78, 92], RESERVA = [];
const tropaDe = u => J.tropa.reduce((n, o) => n + (o.u === u && !o.fim ? 1 : 0), 0), gigante = u => J.tropa.some(o => o.u === u && o.k === 2 && !o.ex && !o.fim);
function alista(u, k, m, { ex = 0, dur = u.s.dt } = {}) { const o = RESERVA.pop() || {}; Object.assign(o, { u, k, ex, c: m.c, s: m.s, x: m.x, y: m.y, h: TROPA[k].h, hm: TROPA[k].h, vi: dur, m: dur, nasc: k === 2 ? .9 : .6, cd: .3, an: Math.random() * 4, bate: 0, foi: 0, dx: -1, fim: 0, off: k === 2 ? 0 : rnd(-6, 6) }); J.tropa.push(o); som('louca', k === 2 ? .6 : 1); return o; }
function recruta(u) {  // fragmentos viram tropa
  const m = chaoPerto(u); if (!m) return; const lim = u.s.li, novo = k => alista(u, k, { ...m, s: Math.min(J.cams[m.c].len - 2, m.s + rnd(-14, 26)) });
  for (let g = 0; g < 4; g++) {
    const n = tropaDe(u); if (n >= lim) return; const quer = u.a[0] > 2 && !gigante(u); if (quer && u.frag >= 15) { u.frag -= 15; novo(2); J.treme = Math.max(J.treme, .3); continue; }
    if (u.frag < 5 || (quer && n >= 4)) return; u.frag -= 5; novo(0); u.rec = (u.rec || 0) + 1; if (u.a[0] > 1 && u.rec % 3 === 0 && n + 1 < lim) novo(1);
  }
}
function caiu(e) {  // quem cai perto do General deixa um fragmento
  let m = null, d = 1e9; for (const u of J.un) if (u.id === 'breu' && noAlc(u, e, u.s.al)) { const z = dist(u.x, u.y, e.x, e.y); if (z < d) { d = z; m = u; } }
  if (m) { if (J.ch.filter(c => c.t === 'frag').length > 36) m.frag = Math.min(30, (m.frag || 0) + 1); else J.ch.push({ t: 'frag', u: m, x0: e.x, y0: e.y - 6, x: e.x, y: e.y - 6, T: 0, vi: .8, m: .8 }); }
}
function marcha(dt) {
  if (!J.tropa.length) return; let some = 0;
  for (const o of J.tropa) {
    if (o.fim) { o.fim -= dt; if (o.fim <= 0) { o.fim = -1; some = 1; } continue; } if (o.nasc > 0) { o.nasc -= dt; continue; } const Q = TROPA[o.k], u = o.u; o.vi -= dt; if (o.vi <= 0 || o.h <= 0 || !J.un.includes(u)) { o.fim = .45; som('caco', .8); continue; }
    o.cd -= dt; if (o.bate > 0) { o.bate -= dt; if (o.k === 2 && !o.foi && o.bate <= .3) { o.foi = 1; const X = o.x + o.dx * 40; fxE({ t: 'onda', x: X, y: o.y, r: 44, c: '#30dcc8', v: .4 }); J.treme = Math.max(J.treme, .35); som('bum', .7); for (const e of [...J.bi]) if (e.h > 0 && Math.hypot(e.x - X, (e.y - o.y) * 1.5) < 44 + e.r) { fere(e, u.s.ds * Q.d, 'exp', u); o.h -= e.boss ? 2 : .5; } } }
    let e = null, d = 1e9; for (const q of J.bi) if (q.h > 0 && ve(u, q)) { const z = dist(q.x, q.y, o.x, o.y) - (q.boss ? 22 : q.r * .5); if (z < Q.r && z < d) { d = z; e = q; } }
    if (e) { o.dx = e.x > o.x ? 1 : -1; if (o.cd <= 0) { o.cd = Q.v; o.bate = o.k === 2 ? .7 : .3; o.foi = 0; if (o.k < 2) { let n = 0; fere(e, u.s.ds * Q.d, 'fis', u); area2(e.x, e.y - 6, Q.a + u.a[0] * 4, q => { if (q !== e && n++ < u.a[0] * 2) fere(q, u.s.ds * Q.d * .8, 'fis', u); }); o.h -= e.boss ? 2 : 1; fxE({ t: 'k', x: e.x, y: e.y - (e.boss ? 20 : 8), a: rnd(-.9, .9), c: '#30dcc8', v: .12 }); som('corte', 1.2); } else som('assobio', .5); } }
    else if (o.bate <= 0) { o.s -= Q.s * dt; o.an += dt * (o.k === 1 ? 9 : o.k ? 3.4 : 6); if (o.s < 6) { o.vi = 0; continue; } const x = o.x; noCam(J.cams[o.c], o.s, PT); if (Math.abs(PT.x - x) > .05) o.dx = PT.x > x ? 1 : -1; o.x = PT.x; o.y = PT.y + o.off; }
  }
  if (some) { for (const o of J.tropa) if (o.fim < 0 && RESERVA.length < 60) RESERVA.push(o); J.tropa = J.tropa.filter(o => !(o.fim < 0)); }
}

// ---- ataques ----
Object.assign(ATQ, {
  eterno(u, L) {
    const N = Math.min(u.s.n, L.length), K = u.a[0] > 2 ? 4 : 3; u.ga = .6; u.combo++; for (let i = 0; i < N; i++) J.ch.push({ t: 'golpe', u, e: L[i], x: L[i].x, y: L[i].y - 8, r: u.s.ar, d: u.s.d / K, K, k: 0, T: -i * .05, vi: .6 + i * .05, m: .6, gr: u.a[0] > 1 && !i });
    for (let i = 0; i < u.s.nu; i++) { const a = -2.6 + i * .7; J.pr.push({ t: 'numero', q: i + (u.combo % 2) * 4, x: u.x + Math.cos(a) * 30, y: u.y - 22 + Math.sin(a) * 24, esp: .3 + i * .05, a, v: 340, e: L[(i + 1) % L.length], p: 1, d: u.s.d * (i < L.length - 1 ? .9 : .5), u, r: 7, vi: 2, ja: [] }); } som('areia');
  },
  ruptura(u, L) {
    const A = u.a[0], B = u.a[1], N = Math.min(u.s.n, L.length), x = maoX(u), y = maoY(u), ja = new Set(); u.ga = .5; u.combo++;
    for (let i = 0; i < N; i++) {
      const e = L[i], X = e.x, Y = e.y - (e.boss ? 26 : 8), l = dist(x, y, X, Y) || 1, dx = (X - x) / l, dy = (Y - y) / l, C = A > 2 ? Math.max(l, u.s.al) : l; fxE({ t: 'trinco', x, y, x1: x + dx * C, y1: y + dy * C, s: rnd(0, 9), g: A, v: .34 }); if (A) fxE({ t: 'vidro', x: X, y: Y, z: A > 3 ? 1 : A > 1 ? .75 : .55, v: .34 });
      if (A > 2) { for (const q of [...J.bi]) if (q.h > 0 && !ja.has(q.id) && ve(u, q)) { const ex = q.x - x, ey = q.y - (q.boss ? 26 : 8) - y, h = ex * dx + ey * dy; if (h > -4 && h < C && Math.abs(ex * dy - ey * dx) < 7 + q.r) { ja.add(q.id); fere(q, u.s.d, 'mag', u); } } } else if (!ja.has(e.id)) { ja.add(e.id); fere(e, u.s.d, 'mag', u); }
      area2(X, Y, u.s.ar, q => { if (!ja.has(q.id)) { ja.add(q.id); fere(q, u.s.d * .8, 'mag', u); } }); if (B && !i) J.ch.push({ t: 'chama', u, x: X, y: e.y, vi: 1.1, m: 1.1 });
    }
    if (B > 1) { const e = L[0]; noCam(e.cam, e.s + (e.st > 0 || e.pa > 0 ? 0 : e.b.s * .35 * (1 - (e.leT > 0 ? e.le : 0))), PT); J.pr.push({ t: 'vidroQ', x, y, x0: x, y0: y - 8, x1: PT.x, y1: PT.y - 6, T: 0, dur: .4, d: u.s.d * .8, u, vi: 9 }); } som('trinca');
  },
  mola(u, L) {
    const A = u.a[0], B = u.a[1], N = Math.min(u.s.n, L.length); u.combo++; u.ga = .5;
    for (let i = 0; i < N; i++) { const e = L[i]; if (!i && A > 3 && u.combo % 3 === 0) J.ch.push({ t: 'castelo', e, x: e.x, y: e.y, r: u.s.ar * 1.3, d: u.s.d * 1.1, u, T: 0, vi: 1, m: 1 }); else if (!i && A > 2) J.ch.push({ t: 'bobo', e, x: e.x, y: e.y, r: u.s.ar, d: u.s.d, u, T: 0, vi: .9, m: .9, l: u.dir }); else J.ch.push({ t: 'mola', e, x: e.x, y: e.y - 8, r: u.s.ar, d: u.s.d, u, T: -i * .08, vi: .52 + i * .08, m: .52, gr: A ? 1.35 : 1 }); }
    if (B > 1 && u.combo % 3 === 0) for (const e of L.slice(0, 3)) { recua(e, 34); fxE({ t: 'puxa', x: e.x, y: e.y - 6, v: .35 }); }
    if (B > 2) ioios(u, L, u.combo % 2 ? 1 : 2); som('mola', A ? .8 : 1);
  },
  general(u, L) {
    const B = u.a[1], d = u.s.d * (B > 2 ? 1 + Math.min(1, tropaDe(u) * .1) : 1), a = mira(u, L[0], 300); u.combo++; u.ga = .4;
    J.pr.push({ t: 'ondaG', x: maoX(u), y: maoY(u), a, v: 300, p: 3, d, u, r: u.s.ar, vi: (u.s.al + 30) / 300, ja: [], z: B ? 1 : 0 });
    for (let i = 1; i < u.s.n; i++) { const e = L[i % L.length], f = i < L.length ? 1 : .5; if (i < 3) J.ch.push({ t: 'copia', e, x: e.x + (i % 2 ? 20 : -20), y: e.y + 3, l: i % 2 ? -1 : 1, d: d * f, u, T: -i * .05, vi: .5 + i * .05, m: .5 }); else { const q = SOLTA[i - 3]; J.pr.push({ t: 'ondaM', x: u.x + q[0], y: u.y + q[1], a: mira(u, e, 300), v: 320, e, p: 1, d: d * f, u, r: 8, vi: 1.2, ja: [] }); } } som('onda');
  },
  forja(u, L) {
    const A = u.a[0], B = u.a[1], e = L[0], a = mira(u, e, 250); u.combo++; u.ga = .45; J.pr.push({ t: 'punho', x: maoX(u), y: maoY(u), a, v: 250, e, p: 1, d: u.s.d, u, r: 9, vi: 1.6, ja: [] });
    for (let i = 0; i < u.s.nu; i++) J.pr.push({ t: 'gotaF', x: u.x + (i - 1) * 9, y: u.y - 34, a: -1.57 + (i - 1) * .5, v: 210, e: L[(i + 1) % L.length], p: 1, d: u.s.d * (i < L.length - 1 ? .7 : .4), u, r: 6, vi: 1.8, ja: [] });
    if (A > 3) J.pr.push({ t: 'calor', x: maoX(u), y: maoY(u), a, v: 180, p: 99, d: u.s.d * .5, u, r: 15, vi: (u.s.al + 30) / 180, ja: [] });
    if (B > 2 && u.combo % 5 === 1) { J.ch.push({ t: 'tornado', c: e.c, s: Math.min(e.cam.len - 2, e.s + 26), x: e.x, y: e.y, r: 25, d: u.s.d * .25, u, k: 0, vi: 3.2, m: 3.2 }); som('vento', .7); } som('fogo'); som('punho');
  },
});
const SOLTA = [[-24, -36], [24, -38], [-30, -14], [30, -16]];
function ioios(u, L, n) { for (let i = 0; i < n; i++) J.pr.push({ t: 'ioio', x: u.x, y: maoY(u), a: mira(u, L[i % L.length], 220) + (i ? .3 * (i % 2 ? 1 : -1) : 0), T: 0, dur: .85, al: u.s.al, p: 3, d: u.s.d * .5, u, r: 9, vi: 2, ja: [], giro: i % 2 ? -1 : 1 }); som('raio', 1.2); }
// projéteis que chegam no ponto (CHEGA) e que batem em alguém (BATEU)
const CHEGA = { vidroQ(p) { const u = p.u; fxE({ t: 'vidroX', x: p.x1, y: p.y1, r: u.s.ar, v: .3 }); area2(p.x1, p.y1, u.s.ar, e => fere(e, p.d, 'mag', u)); som('caco'); som('bum', 1.4); } };
const BATEU = {
  punho(p, e) { p.p = 0; const u = p.u, A = u.a[0], B = u.a[1], r = u.s.ar; fxE({ t: 'fogoX', x: p.x, y: p.y, r, v: .3 }); if (A > 2) fxE({ t: 'espiral', x: e.x, y: e.y - 4, r: r * 1.6, v: .4 }); area2(p.x, p.y, r, q => fere(q, p.d, 'exp', u)); som('bum', 1.2);
    if (B && J.ch.filter(c => c.t === 'brasa' && c.u === u).length < 6) { noCam(e.cam, e.s, PT); J.ch.push({ t: 'brasa', x: PT.x, y: PT.y, r: B > 1 ? 30 : 18, d: u.s.d * (B > 1 ? .18 : .13), u, k: 0, vi: 3, m: 3, q: B > 1 ? 1 : 0 }); } },
  ioio(p, e) { fere(e, p.d, 'fis', p.u); tonto(e, .5); fxE({ t: 'z', x: p.u.x, y: p.u.y - 14, x1: e.x, y1: e.y - 8, c: '#30b8b0', v: .12 }); p.p--; },
};
// ---- poderes ----
const TEMPO = ['eternidade', 'colapso'];
const PODER = {
  eternidade(u) { for (const e of J.bi) { e.pa = 0; para(e, e.boss ? 3 : 8); } J.eter = 8; J.ch.push({ t: 'eterno', u, T: 0, vi: 9.4, m: 9.4 }); som('paratempo'); },
  colapso(u) { for (const e of J.bi) if (e.boss) { e.le = .5; e.leT = 5; } else para(e, 5); J.eter = 5; u.col = 5; J.ch.push({ t: 'colapso', u, T: 0, vi: 5.9, m: 5.9 }); som('estalo'); som('paratempo', 1.3); },
  horizonte(u) { let y = u.y, n = -1; for (let q = 60; q < 300; q += 8) { const k = J.bi.reduce((a, e) => a + (e.h > 0 && Math.abs(e.y - 6 - q) < 46 ? e.boss ? 8 : 1 : 0), 0); if (k > n) { n = k; y = q; } } J.ch.push({ t: 'horizonte', u, x: 400, y, d: u.s.d * 8, T: 0, vi: 1.7, m: 1.7 }); som('trinca', .5); },
  territorio(u) { J.ch.push({ t: 'absoluto', u, x: u.x, y: u.y, d: u.s.d, T: 0, k: 0, kx: 5, vi: 15, m: 15 }); som('buraco'); },
  carnaval(u) { const m = maisCheio(80) || { x: u.x, y: u.y, cam: J.cams[0], s: 0 }; J.ch.push({ t: 'carnaval', u, e: m, x: m.x, y: m.y, d: u.s.d, T: 0, k: 0, vi: 2.7, m: 2.7 }); som('mola', .5); },
  ferias(u) { J.ch.push({ t: 'ferias', u, x: u.x, y: u.y, T: 0, k: .4, vi: 12, m: 12 }); som('mola', .6); },
  reforcos(u) { let P = trilha(u.x, u.y, u.s.al * 1.3, 40); if (P.length < 5) P = trilha(u.x, u.y, 900, 90); P.sort(() => Math.random() - .5); P = P.slice(0, 5); [0, 0, 1, 0, 0, 1, 0, 0, 1, 2].forEach((k, i) => { const p = P[k === 2 ? 0 : i % P.length]; J.ch.push({ t: 'portal', u, x: p.x, y: p.y, c: p.c, s: p.s, q: k, T: -(i >= 5 ? .55 : 0) - (k === 2 ? .3 : 0), vi: 1.9, m: 1.9, dono: i < 5 }); }); som('portal'); },
  batalhao(u) { u.dob = 1; refaz(u); const P = trilha(u.x, u.y, u.s.al * .8, 26).sort(() => Math.random() - .5).slice(0, 8); J.ch.push({ t: 'batalhao', u, P, T: 0, k: .3, vi: 12, m: 12 }); som('louca', .7); },
  estouro(u) { J.ch.push({ t: 'estouro', u, x: u.x, y: u.y - 4, d: u.s.d * 5 / 3, T: 0, ja: [[], [], []], vi: 1.7, m: 1.7 }); J.treme = .6; som('fogareu'); },
  festival(u) { J.ch.push({ t: 'festival', u, x: u.x, y: u.y, T: 0, k: 0, i: 0, vi: 10, m: 10 }); som('fogareu', .8); },
};
// ---- o que fica no chão, passo a passo ----
const PASSO = {
  golpe(c) { const f = Math.floor((c.T - .1) / .09); if (c.T >= .1 && c.k < c.K && f >= c.k) { c.k++; const e = c.e; if (e.h > 0) { c.x = e.x; c.y = e.y - (e.boss ? 24 : 8); } const u = c.u; fxE({ t: 'soco', x: c.x + rnd(-9, 9), y: c.y + rnd(-8, 8), r: 9 + u.a[0] * 1.5, a: rnd(0, TAU), v: .2, cz: 1 }); area2(c.x, c.y, c.r, q => fere(q, c.d, 'mag', u)); if (c.gr && c.k === c.K) { fxE({ t: 'onda', x: c.x, y: c.y + 6, r: c.r * 1.5, c: '#ffd8a0', v: .35, cz: 1 }); som('bum', 1.2); } som('soco'); } },
  mola(c) { if (c.T < 0) return; if (c.e.h > 0 && c.T < .2) { c.x = c.e.x; c.y = c.e.y - (c.e.boss ? 26 : 8); } if (c.T >= .2 && !c.hit) { c.hit = 1; area2(c.x, c.y, c.r, q => fere(q, c.d, 'fis', c.u)); fxE({ t: 'onda', x: c.x, y: c.y, r: c.r, c: '#e8dcc8', v: .2 }); som('soco', .9); } },
  bobo(c) { segue(c, .3); if (c.T >= .34 && !c.hit) { c.hit = 1; area2(c.x, c.y - 6, c.r, q => { fere(q, c.d, 'fis', c.u); if (!q.boss && q.h > 0) q.pulo = .3; }); fxE({ t: 'onda', x: c.x, y: c.y, r: c.r * 1.1, c: '#c89c48', v: .3 }); J.treme = Math.max(J.treme, .25); som('bum', .9); som('mola', 1.3); } },
  castelo(c) { segue(c, .3); if (c.T >= .38 && !c.hit) { c.hit = 1; area2(c.x, c.y - 6, c.r, q => fere(q, c.d, 'fis', c.u)); fxE({ t: 'onda', x: c.x, y: c.y, r: c.r * 1.2, c: '#30b8b0', v: .4 }); J.treme = Math.max(J.treme, .5); som('bum', .6); } },
  carnaval(c) { const H = [.6, 1.3, 2.05], u = c.u; if (c.k < 3 && c.T >= H[c.k]) { const r = [52, 78, 108][c.k], d = c.d * [1.5, 2, 3][c.k]; c.k++; J.treme = .5 + c.k * .3; som('bum', 1 - c.k * .2); fxE({ t: 'onda', x: c.x, y: c.y, r, c: '#c89c48', v: .45 }); area2(c.x, c.y - 6, r, q => { fere(q, d, 'fis', u); if (q.h > 0) { q.imu = 0; tonto(q, 2); } }); } },
  ferias(c, dt) { const u = c.u; u.tv = 1.75; u.tvT = .1; c.x = u.x; c.y = u.y; for (const e of J.bi) if (noAlc(u, e, u.s.al)) lerdo(e, .4, .2); c.k -= dt; if (c.k <= 0) { c.k = 2; som('mola', .7); fxE({ t: 'onda', x: u.x, y: u.y, r: u.s.al, c: '#30b8b0', v: .6 }); const L = J.bi.filter(e => e.h > 0 && noAlc(u, e, u.s.al)); for (const e of L) { recua(e, 40); fere(e, u.s.d * .8, 'fis', u); } if (L.length) ioios(u, L, 3); } },
  chama() { }, puxa() { },
  frag(c) { const f = Math.min(1, c.T / .7), u = c.u; c.x = lerp(c.x0, u.x, f * f); c.y = lerp(c.y0, u.y - 20, f * f) - Math.sin(f * Math.PI) * 22; if (f >= 1) { c.vi = 0; u.frag = Math.min(30, (u.frag || 0) + 1); som('caco', 1.4); } },
  copia(c) { if (c.T >= .16 && !c.hit) { c.hit = 1; const e = c.e.h > 0 ? c.e : pertinho(c.x, c.y, 50, c.u); if (e) { fere(e, c.d, 'mag', c.u); fxE({ t: 'k', x: e.x, y: e.y - (e.boss ? 24 : 8), a: rnd(-.8, .8), c: '#30dcc8', v: .16 }); } } },
  portal(c) { if (c.T >= .7 && !c.hit) { c.hit = 1; alista(c.u, c.q, c, { ex: 1, dur: 25 }).nasc = .25; } },
  batalhao(c, dt) { const u = c.u; u.tv = 2.5; u.tvT = .1; c.k -= dt; if (c.k <= 0) { c.k = .45; c.P.forEach(p => { p.a = 0; const e = pertinho(p.x, p.y, 58, u); if (e) { p.a = .3; p.l = e.x > p.x ? 1 : -1; fere(e, u.s.d * .6, 'mag', u); fxE({ t: 'fio', x: p.x + p.l * 10, y: p.y - 16, x1: e.x, y1: e.y - (e.boss ? 24 : 8), v: .16 }); } }); som('onda', 1.3); } for (const p of c.P) if (p.a > 0) p.a -= dt; if (c.vi <= .02) { u.dob = 0; refaz(u); } },
  brasa(c, dt) { c.k -= dt; if (c.k <= 0) { c.k = .4; const u = c.u; oval(c.x, c.y, c.r, e => { if (!e.b.voa && ve(u, e)) { fere(e, c.d, 'exp', u, { q: 1 }); if (e.h > 0 && e.qT < .5) { e.q = Math.max(e.q, u.s.d * u.s.q * .5); e.qT = 1; e.qu = u; } } }, .6); } },
  tornado(c, dt) { const m = J.cams[c.c]; c.s = Math.max(4, c.s - 36 * dt); noCam(m, c.s, PT); c.x = PT.x; c.y = PT.y; c.k -= dt; if (c.k <= 0) { c.k = .3; area2(c.x, c.y - 10, c.r, e => { fere(e, c.d, 'exp', c.u, { q: 1 }); lerdo(e, .2, .5); if (e.h > 0) { e.q = Math.max(e.q, c.u.s.d * c.u.s.q * .5); e.qT = Math.max(e.qT, 1); e.qu = c.u; } }); } },
  coluna(c) { if (c.T >= .5 && !c.hit) { c.hit = 1; const u = c.u; area2(c.x, c.y - 8, c.r, e => { fere(e, c.d, 'exp', u, { q: 1 }); if (e.h > 0) empilha(e, u, u.s.d); }); som('fogo', .7); } },
  estouro(c) { const u = c.u, R = Math.max(150, u.s.al * 1.25); c.R = R; for (let i = 0; i < 3; i++) { const r = (c.T - .35 - i * .22) * R * 1.6; if (r <= 0 || r > R + 30) continue; oval(c.x, c.y, Math.min(r, R), e => { if (!c.ja[i].includes(e.id)) { c.ja[i].push(e.id); fere(e, c.d, 'exp', u, { q: 1 }); if (e.h > 0) { e.q = Math.max(e.q, u.s.d * u.s.q * .8); e.qT = 6; e.qu = u; } } }, .7); } },
  festival(c, dt) { const u = c.u; for (const e of J.bi) if (noAlc(u, e, u.s.al)) lerdo(e, .3, .2); c.k -= dt; if (c.k <= 0 && c.vi > .9) { c.k = .75; if (!c.P) c.P = trilha(u.x, u.y, u.s.al, 30); c.P.filter((p, i) => i % 2 === c.i % 2).sort(() => Math.random() - .5).slice(0, 7).forEach(p => J.ch.push({ t: 'coluna', x: p.x, y: p.y, r: 25, d: u.s.d * .9, u, T: 0, vi: 1.15, m: 1.15 })); c.i++; } },
  eterno() { }, colapso(c) { const u = c.u; if (c.T >= 5 && !c.hit) { c.hit = 1; u.col = 0; let n = 0; for (const e of [...J.bi]) if (e.marca) { const d = e.marca; e.marca = 0; n++; fxE({ t: 'marcaX', x: e.x, y: e.y - (e.boss ? 26 : 8), r: 16 + (e.nm || 1) * 2, v: .4, cz: 1 }); fere(e, d, 'mag', u, { q: 1, bl: 1 }); e.nm = 0; } J.treme = .8; J.ch.push({ t: 'volta', u, x: u.x, y: u.y, T: 0, vi: .9, m: .9 }); som('voltatempo'); if (n) som('bum', .8); } },
  volta() { },
  horizonte(c) { const u = c.u; if (c.T >= .55 && !c.hit) { c.hit = 1; J.treme = 1.2; som('caco', .6); som('bum', .5); for (const e of [...J.bi]) if (e.h > 0 && Math.abs(e.y - (e.boss ? 26 : 6) - c.y) < 46 + e.r) fere(e, c.d, 'mag', u, { bl: 1 }); } },
  absoluto(c, dt) { const u = c.u, R = 184; c.x = u.x; c.y = u.y; oval(c.x, c.y, R, e => { if (!e.boss) lerdo(e, .4, .2); }); c.k -= dt; if (c.k <= 0) { c.k = .3; let n = 0; oval(c.x, c.y, R, e => { fere(e, c.d * .2, 'mag', u, { q: 1, bl: 1 }); if (n++ < 5) fxE({ t: 'talho', x: e.x, y: e.y - (e.boss ? 26 : 8), a: rnd(0, 3.14), v: .22 }); }); for (let i = 0; i < 3; i++) { const a = rnd(0, TAU), q = Math.sqrt(Math.random()) * R; fxE({ t: 'talho', x: c.x + Math.cos(a) * q, y: c.y + Math.sin(a) * q * .5, a: rnd(0, 3.14), v: .25 }); } } c.kx -= dt; if (c.kx <= 0.02) { c.kx = 5; J.treme = .7; som('bum', .6); som('fogareu'); fxE({ t: 'termica', x: c.x, y: c.y, r: R, v: .5 }); oval(c.x, c.y, R, e => fere(e, c.d * 2.5, 'mag', u, { bl: 1 })); } },
};
const segue = (c, ate) => { if (c.e && c.e.h > 0 && c.T < ate) { c.x = c.e.x; c.y = c.e.y; } };
// ---- o que cada um faz o tempo todo ----
function forcas(dt) {
  if (J.eter > 0) J.eter -= dt; const alvoC = J.ch.some(c => c.t === 'eterno' && c.T < 8) ? 1 : J.ch.some(c => c.t === 'colapso' && c.T < 5) ? .55 : 0; J.cinza = alvoC > J.cinza ? Math.min(alvoC, J.cinza + dt * 4) : Math.max(alvoC, J.cinza - dt * .75);
  for (const u of J.un) {
    if (u.tvT > 0) u.tvT -= dt; if (u.col > 0) u.col -= dt; if (u.estalo > 0) u.estalo -= dt; if (u.est > 0) continue; const A = u.a[0], B = u.a[1];
    if (u.id === 'chronos') { if (B > 2 && J.est === 'luta' && !(J.eter > 0) && (u.ip = (u.ip === undefined ? 1 : u.ip) - dt) <= 0) { const L = J.bi.filter(e => e.h > 0 && ve(u, e) && noAlc(u, e, u.s.al)); if (!L.length) { u.ip = .2; continue; } u.ip = 12; u.estalo = .5; J.ch.push({ t: 'volta', u, x: u.x, y: u.y, T: 0, vi: .9, m: .9, R: u.s.al, instante: 1 }); som('estalo'); for (const e of L) if (e.boss) lerdo(e, .6, 2); else if (!(e.imP > J.t)) { para(e, 2); e.imP = J.t + 7; } } }
    else if (u.id === 'razek') { if (B > 2 && !tem_('absoluto', u) && (u.tk = (u.tk || 0) - dt) <= 0) { u.tk = .5; let n = 0; oval(u.x, u.y, TERR[B - 3], e => { if (!ve(u, e)) return; fere(e, u.s.d * .13, 'mag', u, { q: 1 }); if (n++ < 3) fxE({ t: 'talho', x: e.x, y: e.y - (e.boss ? 26 : 8), a: rnd(0, 3.14), v: .2 }); }); } }
    else if (u.id === 'caos') { if (B) { if (!u.zo) u.zo = chaoPerto(u); if (u.zo) oval(u.zo.x, u.zo.y, B > 3 ? 92 : 62, e => { if (e.b.voa) return; lerdo(e, .2, .2); if (!(e.pulo > 0) && !(e.pa > 0) && !(e.st > 0) && !e.boss) e.pulo = .4; }, .46); } }
    else if (u.id === 'breu') { if (u.frag >= 5 && J.est === 'luta') recruta(u); }
    else if (u.id === 'pavio' && B > 3) { if (!u.pil || u.pilA !== u.s.al) { u.pilA = u.s.al; const P = trilha(u.x, u.y, u.s.al * .85, 34); u.pil = P.length > 5 ? [0, 1, 2, 3, 4].map(i => P[Math.floor(i * P.length / 5)]) : P; } if (J.est === 'luta' && (u.pk = (u.pk || 0) - dt) <= 0) { u.pk = 1.3; for (const p of u.pil) if (pertinho(p.x, p.y, 40, u)) J.ch.push({ t: 'coluna', x: p.x, y: p.y, r: 22, d: u.s.d * .4, u, T: .25, vi: .9, m: 1.15, z: .7 }); } }
  }
  marcha(dt);
}
