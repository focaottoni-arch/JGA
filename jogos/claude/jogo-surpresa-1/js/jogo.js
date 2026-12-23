// A partida: estado J, inimigos, objetos, efeitos e desenho da fase.
let J = null;
const infoFase = id => S.fases[id] || (S.fases[id] = { ok: 0, q: [0, 0, 0], amigo: 0, t: 0, ileso: 0 });
const totalQ = () => FASES.reduce((a, f) => a + (S.fases[f.id] ? S.fases[f.id].q.reduce((x, y) => x + y, 0) : 0), 0);
const maxVida = () => 3 + (S.itens.vida1 ? 1 : 0) + (S.itens.vida2 ? 1 : 0) + (S.fases['3-3'] && S.fases['3-3'].ok ? 1 : 0) + (S.op.calmo ? 2 : 0);

function iniciarFase(def) {
  const N = montar(def);
  J = { def, N, tela: pintarFase(N), t: 0, tf: 0, parts: [], textos: [], cam: { x: 0, y: 0, lx: 0 }, tremor: 0, pausaHit: 0, pegos: new Set(), q: N.nq ? Array(N.nq).fill(0) : [], amigo: 0,
    far: 0, quedas: 0, danos: 0, cp: { ...N.ini }, cpId: -1, fim: 0, corda: 0, balao: null, iris: null, comb: 0, chefe: null, onda: null, quebrados: new Map(), flash: 0 };
  if (def.liquido) J.liq = 1;
  reviver(true);
  Som.musica(def.chefe !== undefined ? 'chefe' : MUNDOS[def.mundo].mus);
}
function reviver(primeira) {
  const p = novoJogador(J.cp.x, J.cp.y); p.hab1 = J.def.mundo >= 1 && J.def.mundo !== 5 || !!(S.fases['1-3'] && S.fases['1-3'].ok); p.hab2 = J.def.mundo >= 2 && J.def.mundo !== 5 || !!(S.fases['2-3'] && S.fases['2-3'].ok);
  if (S.itens.fio) p.alcance = 122;
  J.p = p; p.vida = maxVida(); p.inv = 0; p.an = 0; p.sx = p.sy = 1; p.seg = { ...J.cp }; p.tiro = null; p.morto = 0; J.liqT = 0;
  for (const [k] of J.quebrados) J.N.m[k] = 5; J.quebrados.clear();
  J.ents = J.N.ents.filter(e => !J.pegos.has(e.id)).map(criarEnt); J.tiros = [];
  if (J.def.onda) J.onda = { x: J.cp.x - 190, on: J.cpId >= 0 };
  if (J.def.chefe !== undefined) { J.chefe = criarChefe(J.def.chefe); if (!primeira) { J.chefe.cena = 0; J.chefe.hp -= Math.min(2, J.quedas >> 1); } Som.tensao(0); }
  mirarCam(true);
}

const INIM = { a: 1, A: 1, m: 1, g: 1, k: 1, p: 1 };
function criarEnt(o) {
  const e = { k: o.c, x: o.x, y: o.y, w: 14, h: 14, id: o.id, n: o.n, vx: 0, vy: 0, d: -1, t: ri(rnd(100)), st: 0, x0: o.x, y0: o.y, ev: [], chao: false, desce: 0 };
  if (e.k === 'a') { e.y += 4; e.h = 12; e.vx = -.45; } if (e.k === 'A') { e.y += 2; e.casco = 1; e.vx = -.4; } if (e.k === 'm') { e.h = 11; e.w = 16; }
  if (e.k === 'g') { e.w = 10; e.h = 24; e.x += 3; e.y -= 8; } if (e.k === 'k') { e.h = 13; } if (e.k === 'p') { e.w = 12; e.h = 18; e.x += 2; e.y -= 2; }
  if (e.k === 'i') { e.w = 8; e.h = 15; e.x += 4; } if (e.k === 'F') { e.w = 28; e.h = 30; e.x -= 6; e.y -= 14; } if (e.k === 'E') { e.w = 26; e.h = 20; e.x -= 4; e.y -= 4; }
  if (e.k === 'j') e.t = (o.x / 16 * 23) % 150; return e;
}

// ---------- efeitos ----------
function part(x, y, n, c, { v = 1.6, g: gr = .08, t = 26, s = 2, up = 0, esp = 0 } = {}) {
  if (J.parts.length > 260) return;
  for (let i = 0; i < n; i++) { const a = rnd(PI2), q = rnd(.3, 1) * v; J.parts.push({ x: x + rnd(-esp, esp), y: y + rnd(-esp, esp), vx: Math.cos(a) * q, vy: Math.sin(a) * q - up, g: gr, t: rnd(.5, 1) * t, m: t, c: Array.isArray(c) ? c[rnd(c.length) | 0] : c, s }); }
}
const poeira = (x, y, n = 4) => part(x, y, n, ['#fff6e6', '#ffe0b8'], { v: .8, g: -.01, t: 18, s: 2 });
function tremer(a, parar = 0) { J.tremor = Math.min(1, J.tremor + a); J.pausaHit = Math.max(J.pausaHit, parar); }
const flutua = (x, y, s, c = '#fff') => J.textos.push({ x, y, s, c, t: 50 });

function ferir(dirX, forca) {
  const p = J.p; if (p.inv > 0 || p.morto || J.fim) return false;
  p.vida--; J.danos++; p.inv = 84; p.g = -1; p.td = 0; p.trava = 14; p.vx = dirX * 2.3; p.vy = -3.2; p.pulando = false;
  som('dano'); tremer(.45, 5); part(p.x + 5, p.y + 6, 10, R.pao, { v: 2 }); if (S.op.flash) J.flash = 5;
  if (p.vida <= 0) morrer(); return true;
}
function morrer() { const p = J.p; if (p.morto || J.fim) return; p.morto = 1; J.quedas++; p.vx = 0; p.vy = -4.6; som('morte'); tremer(.7, 8); part(p.x + 5, p.y + 6, 22, R.pao, { v: 2.6, up: 1 }); }
function cair() { // buraco: perde um coração e volta para o último chão firme
  const p = J.p; if (p.morto || J.fim) return; if (J.onda) { p.vida = 0; return morrer(); }
  p.inv = 0; if (!S.op.calmo) p.vida--; J.danos++; som('dano'); part(p.x + 5, Math.min(p.y, J.N.h * T - 26), 14, J.liq ? ['#ffb03c', '#ff7a3c'] : R.pao, { v: 2, up: 2 });
  if (p.vida <= 0) return morrer();
  p.volta = 1; p.x = -999; transicao(() => { p.volta = 0; Object.assign(p, { x: p.seg.x, y: p.seg.y, vx: 0, vy: 0, g: -1, td: 0, inv: 90, plat: -1 }); mirarCam(true); });
}
function matar(e, dx = 0) {
  e.morto = 1; J.pegos.has(e.id); J.comb++; som('pisa', 1 + Math.min(J.comb, 8) * .08); tremer(.18, 3);
  part(e.x + e.w / 2, e.y + e.h / 2, 10, { a: R.formiga, A: R.formiga, m: R.preto, g: R.metal, k: R.azul, p: R.verm }[e.k], { v: 2, up: 1 });
  const n = 1; for (let i = 0; i < n + (J.comb > 2 ? 1 : 0); i++) ganharFarelo(1, e.x + e.w / 2, e.y);
  if (J.comb > 1) flutua(e.x + e.w / 2, e.y - 6, 'x' + J.comb + '!', '#ffe768');
  J.parts.push({ x: e.x + e.w / 2, y: e.y + e.h, vx: dx || rnd(-1, 1), vy: -3, g: .2, t: 40, m: 40, sp: SP[e.k][0], giro: 1 });
}
function ganharFarelo(n, x, y) { J.far += n; S.farelos += n; J.pulsaF = 8; part(x, y, 3, ['#ffe768', '#fff'], { v: 1, t: 14, s: 1 }); som('farelo', 1 + Math.min(12, J.seqF = (J.tf - (J.ultF || -99) < 40 ? (J.seqF || 0) + 1 : 0)) * .045); J.ultF = J.tf; }

// ---------- passo ----------
function passoFase() {
  J.t++;
  if (J.tremor > 0) J.tremor = Math.max(0, J.tremor - .024); if (J.flash) J.flash--; if (J.pulsaF) J.pulsaF--;
  if (J.pausaHit > 0) { J.pausaHit--; if (I.ap.pulo) J.guarda = 1; return; }
  const p = J.p, N = J.N; passoParts();
  if (p.volta) return;
  if (p.morto) { p.morto++; p.vy += .25; p.y += p.vy; p.an++; if (p.morto === 46) transicao(() => { reviver(); }); return; }
  if (J.fim) { fimFase(); return; }
  J.tf++;
  const cen = J.chefe && J.chefe.cena;
  const ent = { x: cen ? 0 : (I.seg.dir ? 1 : 0) - (I.seg.esq ? 1 : 0), baixo: I.seg.baixo, pulo: !cen && I.seg.pulo, pP: !cen && (I.ap.pulo || J.guarda), fio: !cen && I.seg.fio, fP: !cen && I.ap.fio, dP: !cen && I.ap.dash }; J.guarda = 0;
  passo(p, N, ent, J.tf);
  for (const e of p.ev) evento(e);
  p.an++; p.sx += (1 - p.sx) * .2; p.sy += (1 - p.sy) * .2; if (p.inv > 0) p.inv--;
  if (p.chao) { J.comb = 0; if (Math.abs(p.vx) > 1.6 && J.tf % 14 === 0) poeira(p.x + 5 - p.d * 5, p.y + 11, 1); }
  if (p.td > 0) J.parts.push({ x: p.x + 5, y: p.y + 13, vx: 0, vy: 0, g: 0, t: 10, m: 10, sp: SP.rola[0], fan: 1 });
  J.corda += ((p.g >= 0 ? 1 : 0) - J.corda) * .35;
  const per = perigo(p, N);
  if (per === 2) { cair(); if (p.volta || p.morto) return; } else if (per === 1) { if (ferir(p.vx > 0 ? -1 : 1)) p.vy = -4; }
  if (p.chao && p.plat < 0 && J.tf % 8 === 0) { // memoriza chão firme e sem perigo
    const y = Math.floor((p.y + 14) / T), a = Math.floor(p.x / T), b = Math.floor((p.x + 9) / T);
    if ([a - 1, a, b, b + 1].every(i => tile(N, i, y) === 1 && tile(N, i, y - 1) !== 3)) p.seg = { x: p.x, y: p.y };
  }
  if (p.chao) for (const i of [Math.floor(p.x / T), Math.floor((p.x + 9.9) / T)]) { const j = Math.floor((p.y + 14) / T), k = j * N.w + i; if (tile(N, i, j) === 5 && !J.quebrados.has(k)) { J.quebrados.set(k, 0); som('pouso', 1.8); } }
  for (const [k, t] of J.quebrados) {
    const X = k % N.w * T, Y = (k / N.w | 0) * T;
    if (t === 24) { N.m[k] = 0; som('quebra'); part(X + 8, Y + 8, 8, ['#e8a95a', '#ffe0a0', '#a9653a'], { v: 1.5 }); }
    if (t > 170 && !(p.x + 10 > X - 2 && p.x < X + 18 && p.y + 12 > Y - 2 && p.y < Y + 18)) { N.m[k] = 5; J.quebrados.delete(k); poeira(X + 8, Y + 8, 3); } else J.quebrados.set(k, t + 1);
  }
  passoTiro(); for (const e of J.ents) if (!e.morto) passoEnt(e); J.ents = J.ents.filter(e => !e.morto); passoProj();
  if (J.chefe) passoChefe(J.chefe);
  if (J.onda) passoOnda();
  for (const m of N.molas) if (m.t > 0) m.t--;
  for (const t of J.textos) { t.t--; t.y -= .35; } J.textos = J.textos.filter(t => t.t > 0);
  mirarCam();
}
function evento(e) {
  const p = J.p, sq = (a, b) => { p.sx = a; p.sy = b; }, x = p.x + 5, y = p.y + 12;
  if (e === 'pulo') { som(e); sq(.75, 1.3); poeira(x, y); } else if (e === 'pulo2') { som(e); sq(.8, 1.25); part(x, y, 8, ['#fff', '#ffe768'], { v: 1.3, t: 16 }); }
  else if (e === 'pouso') { sq(1.2, .82); som(e); poeira(x, y, 2); } else if (e === 'pousoForte') { sq(1.4, .65); som(e); poeira(x, y, 7); }
  else if (e === 'gancho') { som(e); const h = J.N.ganchos[p.g]; if (h) part(h.x, h.y, 7, R.queijo, { v: 1.5, t: 16 }); sq(.85, 1.15); } else if (e === 'solta') { som(e); sq(1.15, .9); }
  else if (e === 'fio') { if (!p.tiro) { som(e); p.tiro = { t: 0, d: p.d, x, y: p.y + 6, l: 0 }; } } else if (e === 'dash') { som(e); sq(1.3, .8); poeira(x, y - 3, 6); } else if (e === 'mola') { som(e); sq(.65, 1.45); }
}
const toca2 = (a, b, m = 0) => a.x + a.w > b.x + m && a.x < b.x + b.w - m && a.y + a.h > b.y + m && a.y < b.y + b.h - m;

function passoTiro() { // queijada curta quando não há gancho
  const p = J.p, q = p.tiro; if (!q) return; q.t++; q.l = q.t < 8 ? q.t * 8.5 : 68 - (q.t - 8) * 9; q.d = p.d; q.x = p.x + 5; q.y = p.y + 6; if (q.l <= 0) { p.tiro = null; return; }
  const X = q.x + q.d * q.l, cx = { x: Math.min(q.x, X), y: q.y - 5, w: Math.abs(X - q.x), h: 11 };
  if (q.t < 8 && solido(tile(J.N, Math.floor(X / T), Math.floor(q.y / T)))) q.t = 16 - q.t;
  for (const e of J.ents) if (!e.morto && toca2(cx, e)) {
    if (INIM[e.k] && !(e.pego === q)) { e.pego = q; if (e.casco) { e.casco = 0; som('tink'); J.parts.push({ x: e.x + 7, y: e.y, vx: -q.d * 1.5, vy: -4, g: .22, t: 60, m: 60, casco: 1 }); part(e.x + 7, e.y, 6, R.metal); } else { e.st = 170; som('gancho', .7); } part(e.x + 7, e.y + 6, 7, R.queijo, { v: 1.4 }); if (q.t < 8) q.t = 8; }
    else if (e.k === 'o' || e.k === 'Q') pegar(e);
  }
  for (const f of J.tiros) if (toca2(cx, f)) { f.morto = 1; part(f.x + 4, f.y + 4, 6, R.queijo); som('tink', .8); }
}
function pegar(e) {
  if (e.morto) return; e.morto = 1; J.pegos.add(e.id);
  if (e.k === 'o') ganharFarelo(1, e.x + 8, e.y + 8);
  else { J.q[e.n] = 1; som('queijinho'); part(e.x + 8, e.y + 8, 24, ['#ffe768', '#fffbd6', '#ffc22e'], { v: 2.4, t: 36 }); J.pausaHit = 5; flutua(e.x + 8, e.y - 4, 'Queijinho!', '#ffe768'); }
}

function passoEnt(e) {
  const p = J.p, N = J.N; e.t++;
  const longe = Math.abs(e.x - p.x) > 260;
  if (e.k === 'o') { const dx = p.x + 5 - e.x - 8, dy = p.y + 6 - e.y - 8, d = Math.hypot(dx, dy); if (S.itens.ima && d < 54) { e.x += dx / d * 3.4; e.y += dy / d * 3.4; } if (d < 14) pegar(e); return; }
  if (e.k === 'Q') { if (toca2(p, e, -2)) pegar(e); return; }
  if (e.k === 's') { if (Math.abs(p.x + 5 - e.x - 8) < 26 && Math.abs(p.y - e.y) < 30) J.balao = { s: dica(J.def.placas[e.n] || ''), t: J.t }; return; }
  if (e.k === 't') return;
  if (e.k === 'c') { if (!e.on && J.cpId === e.id) e.on = 1; if (J.cpId !== e.id && toca2(p, e, -3)) { J.cpId = e.id; J.cp = { x: e.x + 3, y: e.y + 4 }; for (const o of J.ents) if (o.k === 'c') o.on = 0; e.on = 1; e.bal = 40; som('sineta'); part(e.x + 8, e.y + 6, 14, ['#ffe768', '#fff'], { v: 1.8 }); if (p.vida < maxVida()) { p.vida++; flutua(e.x + 8, e.y - 6, '+1 ♥', '#ff9a8a'); } else flutua(e.x + 8, e.y - 6, 'Plim!', '#ffe768'); if (J.onda) J.onda.x = Math.max(J.onda.x, e.x - 260); } if (e.bal) e.bal--; return; }
  if (e.k === 'F') { if (toca2(p, e)) { e.morto = 1; J.pegos.add(e.id); J.amigo = 1; som('amigo'); tremer(.35, 8); part(e.x + 14, e.y + 14, 30, ['#d9f6ff', '#fff', '#ffe768'], { v: 2.8, t: 44 }); J.parts.push({ x: e.x + 14, y: e.y + 30, vx: 0, vy: -4, g: .16, t: 130, m: 130, sp: SP.amigos[J.def.amigo], chao: e.y + 30 }); flutua(e.x + 14, e.y - 8, AMIGOS[J.def.amigo].nome + ' está livre!', '#fff'); p.vida = maxVida(); } return; }
  if (e.k === 'E') { if (toca2(p, e, 2)) { J.fim = 1; e.usada = 1; p.g = -1; p.vx = 0; Som.musica(null); som('vitoria'); part(e.x + 13, e.y, 26, ['#ffe768', '#fff', '#ff9a8a', '#8fd6f5'], { v: 2.6, up: 1.5, t: 60 }); J.saida = e; } return; }
  if (e.k === 'i') {
    if (e.f === undefined) { if (Math.abs(p.x + 5 - e.x - 4) < 26 && p.y > e.y) { e.f = 1; som('gelo'); } }
    else if (e.f > 0 && e.f < 22) e.f++; else if (e.f >= 22) { e.vy = Math.min(5, e.vy + .25); e.y += e.vy; if (toca2(p, e)) ferir(p.x > e.x ? 1 : -1); if (solido(tile(N, Math.floor((e.x + 4) / T), Math.floor((e.y + 14) / T))) || e.y > N.h * T) { part(e.x + 4, e.y + 12, 8, ['#fff', '#93d4f2'], { v: 1.6 }); if (!longe) som('gelo', .7); e.y = e.y0; e.vy = 0; e.f = -110; } }
    else if (e.f < 0 && ++e.f === 0) e.f = undefined; return;
  }
  if (e.k === 'j') { const c = e.t % 150; if (c === 96 && !longe) som('fogo'); if (c > 96 && toca2(p, { x: e.x + 3, y: e.y - 34, w: 10, h: 50 })) ferir(p.x + 5 > e.x + 8 ? 1 : -1); return; }
  // ---- inimigos ----
  if (longe) return;
  if (e.st > 0) { e.st--; if (e.k !== 'm') { e.vy = Math.min(5, e.vy + .3); mover(e, N, 0, e.vy); } else mover(e, N, 0, 1.2); }
  else if (e.k === 'a' || e.k === 'A') { e.vy = Math.min(5, e.vy + .3); mover(e, N, e.vx, e.vy); const b = e.vx > 0 ? e.x + e.w + 1 : e.x - 1, c = tile(N, Math.floor(b / T), Math.floor((e.y + e.h + 3) / T)), f = tile(N, Math.floor(b / T), Math.floor((e.y + 8) / T)); if (e.parede || (e.chao && (!(solido(c) || c === 2) || f === 3))) e.vx *= -1; e.d = Math.sign(e.vx); }
  else if (e.k === 'm') { e.x = e.x0 + Math.sin(e.t * .025) * 34; e.y = e.y0 + Math.sin(e.t * .07) * 12; e.d = Math.cos(e.t * .025) > 0 ? 1 : -1; }
  else if (e.k === 'g') { e.d = p.x > e.x ? 1 : -1; e.vy = Math.min(5, e.vy + .24); mover(e, N, 0, e.vy); if (e.chao && e.t % 95 > 78) { e.vy = -5; e.t = 0; som('tink', .6); } }
  else if (e.k === 'k') { e.vy = Math.min(5, e.vy + .3); const ve = Math.abs(p.x - e.x) < 96 && Math.abs(p.y - e.y) < 26; if (ve && Math.abs(e.vx) < .3 && e.t > 60) { e.d = p.x > e.x ? 1 : -1; e.vx = e.d * 2.6; e.t = 0; som('gelo', 1.3); } e.vx *= .978; const b = e.vx > 0 ? e.x + e.w + 2 : e.x - 2; const c = tile(N, Math.floor(b / T), Math.floor((e.y + e.h + 3) / T)); if (e.chao && !solido(c)) e.vx *= -.6; mover(e, N, e.vx, e.vy); if (e.parede) e.vx *= -.6; }
  else if (e.k === 'p') { e.d = p.x > e.x ? 1 : -1; if (e.t % 110 === 0 && Math.abs(p.x - e.x) < 170) { J.tiros.push({ k: 'fogo', x: e.x + 2, y: e.y + 4, w: 8, h: 8, vx: lim((p.x - e.x) / 46, -2.4, 2.4), vy: -3.4, g: .14 }); som('tiro'); e.bo = 14; } if (e.bo) e.bo--; }
  if (perigoso(e)) return;
}
function perigoso(e) { // contato jogador x inimigo
  const p = J.p; if (!toca2(p, e, 1)) return;
  if (p.td > 0) { if (e.casco) { e.casco = 0; som('tink'); p.td = 0; p.vx = -p.d * 2; p.vy = -2; e.vx = p.d * .4; return; } matar(e, p.d * 2.4); p.pd = 1; return; }
  if (p.vy > 0 && p.y + p.h - p.vy <= e.y + 7) {
    p.vy = I.seg.pulo ? -5.4 : -3.6; p.pulando = I.seg.pulo; p.pd = 1; p.ar = p.hab2 ? 1 : 0; p.sx = 1.3; p.sy = .75; p.y = e.y - p.h;
    if (e.casco) { som('tink'); part(e.x + 7, e.y, 5, R.metal); flutua(e.x + 7, e.y - 6, 'Tim!'); } else matar(e); return;
  }
  if (e.st > 0) return; ferir(p.x + 5 > e.x + e.w / 2 ? 1 : -1);
}
function passoProj() {
  const p = J.p;
  for (const f of J.tiros) {
    f.t = (f.t || 0) + 1; f.vy += f.g || 0; f.x += f.vx; f.y += f.vy;
    if (toca2(p, f, 1)) { if (p.td > 0) { f.morto = 1; part(f.x, f.y, 6, '#fff'); } else if (ferir(p.x > f.x ? 1 : -1)) f.morto = 1; }
    if (!f.passa && solido(tile(J.N, Math.floor((f.x + f.w / 2) / T), Math.floor((f.y + f.h - 1) / T))) && f.t > 4) { f.morto = 1; if (f.aoCair) f.aoCair(f); part(f.x + f.w / 2, f.y + f.h, 5, { fogo: '#ffa53c', neve: '#fff', feijao: '#7f4632', acido: '#8bd450', torrada: '#f0b860', ovo: '#fff' }[f.k] || '#fff', { v: 1.3 }); }
    if (f.y > J.N.h * T + 40 || f.t > 500) f.morto = 1;
  }
  J.tiros = J.tiros.filter(f => !f.morto);
}
function passoOnda() { const o = J.onda, p = J.p; if (!o.on) { if (p.x > 210) { o.on = 1; som('apito'); tremer(.5); Som.tensao(1); } return; } o.x = Math.max(o.x + 1.45, p.x - 215); if (J.t % 5 === 0) J.tremor = Math.max(J.tremor, lim(.34 - (p.x - o.x) / 700, 0, .3)); if (p.x + 5 < o.x) { p.vida = 0; morrer(); } }
function passoParts() {
  for (const q of J.parts) { q.t--; q.vy += q.g; q.x += q.vx; q.y += q.vy; if (q.chao && q.y > q.chao) { q.y = q.chao; q.vy = q.t > 30 ? -2.4 : 0; } } J.parts = J.parts.filter(q => q.t > 0);
  if (J.t % 9 === 0 && J.parts.length < 160) { const w = J.def.mundo, x = J.cam.x + rnd(W), c = J.cam; const c2 = MUNDOS[w].p; const c1 = c2[rnd(c2.length) | 0];
    if (w === 1) J.parts.push({ x, y: c.y - 4, vx: rnd(-.4, .1), vy: rnd(.4, .9), g: 0, t: 220, m: 220, c: c1, s: rnd() > .7 ? 2 : 1 }); else if (w === 2) J.parts.push({ x, y: c.y + H + 2, vx: rnd(-.3, .3), vy: rnd(-1.2, -.5), g: 0, t: 170, m: 170, c: c1, s: rnd() > .7 ? 2 : 1 }); else J.parts.push({ x, y: c.y + rnd(H), vx: rnd(-.2, .2), vy: rnd(-.25, .05), g: 0, t: 120, m: 120, c: c1, s: 1 }); }
}
function mirarCam(ja) {
  const p = J.p, N = J.N, c = J.cam, lx = p.d * 26 + lim(p.vx * 9, -30, 30); c.lx = ja ? p.d * 20 : c.lx + (lx - c.lx) * .045;
  const tx = lim(p.x + 5 + c.lx - W / 2, 0, Math.max(0, N.w * T - W)); let ty = p.y - H * .56; if (!ja && !p.chao && p.g < 0 && Math.abs(ty - c.y) < 34) ty = c.y;
  ty = lim(ty, 0, N.h * T - H + (J.def.chefe !== undefined ? -8 : 0)); if (ja) { c.x = tx; c.y = ty; } else { c.x += (tx - c.x) * .13; c.y += (ty - c.y) * .1; }
  if (J.chefe) c.x = (N.w * T - W) / 2;
}
function fimFase() {
  const p = J.p; J.fim++; p.an++;
  if (J.saida) { const X = J.saida.x + 8, Y = J.saida.y - 2; if (J.fim < 26) { const k = J.fim / 26; p.x += (X - p.x) * .2; p.y = p.y + (Y - 40 * Math.sin(k * Math.PI) - p.y) * .3; } else if (J.fim === 26) { som('mola', .6); part(X + 5, Y, 16, ['#6d4030', '#9a6a4c'], { v: 1.8, up: 2 }); p.dentro = 1; } }
  if (J.fim === 96) concluir();
}
function concluir() {
  const f = infoFase(J.def.id), novo = !f.ok; const r = { novo, t: J.tf, q: J.q.slice(), antes: f.q.slice(), far: J.far, ileso: J.danos === 0 && J.quedas === 0, amigo: J.amigo && !f.amigo, rec: !f.t || J.tf < f.t };
  f.ok = 1; J.q.forEach((v, i) => { if (v) f.q[i] = 1; }); if (J.amigo) f.amigo = 1; if (r.rec) f.t = J.tf; if (r.ileso) f.ileso = 1;
  salvar(); abrirResultado(r);
}

// ---------- desenho ----------
let _esc = null;
function desFase() {
  const { cam, p, N, def } = J, w = def.mundo, tr = J.tremor * J.tremor * S.op.tremor, ox = ri(Math.sin(J.t * .85) * 9 * tr), oy = ri(Math.sin(J.t * 1.15) * 6 * tr), cx = ri(cam.x) + ox, cy = ri(cam.y) + oy;
  desFundo(w, cam.x + ox, cam.y - (N.h * T - H));
  g.save(); g.translate(-cx, -cy); const ver = (x, m = 40) => x > cx - m && x < cx + W + m;
  // plataformas, ganchos, placas atrás do chão
  for (const h of N.ganchos) if (ver(h.x)) { const a = p.g < 0 && N.ganchos[alvo(p, N)] === h; ret(h.x - 1, h.y - 40, 2, 32, w === 3 ? '#8a6a70' : '#8a5a5a'); des(SP.G[a || N.ganchos[p.g] === h ? 1 : 0], h.x, h.y + 8 + (a ? Math.sin(J.t * .2) : 0)); if (a) { const r = 11 + Math.sin(J.t * .2) * 1.5; for (let i = 0; i < 4; i++) { const q = i * Math.PI / 2 + J.t * .05; ret(h.x + Math.cos(q) * r - 1, h.y + Math.sin(q) * r - 1, 2, 2, '#fff'); } } }
  g.drawImage(J.tela, cx, 0, W, N.h * T, cx, 0, W, N.h * T);
  for (let i = Math.max(0, Math.floor(cx / T)); i <= Math.min(N.w - 1, Math.floor((cx + W) / T)); i++) for (let j = 0; j < N.h; j++) if (N.m[j * N.w + i] === 5) { const q = J.quebrados.get(j * N.w + i); g.drawImage(SP.x.c, i * T + (q ? ri(Math.sin(J.t * 1.6)) : 0), j * T + (q ? 1 : 0)); }
  for (const a of N.plats) { const b = posPlat(a, J.tf); if (ver(b.x)) des(SP.plat, b.x + 16, b.y + 10); }
  for (const m of N.molas) if (ver(m.x)) des(SP.mola[m.t > 9 ? 1 : 0], m.x + 8, m.y + 17, { sy: m.t && m.t < 10 ? 1.15 : 1 });
  if (J.chefe) desChefe(J.chefe, 0);
  for (const e of J.ents) if (ver(e.x)) desEnt(e);
  if (J.chefe) desChefe(J.chefe, 1);
  for (const f of J.tiros) { const s = { fogo: SP.fogo[(J.t >> 3) & 1], neve: SP.neve, feijao: SP.feijao, acido: SP.acido, torrada: SP.torrada, ovo: SP.ovo }[f.k]; if (s) des(s, f.x + f.w / 2, f.y + f.h + 2); }
  desHeroi(); for (const q of J.parts) if (ver(q.x)) { if (q.sp) des(q.sp, q.x, q.y, { al: q.fan ? q.t / q.m * .45 : 1, sy: q.giro ? -1 * -.6 : 1, v: q.fan && p.d < 0 }); else if (q.casco) { ret(q.x - 5, q.y - 3, 10, 5, TINTA); ret(q.x - 4, q.y - 2, 8, 3, '#cfd8e3'); } else { const k = q.t < q.m * .35 ? Math.max(1, q.s - 1) : q.s; ret(q.x, q.y, k, k, q.c); } }
  if (J.liq) { const Y = N.h * T - 26; for (let x = Math.floor(cx / 4) * 4; x < cx + W; x += 4) { const i = Math.floor(x / T); if (tile(N, i, N.h - 1) !== 6) continue; const h = Math.sin(x * .06 + J.t * .06) * 2 + Math.sin(x * .023 - J.t * .04) * 2, c = w === 4 ? ['#fff0b8', '#a55a3c', '#7a3d36'] : ['#fff2a0', '#ff9a34', '#e2502c']; ret(x, Y + h, 4, 40, c[1]); ret(x, Y + h, 4, 2, c[0]); ret(x, Y + h + 11, 4, 30, c[2]); if ((x * 7 + (J.t >> 4) * 4) % 92 === 0) ret(x, Y + h + 6, 3, 2, c[0]); } }
  if (J.onda && J.onda.on) { for (let y = Math.floor(cy / 4) * 4; y < cy + H; y += 4) { const X = J.onda.x + Math.sin(y * .07 + J.t * .13) * 7 + Math.sin(y * .19 - J.t * .2) * 3; ret(cx - 4, y, X - cx + 4, 4, '#fff8ec'); ret(X - 8, y, 8, 4, '#f0dccb'); ret(X - 2, y, 3, 4, '#d9b8ac'); } for (let i = 0; i < 12; i++) { const y = cy + i * 17 + Math.sin(J.t * .1 + i) * 5, r = 6 + i * 7 % 6, X = J.onda.x + Math.sin(J.t * .08 + i * 2) * 5; if (X < cx - 20) break; for (const [q, c] of [[r + 1, '#d9b8ac'], [r, '#fff8ec']]) for (let a = -q; a <= q; a += 2) { const l = Math.sqrt(q * q - a * a); ret(X - l, y + a, l * 2, 2, c); } } }
  for (const t of J.textos) txt(t.s, t.x, t.y, t.c, { al: .5, o: TINTA });
  g.restore();
  if (w === 3) escuridao(cx, cy);
  if (J.flash) { g.globalAlpha = .22; ret(0, 0, W, H, '#ff5a5a'); g.globalAlpha = 1; }
  if (J.balao && J.t - J.balao.t < 3) { const l = quebrar(J.balao.s, 230), a = Math.max(...l.map(larguraTxt)) + 18, h = l.length * 11 + 11; painel((W - a) / 2, 26, a, h); l.forEach((s, i) => txt(s, W / 2, 33 + i * 11, TINTA, { al: .5 })); }
  desHud();
}
function escuridao(cx, cy) {
  _esc = _esc || novaTela(W, H); const x = _esc.getContext('2d'); x.globalCompositeOperation = 'source-over'; x.clearRect(0, 0, W, H); x.fillStyle = 'rgba(16,8,34,.86)'; x.fillRect(0, 0, W, H); x.globalCompositeOperation = 'destination-out';
  const luz = (X, Y, r) => { X = ri(X - cx); Y = ri(Y - cy); if (X < -r || X > W + r) return; for (const [k, a] of [[1, .4], [.8, .5], [.6, 1]]) { x.fillStyle = `rgba(0,0,0,${a})`; const R1 = r * k; for (let y = -R1; y < R1; y += 2) { const l = ri(Math.sqrt(R1 * R1 - y * y) / 2) * 2; x.fillRect(X - l, Y + y, l * 2, 2); } } };
  const f = Math.sin(J.t * .06) * 2, p = J.p; luz(p.x + 5, p.y + 4, (J.chefe ? 150 : 74) + f);
  for (const e of J.ents) { if (e.k === 't') luz(e.x + 8, e.y + 8, 54 + f); else if (e.k === 'c') luz(e.x + 8, e.y + 8, e.on ? 50 : 26); else if (e.k === 'E') luz(e.x + 13, e.y + 8, 56); else if (e.k === 'Q') luz(e.x + 8, e.y + 8, 24); else if (e.k === 'F') luz(e.x + 14, e.y + 16, 36); else if (e.k === 'o') luz(e.x + 8, e.y + 8, 7); }
  for (const h of J.N.ganchos) luz(h.x, h.y, 20); if (J.chefe) luz(J.chefe.x + J.chefe.w / 2, J.chefe.y + J.chefe.h / 2, 80); for (const t of J.tiros) luz(t.x + 4, t.y + 4, 20); g.drawImage(_esc, 0, 0);
}
function desEnt(e) {
  const t = J.t, X = e.x + e.w / 2, Y = e.y + e.h, v = e.d < 0, f = (e.t >> 3) & 1;
  switch (e.k) {
    case 'o': des(SP.o[(t + e.x >> 3) & 3], e.x + 8, e.y + 13 + Math.sin((t + e.x) * .07)); break;
    case 'Q': des(infoFase(J.def.id).q[e.n] ? SP.Qf : SP.Q, e.x + 8, e.y + 17 + Math.sin(t * .06) * 2); if (t % 34 === 0) part(e.x + 8, e.y + 6, 1, '#fff', { v: .6, g: 0, t: 24, s: 2, esp: 8 }); break;
    case 's': des(SP.s, e.x + 8, e.y + 17); break; case 't': des(SP.t, e.x + 8, e.y + 17); break;
    case 'c': { const b = e.bal ? Math.sin(e.bal * .8) * e.bal * .06 : 0; des(SP.c[e.on ? 1 : 0], e.x + 8 + b, e.y + 17); break; }
    case 'F': des(SP.amigos[J.def.amigo], X, Y - 1 - Math.abs(Math.sin(t * .1)) * 2); des(SP.pote, X, Y + 1); if ((t >> 5) & 1) txt('!', X - 1, e.y - 12, '#fff', { o: TINTA }); break;
    case 'E': des(SP.E, X, Y + 1); for (let i = 0; i < 3; i++) { const q = (t + i * 26) % 78; g.globalAlpha = 1 - q / 78; ret(X - 9 + i * 7 + Math.sin(q * .12) * 2, e.y - 8 - q * .3, 2, 4, '#fff'); g.globalAlpha = 1; } if (!J.fim) { const s = Math.sin(t * .1) * 2; ret(X - 5, e.y - 30 + s, 7, 3, TINTA); txt('>', X - 3, e.y - 32 + s, '#ffe768', { o: TINTA, al: .3 }); } break;
    case 'i': if (e.f < 0) des(SP.i, X, Y + 2, { al: lim(1 + e.f / 110, 0, 1) * .6 }); else des(SP.i, X + (e.f > 0 && e.f < 22 ? Math.sin(t * 1.8) : 0), Y + 2); break;
    case 'j': { const c = e.t % 150, x = e.x + 8, y = e.y + 16; ret(x - 7, y - 4, 14, 4, TINTA); ret(x - 6, y - 3, 12, 2, '#8f8aa8'); if (c > 66 && c <= 96) for (let i = 0; i < 3; i++) ret(x - 5 + i * 4, y - 6 - (t + i * 3) % 6, 2, 3, '#ffc22e'); if (c > 96) { const h = c < 102 ? (c - 96) * 8 : c > 144 ? (150 - c) * 8 : 46 + Math.sin(t * .9) * 3; for (let i = 0; i < h; i += 3) { const l = (10 - i * .1 + Math.sin(i * .5 - t * .7) * 2.5) / 2; ret(x - l - 1, y - 5 - i, l * 2 + 2, 3, '#e2403a'); ret(x - l + 1, y - 5 - i, l * 2 - 2, 3, '#ffa53c'); ret(x - l / 2, y - 5 - i, l, 3, '#fff2a0'); } } break; }
    default: {
      const q = e.st > 0 && e.st < 50 ? Math.sin(t * 1.5) : 0, ar = e.k === 'g' && !e.chao;
      if (e.k === 'A') des(e.casco ? SP.A[f] : SP.a[f], X, Y + 2, { v }); else if (e.k === 'p') des(SP.p[e.bo ? 1 : 0], X, Y + 2, { v, sy: e.t % 110 > 90 ? .88 : 1, sx: e.t % 110 > 90 ? 1.12 : 1 }); else if (e.k === 'g') des(SP.g[e.chao && e.t % 95 > 62 ? 1 : 0], X, Y + 2, { v }); else if (e.k === 'k') des(SP.k[Math.abs(e.vx) > .5 ? 1 : 0], X, Y + 2, { v }); else des(SP[e.k][e.k === 'm' ? (t >> 2) & 1 : e.st ? 0 : f], X + q, Y + (e.k === 'm' ? 4 : 2), { v });
      if (e.st > 0) { ret(X - 8 + q, Y - 7, 16, 6, '#ffc22e'); ret(X - 8 + q, Y - 7, 16, 2, '#fffbd6'); for (const a of [-6, -1, 4]) ret(X + a + q, Y - 2, 3, 3, '#ffc22e'); } void ar;
    }
  }
}
function desHeroi() {
  const p = J.p, t = J.t; if (p.dentro || p.volta) return; const X = p.x + 5, Y = p.y + 13, v = p.d < 0;
  if (p.g >= 0) { const h = J.N.ganchos[p.g]; corda(X, p.y + 2, h.x, h.y + 3); } if (p.tiro) { const q = p.tiro, e = q.x + q.d * q.l; corda(X, q.y, e, q.y); ret(e - 3, q.y - 3, 6, 6, TINTA); ret(e - 2, q.y - 2, 4, 4, '#ffe768'); }
  if (p.inv > 0 && !p.morto && (t >> 2) & 1) return;
  let s; if (p.morto || p.inv > 70) s = SP.dor; else if (p.td > 0) s = SP.rola[(t >> 1) & 3]; else if (p.g >= 0) s = SP.pendura; else if (!p.chao) s = p.vy < .6 ? SP.sobe : SP.cai; else if (Math.abs(p.vx) > .35) s = SP.corre[(p.an >> 2) & 3]; else s = p.an % 190 < 7 ? SP.parado[2] : SP.parado[(p.an >> 5) & 1];
  const k = p.sy, cresce = p.morto ? 1 + p.morto * .012 : 1; des(s, X, Y + 2, { v, sx: p.sx * cresce, sy: k * cresce });
  if (S.chapeu && SP.chapeu[S.chapeu] && p.td <= 0) des(SP.chapeu[S.chapeu], X, Y - 11 * k * cresce + (s === SP.parado[1] ? 1 : s === SP.sobe ? -1 : 0), { v });
}
function corda(x0, y0, x1, y1) { const n = Math.ceil(Math.hypot(x1 - x0, y1 - y0) / 2); for (const [d, c, e] of [[-1, TINTA, 4], [0, '#ffc22e', 2]]) for (let i = 0; i <= n; i++) { const k = i / n; ret(x0 + (x1 - x0) * k + d, y0 + (y1 - y0) * k + d, e, e, d ? c : i % 5 < 2 ? '#fffbd6' : c); } }
function desHud() {
  const p = J.p, m = maxVida(); for (let i = 0; i < m; i++) g.drawImage(SP.vida[i < p.vida ? 1 : 0].c, 5 + i * 13, 4 + (i === p.vida - 1 && p.vida === 1 ? ri(Math.sin(J.t * .2)) : 0));
  if (J.def.id !== 'mesa') J.q.forEach((q, i) => des(q || infoFase(J.def.id).q[i] ? (q ? SP.Q : SP.Qf) : SP.Qf, 15 + i * 21, 36, { al: q ? 1 : .55 }));
  const s = String(S.farelos), z = J.pulsaF ? 1 : 0; des(SP.o[0], W - 34 - larguraTxt(s), 16 - z); txt(s, W - 27, 6 - z, '#fff', { al: 1, o: TINTA });
  if (J.chefe && !J.chefe.cena) { const c = J.chefe, l = 130; txt(c.nome, W / 2, H - 24, '#fff', { al: .5, o: TINTA }); painel(W / 2 - l / 2 - 3, H - 13, l + 6, 10, '#3a1c2c', TINTA, '#3a1c2c'); for (let i = 0; i < c.max; i++) { const a = l / c.max; if (i < c.hp) { ret(W / 2 - l / 2 + i * a, H - 11, a - 2, 6, '#ee4b4b'); ret(W / 2 - l / 2 + i * a, H - 11, a - 2, 2, '#ff9a8a'); } } }
}
