// Os cinco da versão 1.4: Brígida, Corvino, Isolda, Mirra e Valete. Primeiro as regras, depois o desenho.
const conta = (t, u) => J.pr.reduce((n, p) => n + (p.t === t && p.u === u ? 1 : 0), 0);
// carta: [nome, chance, dano]
const BARALHO = [['2', 20, .4], ['5', 24, .8], ['8', 22, 1.2], ['J', 13, 1.8], ['Q', 10, 2.4], ['K', 7, 3.5], ['ÁS', 4, 8]];
function compra(u) { const B = BARALHO.map(([n, w, d], i) => [i, w * (i > 3 && u.a[1] > 1 ? 1.5 : 1)]); let q = Math.random() * B.reduce((a, b) => a + b[1], 0); for (const [i, w] of B) if ((q -= w) < 0) return i; return 0; }
function adoece(e, u, salto, d = u.s.d) { if (e.h <= 0 || e.fora) return; if (e.praga && e.praga.d > d) return; e.praga = { u, d, t: u.s.du, k: .4, s: salto, sk: .7 }; }
function vizinho(e, r = 62) { let m = null, d = r; for (const q of J.bi) if (q !== e && q.h > 0 && !q.praga) { const z = dist(q.x, q.y, e.x, e.y); if (z < d) { d = z; m = q; } } return m; }
function soltaCorvo(u, e, x, y, d) { J.pr.push({ t: 'corvo', x, y, a: Math.atan2(e.y - y, e.x - x) + rnd(-1.4, 1.4), v: 250, p: u.s.p, d, u, r: 7, vi: 5, ja: [], e }); }
Object.assign(ATQ, {
  bigorna(u, L) { for (const e of L.slice(0, u.s.n)) J.ch.push({ t: 'espada', e, x: e.x, y: e.y, u, d: u.s.d, r: u.s.ar, T: 0, vi: .55, m: .55 }); for (let i = 0; i < 4; i++) fxP(maoX(u) + 4, u.y - 6, rnd(-40, 40), rnd(-60, -20), '#6cf0a0', .35, 2, 160); som('punho'); },
  corvos(u, L) { if (conta('corvo', u) > 16) return false; for (let i = 0; i < u.s.n; i++) soltaCorvo(u, L[i % L.length], maoX(u), maoY(u) - 4, u.s.d); som('assobio', 1.5); },
  duelo(u, L) {  // só um alvo: não troca enquanto ele estiver vivo e no alcance
    let e = u.riv && u.riv.h > 0 && !u.riv.fora && noAlc(u, u.riv, u.s.al) && ve(u, u.riv) ? u.riv : null; if (!e) { e = L[0]; u.riv = e; u.foco = Math.floor((u.foco || 0) * (u.a[0] > 1 ? .5 : 0)); }
    u.dir = e.x >= u.x ? 1 : -1; const d = u.s.d * (1 + .12 * (u.foco || 0)); u.foco = Math.min(u.a[0] > 2 ? 16 : 10, (u.foco || 0) + 1);
    for (let i = 0; i < u.s.n; i++) { if (e.h <= 0) break; fere(e, d, 'fis', u); fxE({ t: 'estoc', x: maoX(u), y: maoY(u), x1: e.x, y1: e.y - (e.boss ? 26 : 8) + i * 4, v: .16 }); } som('corte', 1.4);
  },
  praga(u, L) { for (const e of L.sort((a, b) => (a.praga ? 1 : 0) - (b.praga ? 1 : 0)).slice(0, u.s.n)) { const a = Math.atan2(e.y - 8 - maoY(u), e.x - maoX(u)); J.pr.push({ t: 'seringa', x: maoX(u), y: maoY(u), a, v: 330, p: 1, d: u.s.d, u, r: 6, vi: 1.4, ja: [], e }); } som('assobio', 1.2); },
  cartas(u, L) { for (let i = 0; i < u.s.n; i++) { const c = compra(u), e = L[i % L.length]; J.pr.push({ t: 'carta', q: c, x: maoX(u), y: maoY(u), a: Math.atan2(e.y - 8 - maoY(u), e.x - maoX(u)) + (i - (u.s.n - 1) / 2) * .3, v: 340, p: 1, d: u.s.d * BARALHO[c][2], u, r: 7, vi: 1.5, ja: [], e }); } som('carta', 1.5); },
});
Object.assign(BATEU, {
  corvo(p, e) { const u = p.u; fere(e, p.d, 'fis', u); fxE({ t: 'k', x: e.x, y: e.y - (e.boss ? 24 : 8), a: rnd(-1, 1), c: '#5c5c8c', v: .14 }); if (Math.random() < .5) estilha(p.x, p.y, '#24243a', 2); p.p--; p.a += rnd(-1.5, 1.5); },
  seringa(p, e) { p.p = 0; fere(e, p.d * 1.7, 'mag', p.u); adoece(e, p.u, p.u.s.p); fxE({ t: 'n', x: e.x, y: e.y - 8, r: 12, v: .2 }); som('splash', 1.4); },
  carta(p, e) { p.p = 0; const u = p.u, c = p.q, n = BARALHO[c][0]; fere(e, p.d, 'mag', u, { bl: c > 3 }); if (c > 3) fxTx(e.x, e.y - 28, n + '!', c > 5 ? '#ffe45c' : '#ffb0b8', .7, c > 5 ? 24 : 17); if (c > 4 || u.a[0] > 2) area2(e.x, e.y - 6, u.s.ar, q => { if (q !== e) fere(q, p.d * .6, 'mag', u); }); if (c > 5) { fxE({ t: 'x', x: e.x, y: e.y - 6, r: 34, c: '#ffd86c', v: .3 }); J.treme = Math.max(J.treme, .3); som('bum'); } if (u.a[1] > 2 && c < 1) ganha(4); },
});
Object.assign(PODER, {
  arsenal(u) { J.ch.push({ t: 'arsenal', u, x: u.x, y: u.y, k: 0, T: 0, vi: 8, m: 8 }); som('trinca'); },
  revoada(u) { J.ch.push({ t: 'revoada', u, x: u.x, y: u.y, k: 0, T: 0, vi: 5, m: 5 }); J.treme = .4; som('fogareu', 1.4); },
  ultimoato(u) { const L = J.bi.filter(e => e.h > 0).sort((a, b) => b.h - a.h); if (!L.length) { u.hcd = 2; return; } const e = L[0]; J.ch.push({ t: 'ato', u, e, x: e.x, y: e.y, k: 0, n: 0, T: 0, vi: 1.9, m: 1.9 }); som('estalo'); },
  epidemia(u) { for (const e of J.bi) if (e.h > 0) { adoece(e, u, u.s.p + 2, u.s.d * 1.8); fxE({ t: 'n', x: e.x, y: e.y - 8, r: 14, v: .4 }); } fxAnel(u.x, u.y, 260, '#b4c83c', .7); som('fogareu', .8); },
  allin(u) { const c = [0, 0, 0, 0, 0].map(() => compra(u)), q = {}; c.forEach(k => q[k] = (q[k] || 0) + 1); const m = Object.values(q).sort((a, b) => b - a), r = m[0] >= 4 ? ['QUADRA!', 26] : m[0] === 3 && m[1] === 2 ? ['FULL HOUSE!', 20] : m[0] === 3 ? ['TRINCA!', 14] : m[0] === 2 && m[1] === 2 ? ['DOIS PARES!', 10] : m[0] === 2 ? ['PAR!', 7] : ['NADA...', 4]; J.ch.push({ t: 'mao', u, x: u.x, y: u.y, c, r, T: 0, vi: 2.2, m: 2.2 }); som('portal', 1.4); },
});
Object.assign(PASSO, {
  espada(c) { if (c.e.h > 0 && c.T < .3) { c.x = c.e.x; c.y = c.e.y; } if (c.T >= .3 && !c.hit) { c.hit = 1; area2(c.x, c.y - 6, c.r, q => fere(q, c.d, 'mag', c.u)); fxE({ t: 'onda', x: c.x, y: c.y, r: c.r, c: '#6cf0a0', v: .22 }); som('corte', .7); } },
  arsenal(c, dt) { const u = c.u; c.k -= dt; for (const q of J.un) if (q !== u && dist(q.x, q.y, u.x, u.y) <= u.s.al) { q.tv = Math.max(q.tvT > 0 ? q.tv : 1, 1.5); q.tvT = .1; } if (c.k <= 0) { c.k = .22; const L = J.bi.filter(e => e.h > 0); if (L.length) { const e = L[Math.floor(Math.random() * L.length)]; J.ch.push({ t: 'espada', e, x: e.x, y: e.y, u, d: u.s.d * 1.5, r: u.s.ar, T: 0, vi: .55, m: .55 }); } } },
  revoada(c, dt) { c.k -= dt; if (c.k > 0) return; c.k = .1; const L = J.bi.filter(e => e.h > 0); if (L.length && conta('corvo', c.u) < 45) soltaCorvo(c.u, L[Math.floor(Math.random() * L.length)], Math.random() < .5 ? 20 : 780, rnd(30, 300), c.u.s.d * .9); },
  ato(c, dt) { const e = c.e, u = c.u; if (e.h > 0) { c.x = e.x; c.y = e.y; para(e, .12); } u.sumiu = .1; c.k -= dt; if (c.T > .25 && c.T < 1.5 && c.k <= 0) { c.k = .09; c.n++; if (e.h > 0) fere(e, u.s.d * 1.6, 'fis', u, { bl: 1 }); fxE({ t: 'k', x: c.x + rnd(-10, 10), y: c.y - (e.boss ? 26 : 8) + rnd(-8, 8), a: rnd(-1.5, 1.5), c: '#c4d4ff', v: .22 }); som('corte', 1 + c.n * .05); } if (c.T >= 1.65 && !c.hit) { c.hit = 1; if (e.h > 0) fere(e, u.s.d * 12, 'fis', u, { bl: 1 }); fxE({ t: 'x', x: c.x, y: c.y - 10, r: 46, c: '#c4d4ff', v: .35 }); J.treme = .9; J.flash = .3; som('bum'); } },
  mao(c) { const n = Math.min(5, Math.floor(c.T / .16)); if (n > (c.n || 0)) { c.n = n; som('carta', 1 + n * .12); } if (c.T > 1.15 && !c.hit) { c.hit = 1; fxTx(400, 150, c.r[0], '#ffe45c', 1.6, 34); for (const e of [...J.bi]) if (e.h > 0) { fxE({ t: 'x', x: e.x, y: e.y - 6, r: 18, c: '#ffd86c', v: .3 }); fere(e, c.u.s.d * c.r[1], 'mag', c.u, { bl: 1 }); } J.treme = .8; som('bum'); if (c.r[1] > 13) som('raro'); } },
});
function turma(dt) {  // doença que anda sozinha
  for (const e of [...J.bi]) { const P = e.praga; if (!P) continue; if (!J.un.includes(P.u)) { e.praga = null; continue; } P.t -= dt; P.k -= dt; P.sk -= dt; if (P.k <= 0) { P.k = .4; if (P.u.a[0] > 1) lerdo(e, .25, .5); fere(e, P.d * (e.boss ? .6 : .26), 'mag', P.u, { q: 1, bl: P.u.a[1] > 2 ? 1 : 0 }); if (e.h <= 0) continue; if (Math.random() < .4) fxP(e.x + rnd(-6, 6), e.y - 12, 0, -18, '#b4c83c', .5, 2, 0); } if (P.s > 0 && P.sk <= 0) { P.sk = .35; const q = vizinho(e); if (q) { P.s--; adoece(q, P.u, P.s, P.d * .85); fxE({ t: 'z', x: e.x, y: e.y - 8, x1: q.x, y1: q.y - 8, c: '#b4c83c', v: .15 }); } } if (P.t <= 0) e.praga = null; }
  for (const u of J.un) if (u.id === 'isolda' && u.riv && (u.riv.h <= 0 || u.riv.fora)) { if (!u.a[0]) u.foco = 0; u.riv = null; }
}
function contagia(e) { const P = e.praga; if (!P || !J.un.includes(P.u)) return; if (P.u.a[0] > 2) { fxE({ t: 'n', x: e.x, y: e.y - 6, r: 26, v: .3 }); area2(e.x, e.y - 6, 30, q => { if (q !== e) fere(q, P.d * .7, 'mag', P.u, { q: 1 }); }); } for (let i = 0; i < 2; i++) { const q = vizinho(e, 80); if (q) adoece(q, P.u, Math.max(0, P.s - 1), P.d * .75); } }
