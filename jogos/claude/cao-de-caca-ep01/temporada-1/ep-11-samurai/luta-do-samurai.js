// EP 11 — o jeito de lutar do Samurai. Não é o do 17 nem o do Brayan: ele não soma socos, ele deixa marcas.
// CORTE: até quatro cortes seguidos; cada um deixa uma marca (no máximo cinco). SAQUE: guarda a espada, atravessa o adversário e abre todas as marcas de uma vez.
// GUARDA na hora certa: apara e revida sozinho. PASSO: esquiva comprida que deixa sombra; se for perfeita, o próximo corte sai em dobro. FOCO: Silêncio.
// Contra o Imperador ele bate com o lado que não corta. Nada de sangue: as marcas são riscos de luz.
Object.assign(GOLPES, {
  k1: { f: [['a0', .07], ['a1', .2]], h: [.07, .17], al: 54, d: 11, emp: 60, arc: [-2, 1.1], r: 37 }, k2: { f: [['b0', .06], ['b1', .2]], h: [.06, .16], al: 54, d: 11, emp: 60, arc: [1.5, -1.6], r: 37 },
  k3: { f: [['c0', .07], ['c1', .27]], h: [.08, .24], al: 58, d: 13, emp: 80, arc: [-1.2, 5.1], r: 39 }, k4: { f: [['d0', .15], ['d1', .32]], h: [.16, .27], al: 60, d: 22, emp: 230, cai: 1, arc: [-2.3, .9], r: 44 },
  ks: { f: [['i0', .16], ['i1', .15], ['i2', .24]], h: [.16, .33], al: 30, d: 14, emp: 110, saque: 1, arc: [-.5, .5], r: 30 }, kr: { f: [['pa', .05], ['b1', .24]], h: [.05, .17], al: 66, d: 24, emp: 130, arc: [1.7, -1.9], r: 44 } });
const SEQK = ['k1', 'k2', 'k3', 'k4'], S11 = { r: [], esc: 0 };
const marcado = L => L.ini.find(e => e.hp > 0 && e.marca) || L.ini[0];
function golpeSam(L, g) { const j = L.j, a = perto(L, g === 'ks' ? 300 : 96); j.g = g; muda(j, 'golpe'); j.ac = new Set(); if (a) olha(j, a.x - j.x, a.y - j.y); const f = g === 'ks' ? 0 : a ? cl(ate(a, j) - 28, 0, 34) / .1 : 60; j.imx = j.ux * f; j.imy = j.uy * f; aviso(L, g === 'ks' ? 'guarda11' : 'lamina', { n: SEQK.indexOf(g) }); }
function jogaSam(L, c, dt) {
  const j = L.j; j.saqCd = Math.max(0, (j.saqCd || 0) - dt); j.revida = Math.max(0, (j.revida || 0) - dt); if (!['livre', 'defesa', 'golpe', 'esquiva', 'foco'].includes(j.st)) { j.auto = 0; jogador(L, c, dt); return; }
  j.t += dt; j.inv -= dt; j.seqT -= dt; j.esqCd -= dt; j.piscar = Math.max(0, (j.piscar || 0) - dt); if (L.ch.foco) j.foco = 100; const usa = k => j.buf === k && (j.buf = null, 1), n = hyp(c.dx, c.dy); let mx = 0, my = 0;
  if (j.auto) { const e = j.auto; j.auto = 0; if (e.hp > 0 && ate(e, j) < 90) { golpeSam(L, 'kr'); j.inv = Math.max(j.inv, .3); } }
  if (['livre', 'defesa'].includes(j.st) || (j.st === 'golpe' && j.g !== 'ks' && j.t > GOLPES[j.g].h[0])) {
    if (j.foco >= 100 && perto(L, 400) && usa('foco')) { muda(j, 'foco'); j.foco = 0; j.fk = 0; j.alvo = perto(L, 400); aviso(L, 'silencio', {}); return; }
    if (j.esqCd <= 0 && usa('esq')) { muda(j, 'esquiva'); j.perf = 0; if (n > .3) olha(j, c.dx, c.dy); j.ex = j.ux; j.ey = j.uy; j.esqCd = .46; j.sm = 0; aviso(L, 'passo11', { x: j.x, y: j.y }); }
    else if (j.saqCd <= 0 && usa('chute')) { j.saqCd = .85; golpeSam(L, 'ks'); }
  }
  if (j.st === 'livre' || j.st === 'defesa') {
    if (usa('soco')) { if (j.revida > 0) { j.revida = 0; golpeSam(L, 'kr'); } else { j.seq = j.seqT > 0 ? (j.seq + 1) % 4 : 0; golpeSam(L, SEQK[j.seq]); } }
    else if (c.def) { if (j.st !== 'defesa') muda(j, 'defesa'); const a = perto(L, 170); if (a) olha(j, a.x - j.x, a.y - j.y); else if (n > .4) olha(j, c.dx, c.dy); }
    else { if (j.st === 'defesa') muda(j, 'livre'); if (n > .2) { const k = Math.min(1, n) / n * 128; mx = c.dx * k; my = c.dy * k; olha(j, c.dx, c.dy); } }
  } else if (j.st === 'golpe') {
    const g = GOLPES[j.g], dur = g.f.reduce((a, f) => a + f[1], 0); if (g.saque) {
      if (j.t < g.h[0]) { const a = perto(L, 300); if (a) olha(j, a.x - j.x, a.y - j.y); } else if (j.t < .31) { mx = j.ux * 620; my = j.uy * 620; j.inv = Math.max(j.inv, .1); if (!j.foi) { j.foi = 1; aviso(L, 'saque', { x: j.x, y: j.y, ux: j.ux, uy: j.uy }); } }
      if (j.t >= g.h[0] && j.t <= g.h[1]) for (const e of L.ini) if (!j.ac.has(e) && hyp(e.x - j.x, (e.y - j.y) * 1.2) < g.al) { const m = e.marca || 0, r = fere(L, e, g.d + m * 13, g.emp + m * 26, m >= 3, j.ux, j.uy); if (r) { j.ac.add(e); if (e.st !== 'mov' || e.mv !== 'contra') { aviso(L, 'abre11', { x: e.x, y: e.y, n: m }); e.marca = 0; } } }
    } else {
      if (j.t < .1) { mx = j.imx; my = j.imy; } if (j.t >= g.h[0] && j.t <= g.h[1]) for (const e of L.ini) if (!j.ac.has(e) && e.st !== 'chao') { const d = ate(e, j), p = (e.x - j.x) * j.ux + (e.y - j.y) * j.uy; if (d < g.al && (d < 15 || p > d * .35 || j.g === 'k3') && fere(L, e, g.d, g.emp, g.cai, j.ux, j.uy)) { j.ac.add(e); if (e.st !== 'mov' || e.mv !== 'contra') e.marca = Math.min(5, (e.marca || 0) + (j.g === 'kr' ? 2 : 1)); } }
    }
    if (j.t >= dur) { j.seqT = .34; j.foi = 0; if (g.saque) aviso(L, 'bainha', {}); muda(j, 'livre'); } else if (!g.saque && j.t > g.h[1] + .02 && j.buf === 'soco') { j.buf = null; if (n > .5) olha(j, c.dx, c.dy); if (j.g === 'kr') { j.seq = 0; golpeSam(L, 'k1'); } else { j.seq = (SEQK.indexOf(j.g) + 1) % 4; golpeSam(L, SEQK[j.seq]); } }
  } else if (j.st === 'esquiva') { const v = j.t < .24 ? 330 : 60; mx = j.ex * v; my = j.ey * v; if ((j.sm -= dt) < 0 && j.t < .24) { j.sm = .055; aviso(L, 'sombra11', { x: j.x, y: j.y, dir: j.dir }); } if (j.perf && !j.revOk) { j.revOk = 1; j.revida = .9; } if (j.t > .34) { j.revOk = 0; muda(j, 'livre'); j.inv = Math.max(j.inv, .08); } }
  else if (j.st === 'foco') {  // Silêncio: tudo escurece, riscos de luz, e o golpe só chega quando a espada volta para a bainha
    const e = j.alvo, t = j.t; if (!e || e.hp <= 0) { muda(j, 'livre'); return; } const q = Math.floor((t - .5) / .11); if (t > .5 && q < 7 && q >= (j.fk || 0)) { j.fk = q + 1; aviso(L, 'risco11', { x: e.x, y: e.y, i: q }); }
    if (t > 1.34 && !j.vol) { j.vol = 1; const s = j.x < e.x ? 1 : -1; for (const [a, b] of [[34 * s, 2], [-34 * s, 2], [0, 32], [0, -28]]) if (!bate(L, e.x + a, e.y + b)) { j.x = e.x + a; j.y = e.y + b; olha(j, a || .01, a ? 0 : b); break; } }
    if (t > 1.95) { j.vol = 0; const ux = j.ux, uy = j.uy, m = e.marca || 0; e.marca = 0; e.inv = 0; aviso(L, 'bainha', { forte: 1 }); aviso(L, 'abre11', { x: e.x, y: e.y, n: 5 }); muda(j, 'livre'); j.inv = .7; fere(L, e, 130 + m * 12, 210, 1, -ux, -uy, 1); } return;
  }
  if (j.vx || j.vy) { mx += j.vx; my += j.vy; const k = Math.exp(-7 * dt); j.vx *= k; j.vy *= k; if (hyp(j.vx, j.vy) < 6) j.vx = j.vy = 0; } j.mov = hyp(mx, my); anda(L, j, mx * dt, my * dt);
}
function poseSam(j) {
  if (cena.pS && cena.pS[1] > tempo) return cena.pS[0]; const lut = MODO === 'luta'; if (j.st === 'livre') { if (j.mov > 8) { j.par = 0; return lut ? (j.mov > 62 ? 'z' + correP(j.an).slice(1) : 's' + Math.floor(j.an * 8) % 4) : passoP(j.an, 7); } return lut ? (tempo * 2.2 % 1 < .5 ? 'g0' : 'g1') : 'id' + Math.floor(tempo * 3) % 4; }
  if (j.st === 'golpe') { const g = GOLPES[j.g]; let t = j.t; for (const [p, d] of g.f) { if (t < d) return p === 'c1' ? 'c' + (1 + Math.min(2, Math.floor(t / d * 3.4))) : p; t -= d; } return g.f[g.f.length - 1][0]; }
  if (j.st === 'foco') return j.t < .5 ? 'fo' : j.t < 1.5 ? 'li' : j.t < 1.72 ? 'ga0' : 'ga1'; if (j.st === 'preso') return 'bl'; return { defesa: j.t < .2 ? 'pa' : 'bl', esquiva: j.t < .24 ? 'es0' : 'es1', dor: j.t < .2 ? 'hu' : 'hu2', voa: 'hu', chao: 'ca', caiu: j.z > 0 ? 'hu' : 'ca' }[j.st] || 'id0';
}
// ---- desenho: meia-lua da lâmina, riscos retos e marcas ----
function lua11(g, x, y, r, a0, a1, esp, c, al = 1) { const N = 16; g.globalAlpha = al; g.fillStyle = c; g.beginPath(); for (let i = 0; i <= N; i++) { const a = a0 + (a1 - a0) * i / N; g.lineTo(x + Math.cos(a) * r, y + Math.sin(a) * r * .82); } for (let i = N; i >= 0; i--) { const u = i / N, a = a0 + (a1 - a0) * u, R = r - esp * Math.sin(Math.PI * Math.min(1, u * .85 + .1)) ** .8; g.lineTo(x + Math.cos(a) * R, y + Math.sin(a) * R * .82); } g.fill(); g.globalAlpha = 1; }
function risco11(g, x, y, a, l, e, c, al = 1) { const X = Math.cos(a) * l / 2, Y = Math.sin(a) * l / 2, nx = -Math.sin(a) * e / 2, ny = Math.cos(a) * e / 2; g.globalAlpha = al; g.fillStyle = c; g.beginPath(); g.moveTo(x - X, y - Y); g.lineTo(x + nx, y + ny); g.lineTo(x + X, y + Y); g.lineTo(x - nx, y - ny); g.fill(); g.globalAlpha = 1; }
function golpeSamRisco(g, j, ox) {
  const G = GOLPES[j.g], q = cl((j.t - G.h[0]) / (G.h[1] - G.h[0] + .05), 0, 1), a = Math.atan2(j.uy, j.ux), x = j.x - ox, y = j.y - 17, s = j.dir === 3 ? -1 : 1; if (G.saque) { risco11(g, x - j.ux * 46, y - j.uy * 40, a, 130, 5 * (1 - q), '#ffffff', .9 * (1 - q)); risco11(g, x - j.ux * 46, y - j.uy * 40 + 2, a, 170, 11 * (1 - q), '#9cc4dc', .35 * (1 - q)); return; }
  const [p0, p1] = G.arc, k = suave0(q), i0 = a + s * p0, i1 = a + s * p1, ini = i0 + (i1 - i0) * Math.max(0, k - .75), fim = i0 + (i1 - i0) * Math.min(1, k * 1.25), al = 1 - q * q * .8; lua11(g, x, y, G.r + 5, ini, fim, 17, '#9cc4dc', al * .4); lua11(g, x, y, G.r, ini, fim, 11, '#ffffff', al * .95);
}
const suave0 = x => 1 - (1 - x) ** 3;
function lam11(g, f, x, y, q) { if (f.t < 0) return; const l = f.l * suave0(Math.min(1, q * 3)), e = f.w * (1 - q) ** 1.4; risco11(g, x, y, f.a, l * 1.15, e * 2.4, f.c || '#9cc4dc', .4 * (1 - q)); risco11(g, x, y, f.a, l, e, '#ffffff', 1); }
function acertaSam(v) { const a = Math.atan2(v.uy, v.ux) + rnd(-.9, .9); fx('lam', { x: v.x, y: v.y, z: v.z, a, l: v.forte ? 96 : 62, w: v.forte ? 9 : 6, d: v.forte ? .3 : .2 }); if (v.forte) fx('lam', { x: v.x, y: v.y, z: v.z, a: a + 1.3, l: 74, w: 6, d: .28, t: -.04 }); for (let i = 0; i < (v.forte ? 10 : 5); i++) fx('ponto', { x: v.x, y: v.y, z: v.z, vx: v.ux * rnd(20, 170) + rnd(-60, 60), vy: v.uy * rnd(20, 120), vz: rnd(-10, 120), g: 340, d: rnd(.2, .5), c: i % 3 ? '#dcecf4' : '#ffffff', s: 1 + i % 2 }); fx('num', { x: v.x, y: v.y, z: v.z + 18, d: .6, s: String(v.d), g: v.forte }); som(v.forte ? 'corta11' : 'toca11'); treme(v.forte ? 3.5 : 1.2, .13); }
function avisoSam(v) {
  switch (v.k) { case 'lamina': som('lamina11', [1, 1.12, .94, .8][v.n] || 1.2); break; case 'guarda11': som('bainha11', 1.2); break; case 'bainha': som('bainha11', v.forte ? .8 : 1); break; case 'saque': som('saque11'); treme(2, .1); for (let i = 0; i < 4; i++) fx('rastro', { e: 'sam', p: 'i1', x: v.x + v.ux * i * 26, y: v.y + v.uy * i * 26, dir: L.j.dir, d: .22 + i * .05, cor: '#9cc4dc' }); break;
    case 'sombra11': fx('rastro', { e: 'sam', p: 'es0', x: v.x, y: v.y, dir: v.dir, d: .3, cor: '#9cc4dc' }); break; case 'passo11': som('salto', 1.3); poeira(v.x, v.y, 3); break; case 'silencio': S11.r = []; som('silencio11'); ARTE = { s: 'SILÊNCIO', t: 0, i: 0 }; break;
    case 'risco11': S11.r.push({ x: v.x + rnd(-10, 10), y: v.y - 20 + rnd(-12, 12), a: v.i * 2.4 + rnd(-.25, .25), t: 0 }); som('lamina11', 1.3 + v.i * .05); break;
    case 'abre11': if (v.n > 0) { som('abre11'); brilho = Math.max(brilho, v.n > 3 ? .5 : .25); treme(2 + v.n, .2); for (let i = 0; i < v.n; i++) fx('lam', { x: v.x + rnd(-9, 9), y: v.y, z: 14 + i * 5, a: i * 1.9 + rnd(-.3, .3), l: 88 + v.n * 6, w: 8, d: .34, t: -i * .045 }); if (v.n >= 3) dizer(v.n >= 5 ? 'CINCO MARCAS!' : 'MARCAS ABERTAS!'); } break; }
}
function marcas11(g, ox, dt) {  // por cima de tudo: marcas no adversário e a escuridão do Silêncio
  if (!L || !L.sam) return; for (const e of L.ini) for (let i = 0; i < (e.marca || 0); i++) { const p = .55 + .35 * Math.sin(tempo * 7 + i * 1.3); risco11(g, e.x - ox + [0, -5, 5, -2, 3][i], e.y - e.z - [28, 20, 22, 34, 14][i], [.7, -.8, .5, -.5, 1][i], 22, 3, '#ffffff', p); }
  const f = L.j.st === 'foco'; S11.esc += ((f ? .8 : 0) - S11.esc) * Math.min(1, dt * (f ? 7 : 12)); if (S11.esc > .02) { g.fillStyle = `rgba(4,5,12,${S11.esc})`; g.fillRect(-200, -200, 1400, 1100); if (f) { const j = L.j, e = j.alvo; boneco(g, e.k, e.dir, poseI(e), e.x - ox, e.y - e.z, { al: .5 }); if (j.t < .5 || j.t > 1.34) boneco(g, 'sam', j.dir, poseSam(j), j.x - ox, j.y, {}); } for (const r of S11.r) { r.t += dt; const q = Math.min(1, r.t / .7); risco11(g, r.x - ox, r.y, r.a, 340 * suave0(Math.min(1, r.t * 9)), 6 * (1 - q) + 1, '#ffffff', 1 - q * .6); } }
}
function painelSam(b, dt) { const w = Math.min(320, VW - 356), x = VW - w - 62; for (let i = 0; i < 5; i++) { const on = i < (b.marca || 0); cx.strokeStyle = '#0c0a12'; cx.lineWidth = 6; cx.lineCap = 'round'; const X = x + 8 + i * 15; cx.beginPath(); cx.moveTo(X, 54); cx.lineTo(X + 8, 44); cx.stroke(); cx.strokeStyle = on ? '#ffffff' : '#4a4656'; cx.lineWidth = 3; cx.stroke(); } if (b.marca >= 5 && tempo * 3 % 1 > .3) txt('SAQUE!', x + 90, 50, { t: 17, c: '#dcecf4' }); if (L.j.revida > 0) txt('REVIDE!', VW / 2, 60, { t: 22, a: 'center', c: '#dcecf4' }); }
