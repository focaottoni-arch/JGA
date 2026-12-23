// Os quatro chefes. Regra comum: encostar machuca; quando ficam tontos (estrelinhas), pule em cima.
const CHAO = (ALT - 3) * T;
function criarChefe(n) {
  const b = [
    { nome: 'A TORRADEIRA', w: 44, h: 34, hp: 4 }, { nome: 'O PINGUIM DE GELADEIRA', w: 34, h: 42, hp: 5 },
    { nome: 'PANELA DE PRESSÃO', w: 46, h: 44, hp: 5 }, { nome: 'A RAINHA FORMIGA', w: 46, h: 34, hp: 5 },
  ][n];
  return { ...b, n, max: b.hp, x: 238, y: CHAO - b.h, vx: 0, vy: 0, d: -1, est: 'espera', t: 0, c: 0, inv: 0, tonto: 0, cena: 1, morte: 0, chao: true };
}
const larena = () => J.N.w * T;
function ir(c, e) { c.est = e; c.t = 0; }
function projetil(k, x, y, vx, vy, gr = 0, o = {}) { J.tiros.push({ k, x, y, w: 9, h: 9, vx, vy, g: gr, ...o }); }

function passoChefe(c) {
  const p = J.p, A = larena();
  if (c.cena) return;
  c.t++; if (c.inv > 0) c.inv--;
  if (c.morte) { passoMorteChefe(c); return; }
  const raiva = c.hp <= c.max / 2, mx = c.x + c.w / 2, px = p.x + 5;
  if (c.est !== 'investe' && c.est !== 'desliza' && c.est !== 'mergulho' && c.est !== 'tonto') c.d = px > mx ? 1 : -1;
  COMP[c.n](c, p, raiva, mx, px, A);
  c.x = lim(c.x, 2, A - c.w - 2);
  // contato
  const a = { x: c.x + 4, y: c.y + 4, w: c.w - 8, h: c.h - 4 };
  if (!toca2(p, a)) return;
  const deCima = p.vy > 0 && p.y + p.h - p.vy <= a.y + 9;
  if (deCima || (c.est === 'tonto' && p.td > 0)) {
    p.vy = -5.2; p.td = 0; p.pulando = false; p.pd = 1; p.ar = p.hab2 ? 1 : 0; p.sx = 1.3; p.sy = .75; if (deCima) p.y = a.y - p.h; p.vx = (px < mx ? -1 : 1) * 2.4; p.inv = Math.max(p.inv, 26);
    if (c.est === 'tonto' && !c.inv) {
      c.hp--; c.inv = 40; som('chefe'); tremer(.6, 8); part(mx, c.y + 8, 24, ['#ffe768', '#fff', '#ff9a8a'], { v: 3 }); flutua(mx, c.y - 8, c.hp ? 'POF!' : 'CABUM!', '#ffe768');
      if (c.hp <= 0) { c.morte = 1; c.t = 0; J.tiros = []; for (const e of J.ents) if (INIM[e.k]) matar(e); Som.musica(null); }
      else { ir(c, 'recupera'); if (c.hp <= c.max / 2) Som.tensao(1); }
    } else { som('tink'); if (c.est !== 'tonto') flutua(mx, c.y - 6, 'Tim!'); }
  } else if (c.est !== 'tonto' && c.est !== 'recupera' && !c.inv) ferir(px > mx ? 1 : -1);
}
function cairChefe(c, gr = .3) { // gravidade; devolve true no instante em que pousa
  c.vy += gr; c.y += c.vy; if (c.y >= CHAO - c.h) { c.y = CHAO - c.h; const q = c.vy > 1.5; c.vy = 0; c.chao = true; return q; } c.chao = false; return false;
}
const baque = (c, a = .5) => { som('baque'); tremer(a); poeira(c.x + 4, CHAO - 2, 6); poeira(c.x + c.w - 4, CHAO - 2, 6); };
function tontear(c, n) { c.tonto = n; ir(c, 'tonto'); som('tink', .5); }
function fimTonto(c) { if (c.t >= c.tonto) ir(c, 'recupera'); }

const COMP = [
  // ---- Torradeira: três pulinhos, chuva de torradas, investida até bater na parede ----
  (c, p, raiva, mx, px, A) => {
    if (c.est === 'espera') { if (c.t > 40) ir(c, 'pula'); }
    else if (c.est === 'pula') {
      if (c.chao && c.t % 72 === 44) { c.vy = -4.6; c.vx = c.d * lim(Math.abs(px - mx) / 40, .5, 1.45); c.chao = false; c.y -= 1; }
      if (!c.chao) c.x += c.vx; if (cairChefe(c)) { baque(c, .3); c.c++; if (c.c >= 2) { c.c = 0; ir(c, 'torra'); } }
    } else if (c.est === 'torra') {
      cairChefe(c); if (c.t === 34) { som('mola'); const n = raiva ? 5 : 3; for (let i = 0; i < n; i++) { const X = lim(px + (i - (n - 1) / 2) * 52, 22, A - 32); projetil('torrada', X, -30 - i * 22, 0, .6, .05, { w: 13, h: 13, marca: 1 }); } for (let i = 0; i < 3; i++) J.parts.push({ x: mx - 10 + i * 10, y: c.y, vx: 0, vy: -7, g: .02, t: 40, m: 40, sp: SP.torrada }); }
      if (c.t > (raiva ? 120 : 130)) ir(c, 'esquenta');
    } else if (c.est === 'esquenta') { cairChefe(c); if (c.t === 1) som('fogo'); if (c.t > (raiva ? 34 : 46)) { c.vx = c.d * (raiva ? 4 : 3.5); ir(c, 'investe'); som('dash'); } }
    else if (c.est === 'investe') { c.x += c.vx; if (c.t % 3 === 0) part(c.x + (c.vx > 0 ? 4 : c.w - 4), CHAO - 4, 2, ['#ffc22e', '#ee6b2b'], { v: 1.4, up: 1 }); if (c.x <= 4 || c.x >= A - c.w - 4) { baque(c, .7); tontear(c, 150); } }
    else if (c.est === 'tonto') { cairChefe(c); fimTonto(c); } else if (c.est === 'recupera') { cairChefe(c); if (c.t > 44) ir(c, 'pula'); }
  },
  // ---- Pinguim: desliza de barriga, bolas de neve, barrigada que derruba gelo ----
  (c, p, raiva, mx, px, A) => {
    if (c.est === 'espera') { if (c.t > 40) ir(c, 'neve'); }
    else if (c.est === 'neve') { cairChefe(c); const k = raiva ? 24 : 32; if (c.t > 20 && c.t % k === 0) { som('tiro', .8); projetil('neve', mx, c.y + 14, lim((px - mx) / 48 + rnd(-.3, .3), -3, 3), -3.7, .14); } if (c.t > (raiva ? 125 : 118)) { ir(c, 'prepara'); } }
    else if (c.est === 'prepara') { cairChefe(c); if (c.t > 30) { c.vx = c.d * (raiva ? 4.4 : 3.5); c.c = 0; ir(c, 'desliza'); c.h = 24; c.y = CHAO - 24; som('dash'); } }
    else if (c.est === 'desliza') { c.x += c.vx; c.d = Math.sign(c.vx); if (c.t % 3 === 0) part(c.x + (c.vx > 0 ? 2 : c.w - 2), CHAO - 3, 2, ['#fff', '#c9f1ff'], { v: 1.2, up: .8 }); if (c.x <= 3 || c.x >= A - c.w - 3) { c.x = lim(c.x, 4, A - c.w - 4); c.vx *= -1; c.c++; som('baque'); tremer(.3); if (c.c >= (raiva ? 3 : 2)) { c.h = 42; c.y = CHAO - 42; c.c = 0; ir(c, 'agacha'); } } }
    else if (c.est === 'agacha') { cairChefe(c); if (c.t > 32) { c.vy = -7; c.y -= 1; c.vx = lim((px - mx) / 46, -3.2, 3.2); c.chao = false; ir(c, 'barrigada'); som('mola', .7); } }
    else if (c.est === 'barrigada') { c.x += c.vx; if (cairChefe(c)) { baque(c, .9); const n = raiva ? 5 : 4; for (let i = 0; i < n; i++) projetil('gelo', lim(20 + i * (A - 40) / (n - 1) + rnd(-14, 14), 10, A - 20), -10 - i * 26, 0, .4, .07, { marca: 1, h: 14 }); tontear(c, 165); } }
    else if (c.est === 'tonto') { cairChefe(c); fimTonto(c); } else if (c.est === 'recupera') { cairChefe(c); if (c.t > 40) ir(c, 'neve'); }
  },
  // ---- Panela: feijões, jato de vapor rente ao chão, apito e tampa solta ----
  (c, p, raiva, mx, px, A) => {
    if (c.est === 'espera') { if (c.t > 40) ir(c, 'feijao'); }
    else if (c.est === 'feijao') { cairChefe(c); if (c.t > 24 && c.t % (raiva ? 34 : 46) === 0) { som('tiro', .6); const n = raiva ? 5 : 4; for (let i = 0; i < n; i++) projetil('feijao', mx - 4, c.y, (i - (n - 1) / 2) * 1.05 + rnd(-.2, .2), -4.4 - rnd(.8), .13); } if (c.t > 150) ir(c, 'salta'); }
    else if (c.est === 'salta') { if (c.chao && c.t === 24) { const alvoX = px < A / 2 ? A - 70 : 24; c.vx = (alvoX - c.x) / 46; c.vy = -6.9; c.y -= 1; c.chao = false; som('mola', .5); } if (c.t > 24) { if (!c.chao) c.x += c.vx; if (cairChefe(c)) { baque(c, .6); ir(c, 'aviso'); } } }
    else if (c.est === 'aviso') { cairChefe(c); if (c.t % 8 === 0) part(c.x + (c.d > 0 ? c.w : 0), CHAO - 14, 2, '#fff', { v: 1, g: -.02 }); if (c.t > (raiva ? 40 : 54)) { c.dv = c.d; ir(c, 'vapor'); som('fogo'); } }
    else if (c.est === 'vapor') { if (c.t % 16 === 0) som('fogo'); const l = Math.min(c.t * 9, 260); c.jato = { x: c.dv > 0 ? c.x + c.w : c.x - l, y: CHAO - 24, w: l, h: 22 }; for (let i = 0; i < 2; i++) part(c.jato.x + rnd(l), CHAO - rnd(22), 1, ['#fff', '#ffd9c0'], { v: .8, g: -.03, t: 20, s: 3 }); if (c.t < 74 && toca2(p, c.jato, 2)) ferir(c.dv); if (c.t > 78) { c.jato = null; ir(c, 'apito'); som('apito'); } }
    else if (c.est === 'apito') { cairChefe(c); if (c.t % 4 === 0) part(mx, c.y - 6, 2, '#fff', { v: 1, up: 1.6, g: -.02, s: 3 }); if (c.t === 58) { som('quebra'); tremer(.5); J.parts.push({ x: mx, y: c.y, vx: 1.2, vy: -7, g: .24, t: 70, m: 70, casco: 1 }); for (let i = 0; i < (raiva ? 6 : 4); i++) projetil('feijao', mx - 4, c.y - 4, (i - 2) * 1.2, -5 - rnd(1), .13); tontear(c, 170); } }
    else if (c.est === 'tonto') { cairChefe(c); fimTonto(c); } else if (c.est === 'recupera') { cairChefe(c); if (c.t > 40) ir(c, 'feijao'); }
  },
  // ---- Rainha: voa, cospe, bota ovos e mergulha até cravar no chão ----
  (c, p, raiva, mx, px, A) => {
    const voa = (tx, ty, k = .035) => { c.x += lim((tx - mx) * k, -2.6, 2.6); c.y += lim((ty - c.y) * k * 1.6, -2.4, 2.4); };
    if (c.est === 'espera') { if (c.t > 40) ir(c, 'sobe'); }
    else if (c.est === 'sobe') { voa(px < A / 2 ? A * .72 : A * .28, 126 + Math.sin(c.t * .08) * 8); if (c.t > 60) { c.c = (c.c + 1) % 3; ir(c, c.c === 1 ? 'cospe' : c.c === 2 ? 'ovos' : 'mira'); } }
    else if (c.est === 'cospe') { voa(A / 2 + Math.sin(c.t * .03) * 90, 126 + Math.sin(c.t * .09) * 9); if (c.t % (raiva ? 40 : 48) === 20) { som('tiro', .7); const d = Math.hypot(px - mx, p.y - c.y) || 1; for (const s of raiva ? [-.3, 0, .3] : [0]) { const a = Math.atan2(p.y - c.y - 16, px - mx) + s; projetil('acido', mx, c.y + 22, Math.cos(a) * 2.1, Math.sin(a) * 2.1); } void d; } if (c.t > 150) ir(c, 'mira'); }
    else if (c.est === 'ovos') { voa(lim(px, 60, A - 60), 122, .02); if (c.t === 40 || c.t === 84 || (raiva && c.t === 120)) { som('mola', .6); projetil('ovo', mx, c.y + 30, 0, .5, .12, { w: 10, h: 12, aoCair: f => { if (J.ents.filter(e => e.k === 'a').length < 4) { const e = criarEnt({ c: 'a', x: f.x - 2, y: CHAO - 16, id: 900 + J.t }); e.vx = px > f.x ? .6 : -.6; J.ents.push(e); } } }); } if (c.t > 140) ir(c, 'mira'); }
    else if (c.est === 'mira') { voa(px, 118, .07); if (c.t > (raiva ? 52 : 70)) { c.vy = 0; c.c2 = (c.c2 || 0) + 1; ir(c, 'mergulho'); som('apito', 1.4); } }
    else if (c.est === 'mergulho') { if (c.t < 16) c.y -= .7; else if (cairChefe(c, .55)) { baque(c, .9); if (raiva) for (const d of [-1, 1]) projetil('onda', mx - 4, CHAO - 12, d * 2.5, 0, 0, { passa: 1, w: 10, h: 11 }); tontear(c, raiva ? 140 : 165); } }
    else if (c.est === 'tonto') fimTonto(c); else if (c.est === 'recupera') { c.y -= 1; if (c.t > 40) ir(c, 'sobe'); }
    for (const f of J.tiros) if (f.k === 'onda' && (f.x < -20 || f.x > A + 20)) f.morto = 1;
  },
];
function passoMorteChefe(c) {
  const mx = c.x + c.w / 2, my = c.y + c.h / 2; c.jato = null; if (c.n !== 3 || c.y < CHAO - c.h) cairChefe(c);
  if (c.t < 100) { if (c.t % 9 === 0) { som('quebra', rnd(.7, 1.3)); tremer(.3); part(mx + rnd(-24, 24), my + rnd(-18, 18), 12, ['#ffe768', '#ff8a4a', '#fff'], { v: 2.4 }); } }
  else if (c.t === 100) { som('baque'); som('vitoria'); tremer(1, 8); part(mx, my, 60, ['#ffe768', '#ff9a8a', '#8fd6f5', '#fff', '#8bd450'], { v: 4.2, up: 1.6, t: 80, s: 3 }); c.sumiu = 1; ganharFarelo(30, mx, my); flutua(mx, my, '+30 farelos', '#ffe768'); }
  else if (c.t === 190) falar(FALAS['depois' + c.n], () => concluir());
}
function desChefe(c, frente) {
  if (c.sumiu) return; const t = J.t, X = c.x + c.w / 2, Y = c.y + c.h, v = c.d < 0, br = c.inv > 30 && S.op.flash, treme = c.morte || c.inv > 20 ? Math.sin(t * 2) * 2 : 0;
  if (!frente) { // avisos e jato atrás
    for (const f of J.tiros) if (f.marca) { const k = (t >> 2) & 1; ret(f.x - 1, CHAO - 3, 14, 2, k ? '#ff5a4a' : '#ffe768'); }
    for (const f of J.tiros) { if (f.k === 'gelo') des(SP.i, f.x + 4, f.y + 16); if (f.k === 'onda') { ret(f.x - 1, f.y, 12, 12, TINTA); ret(f.x, f.y + 2, 10, 10, '#b56bd6'); ret(f.x + 2, f.y, 6, 5, '#e9b3f5'); } }
    if (c.jato) for (let x = 0; x < c.jato.w; x += 6) { const h = 14 + Math.sin(x * .2 + t * .5) * 5, q = c.dv > 0 ? c.jato.x + x : c.jato.x + c.jato.w - x - 6; ret(q, CHAO - h - 4, 6, h + 3, '#ffd9c0'); ret(q, CHAO - h, 6, h - 2, '#fff'); }
    return;
  }
  let s, o = { v, br }; const resp = Math.sin(t * .1) * .02;
  if (c.n === 0) { s = SP.torr[c.est === 'tonto' || c.morte ? 2 : c.est === 'esquenta' || c.est === 'investe' ? 1 : 0]; if (c.est === 'torra' && c.t < 34) o.sy = .85; }
  if (c.n === 1) { s = c.est === 'desliza' ? SP.pingD : SP.ping[c.est === 'tonto' || c.morte ? 2 : c.est === 'neve' && c.t % 32 > 20 ? 1 : 0]; if (c.est === 'agacha' || c.est === 'prepara') { o.sy = .84; o.sx = 1.1; } }
  if (c.n === 2) { s = SP.pan[c.est === 'tonto' || c.morte ? 2 : c.est === 'apito' || c.est === 'aviso' || c.est === 'vapor' ? 1 : 0]; if (c.est === 'salta' && c.t < 24) o.sy = .86; if (c.est === 'apito') o.sx = 1 + Math.sin(t * 1.3) * .04; }
  if (c.n === 3) s = SP.rai[c.est === 'tonto' || c.morte ? 2 : (t >> 1) & 1];
  o.sy = (o.sy || 1) + resp; des(s, X + treme + (c.est === 'esquenta' ? Math.sin(t * 1.9) : 0), Y + 3, o);
  if (c.est === 'tonto' && !c.morte) { for (let i = 0; i < 4; i++) { const a = t * .09 + i * Math.PI / 2, x = X + Math.cos(a) * 20, y = c.y - 7 + Math.sin(a) * 4; ret(x - 2, y - 1, 5, 3, TINTA); ret(x - 1, y - 2, 3, 5, TINTA); ret(x - 1, y, 3, 1, '#ffe768'); ret(x, y - 1, 1, 3, '#ffe768'); } const b = Math.sin(t * .2) * 3; ret(X - 1, c.y - 30 + b, 3, 8, '#fff'); ret(X - 4, c.y - 24 + b, 9, 2, '#fff'); ret(X - 2, c.y - 22 + b, 5, 2, '#fff'); }
}
