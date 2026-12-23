// A corrida.
let J = null; const mel = k => S.mel[k] || 0, pseudo = s => () => (s = (s * 16807) % 2147483647) / 2147483647, PX = 84;
const ENT = { caixa: { w: 18, h: 18, c: 1, d: 1 }, antena: { w: 9, h: 22, d: 1 }, noren: { w: 8, h: 60, c: 1, d: 1 }, drone: { w: 20, h: 14, y: 14, c: 1, d: 1 }, lant: { w: 18, h: 22, c: 1 }, sinal: { w: 10, h: 200, y: 42, d: 1 }, poca: { w: 40, h: 5, d: 1 }, moeda: { w: 12, h: 12 }, pimenta: { w: 16, h: 16 }, tiro: { w: 9, h: 9, c: 1, d: 1 }, missil: { w: 18, h: 9, c: 1, d: 1 } };
function novaCorrida(f, cp = 0, inf = 0, tent = 0) {
  const F = FASES[f]; J = { f, F, inf, x: 0, y: 120, vy: 0, chao: 1, pulos: 0, coy: 0, buf: 0, v: F.v, calor: 100, ferv: 0, fv: 0, ents: [], plats: [], part: [], tx: [], cx: -120, gy: 128, r: pseudo(inf ? (Math.random() * 1e6 | 0) + 7 : f * 977 + 31), t: 0, inv: 0, atk: 0, cd: 0, arUs: 0, moe: 0, q: 0, combo: 0, max: 0, cp, tent, est: 'corre', para: 0, trem: 0, cam: 0, cp2: 400, rast: [], lev: 0, n: 0, pim: 700, flash: 0, tut: f === 0 && !inf && !S.est[0], bio: f };
  if (cp) { J.x = cp; gera(); const p = J.plats.find(p => p.x + 20 >= cp && p.w > 90) || J.plats[J.plats.length - 1]; J.x = p.x + 20; J.y = p.y; J.ents = J.ents.filter(e => e.x > J.x + 170); J.plats = J.plats.filter(q => q.x + q.w > J.x - 160); J.lev = 40; } else gera();
}
const ent = (k, x, y, o) => { const e = { k, x, y, ...ENT[k], oy: ENT[k].y || 0, t: 0, ...o }; J.ents.push(e); return e; };
function gera() { while (J.cx < J.x + 760) pedaco(); }
function plat(x, w, y, o) { const p = { x, w, y, y0: y, s: J.r() * 9999 | 0, bio: J.bio, ...o }; J.plats.push(p); return p; }
function pedaco() {
  const r = J.r, F = J.inf ? FASES[J.bio = Math.floor(Math.max(0, J.cx) / 3200) % 6] : J.F, d = J.inf ? Math.min(1, J.cx / 20000) : Math.min(1, Math.max(0, J.cx) / F.len) * .5 + J.f * .1;
  if (!J.inf && J.cx >= F.len) { if (!J.arena) { J.cx += 46; J.arena = J.cx; J.gy = 130; } plat(J.cx, 400, 130, { fim: 1 }); J.cx += 400; return; }
  if (J.n++ === 0) { plat(J.cx, 520, 128); if (J.tut) { ent('caixa', 330, 128); } J.cx += 520; return; }
  if (J.tut && J.n < 5) { J.cx += [0, 0, 52, 60, 140][J.n]; const p = plat(J.cx, 330, [0, 0, 128, 118, 124][J.n]); if (J.n === 3) ent('antena', p.x + 180, p.y); if (J.n === 4) ent('noren', p.x + 190, p.y); arco(p.x - 60, p.y - 46, 5); J.cx += p.w; J.gy = p.y; return; }
  const k = r(), trem = F.trem; let gap = trem ? 26 + r() * 10 : 44 + r() * 26 + d * 16, ny = trem ? 126 : lim(J.gy + (r() * 2 - 1) * 34, Math.max(98, J.gy - 26), 148);
  if (!trem && k < .2) { gap = 146 + r() * 24; ent('lant', J.cx + 52, J.gy - 40); ent('lant', J.cx + 108, J.gy - 42); if (r() < .7) arco(J.cx + 80, J.gy - 66, 4); }
  else if (r() < .75) arco(J.cx + gap / 2, Math.min(J.gy, ny) - 46, 5);
  J.cx += gap; J.gy = ny;
  if (!trem && k > .8) { for (let i = 0; i < 3; i++) { const w = 74 + r() * 22; const p = plat(J.cx, w, J.gy, F.obra ? (i % 2 ? { cai: 1 } : { mv: r() * 6 }) : {}); for (let q = 0; q < 3; q++) ent('moeda', p.x + 20 + q * 15, p.y - 16); J.cx += w; if (i < 2) { J.cx += 38 + r() * 12; J.gy = lim(J.gy + (r() < .5 ? -22 : 22), 100, 148); } } return; }
  const w = trem ? 300 + r() * 170 : 210 + r() * 220, p = plat(J.cx, w, ny, { trem }); let x = p.x + 100; const dist = 126 - d * 34;
  if (x > J.pim) { ent('pimenta', p.x + 52, ny - 30 - r() * 14); J.pim = x + 860 + d * 420; }
  while (x < p.x + w - 62) { const q = F.k[r() * F.k.length | 0]; ent(q, x + (q === 'poca' ? 8 : 0), ny, q === 'drone' ? { ph: r() * 6, at: r() < d + .1 ? 1 : 0 } : {}); if (r() < .5 && x + 70 < p.x + w - 30) for (let i = 0; i < 3; i++) ent('moeda', x + 46 + i * 14, ny - 14); x += dist + r() * 50; }
  J.cx += w;
}
const arco = (x, y, n) => { for (let i = 0; i < n; i++) { const u = i - (n - 1) / 2; ent('moeda', x + u * 15, y + u * u * 3.4); } };
const alc = () => 32 + mel('espa') * 7;
function texto(s, x, y, c = '#fff', z = 1) { J.tx.push({ s, x, y, c, z, t: 0 }); }
function faisca(x, y, n, cs, f = 2, g2 = .12) { for (let i = 0; i < n; i++) { const a = rnd(PI2), v = rnd(.3, f); J.part.push({ x, y, vx: Math.cos(a) * v + J.v * .5, vy: Math.sin(a) * v - .6, g: g2, t: 0, d: rnd(16, 38), c: cs[rnd(cs.length) | 0], s: rnd() < .4 ? 3 : 2 }); } }
const esquenta = n => { J.calor = Math.min(100, J.calor + n); }; const tremer = n => { if (S.op.tremor) J.trem = Math.max(J.trem, n); };
const CORK = { caixa: ['#d89850', '#a06838', '#ffd890'], noren: ['#e83c48', '#fff', '#a82040'], drone: ['#30c8c0', '#fff', '#606880'], lant: ['#ff6848', '#ffd84a', '#fff'], tiro: ['#ff80c0', '#fff'], missil: ['#ffa840', '#fff', '#e84848'] };
function quebra(e, corte) {
  e.morto = 1; faisca(e.x, e.y - e.oy - Math.min(e.h, 30) / 2, 12, CORK[e.k] || ['#fff'], 2.6); if (!corte) return; J.combo++; J.max = Math.max(J.max, J.combo); esquenta(1.6); if (!J.fv) J.ferv = Math.min(100, J.ferv + 6); J.para = 3; tremer(3); som(J.combo % 5 === 0 ? 'critico' : 'acerta'); if (J.combo % 10 === 0) texto(J.combo + ' cortes!', J.x + 20, J.y - 50, OURO, 1);
  if (!J.chao) { J.vy = -4.1; J.pulos = 1 + (mel('pulo') ? 1 : 0); J.arUs = 0; J.sobe = 0; }
}
function machuca(n) { if (J.inv || J.fv || J.est !== 'corre') return; J.calor -= n * (S.op.calmo ? .5 : 1); J.inv = 75; J.combo = 0; J.lent = 22; som('dano'); tremer(7); J.dor = 16; faisca(J.x, J.y - 14, 10, ['#fff', '#ffe0a0', '#80c8ff']); for (let i = 0; i < 5; i++) J.part.push({ x: J.x - 8, y: J.y - 20, vx: rnd(-1, 1), vy: rnd(-3, -1), g: .16, t: 0, d: 36, c: ['#ffe080', '#ffb840'][i % 2], s: 2 }); }
function pular() { if (J.chao || J.coy > 0) { J.vy = -4.7; J.pulos = 1 + (mel('pulo') ? 1 : 0); som('pulo'); } else if (J.pulos > 0) { J.pulos--; J.vy = -4.3; som('pulo', 1.3); faisca(J.x, J.y, 7, ['#fff', '#ffe0a0'], 1.4, .02); J.giro = 18; } else return false; J.chao = 0; J.coy = 0; J.buf = 0; J.sobe = 1; J.sobre = null; return true; }
function queda() { J.q++; S.quedas++; J.calor -= 13 * (S.op.calmo ? .5 : 1); J.combo = 0; som('dano'); tremer(9); J.dor = 16; let p = J.plats.find(p => p.x > J.x - 30 && p.w >= 74 && !p.cai && !(p.x < J.x && J.x > p.x + p.w - 70)); if (!p) { gera(); p = J.plats[J.plats.length - 1]; } J.x = Math.max(p.x + 22, Math.min(J.x, p.x + p.w - 90)); J.y = p.y - 8; J.vy = -3.2; J.chao = 0; J.pulos = 1; J.inv = 110; J.lev = 50; J.ents = J.ents.filter(e => !e.d || e.x < J.x - 20 || e.x > J.x + 120); for (let i = 0; i < 14; i++) J.part.push({ x: J.x + rnd(-10, 10), y: p.y + rnd(20), vx: rnd(-.6, .6) + J.v * .8, vy: rnd(-4, -1), g: 0, t: 0, d: 36, c: '#fff', s: 4 }); texto(CAIU[rnd(CAIU.length) | 0], J.x + 10, J.y - 46, '#fff', 1); J.rast = []; }
function passoJ() {
  const F = J.F; if (J.cut) { if (++J.cut > 52) { J.cut = 0; J.fv = 330; if (J.ch && J.ch.est !== 'morre') danoCh(3); } return; } if (J.para > 0) { J.para--; if (I.ap.b || I.ap.cima || I.ap.ok) J.buf = 8; if (I.ap.a) J.bufA = 8; return; }
  J.t++; if (J.trem > 0) J.trem--; if (J.flash) J.flash--; if (J.dor) J.dor--; if (J.inv) J.inv--; if (J.lev) J.lev--; if (J.lent) J.lent--; if (J.giro) J.giro--; if (J.cd) J.cd--; if (J.atk) J.atk--; if (J.buf) J.buf--; if (J.bufA) J.bufA--; if (J.coy) J.coy--;
  for (const p of J.part) { p.t++; p.x += p.vx; p.y += p.vy; p.vy += p.g; } J.part = J.part.filter(p => p.t < p.d); for (const t of J.tx) { t.t++; t.x += J.v * .9; } J.tx = J.tx.filter(t => t.t < 50);
  if (J.est === 'frio') { if (++J.et > 45 && (I.ap.a || I.ap.b || I.ap.ok || I.toque)) { J.est = 'fora'; J.fimF(); } return; } if (J.est === 'fora') return;
  if (J.fv) { J.fv--; if (!J.fv) J.inv = 60; if (J.t % 2 === 0) J.part.push({ x: J.x - 8, y: J.y - rnd(4, 26), vx: 0, vy: rnd(-.8, .2), g: -.02, t: 0, d: 20, c: ['#ffd84a', '#ff8838', '#ff4838'][rnd(3) | 0], s: 3 }); }
  const base = J.inf ? 2.2 + Math.min(.9, J.x / 30000) : F.v, alvo = base * (J.fv ? 1.3 : 1) * (J.lent ? .6 : 1); J.v += (alvo - J.v) * .12; J.x += J.est === 'ganhou' ? J.v * 1.3 : J.v;
  // entrada
  if (J.est === 'corre') { if (I.ap.b || I.ap.cima || I.ap.ok) J.buf = 8; if (J.buf) pular(); if (J.sobe && J.vy < 0 && !(I.seg.b || I.seg.cima || I.seg.ok)) { J.vy *= .5; J.sobe = 0; } if (I.ap.a) J.bufA = 7; if (J.bufA && !J.cd) { J.bufA = 0; J.atk = 12; J.cd = 17; som('corte'); if (!J.chao && !J.arUs) { J.arUs = 1; J.vy = Math.min(J.vy, -.9); } } }
  // chão
  for (const p of J.plats) { if (p.mv !== undefined) p.y = p.y0 + Math.sin(J.t * .035 + p.mv) * 9; if (p.cai && p.pis) { p.pis++; if (p.pis > 34) { p.vq = (p.vq || 0) + .09; p.y += p.vq; } } }
  const ya = J.y; if (J.chao) { const p = J.sobre; if (p && J.x < p.x + p.w + 5) J.y = p.y; else { const q = J.plats.find(q => J.x > q.x - 5 && J.x < q.x + q.w + 5 && Math.abs(q.y - J.y) < 5); if (q) { J.sobre = q; J.y = q.y; } else { J.chao = 0; J.coy = 7; J.sobre = null; J.vy = 0; J.pulos = 1 + (mel('pulo') ? 1 : 0); } } }
  if (!J.chao) { J.vy = Math.min(5.4, J.vy + (J.vy < 0 && J.sobe ? .17 : .29)); J.y += J.vy; if (J.vy >= 0) for (const p of J.plats) if (J.x > p.x - 6 && J.x < p.x + p.w + 6 && J.y >= p.y && ya <= p.y + 15) { J.y = p.y; J.vy = 0; J.chao = 1; J.sobre = p; J.arUs = 0; J.sobe = 0; J.giro = 0; if (p.cai && !p.pis) p.pis = 1; som('passo'); faisca(J.x, J.y, 4, ['#fff', '#d0c0d8'], 1, .02); if (J.buf) pular(); break; } }
  if (J.y > 214) { if (J.fv) { J.vy = -7; J.y = 210; J.pulos = 2; } else queda(); } if (J.fv && !J.chao && J.y > 170 && J.vy > 0) J.vy = -6.4;
  J.rast.unshift([J.x - 6, J.y - 15]); if (J.rast.length > 12) J.rast.pop();
  // coisas
  const at = J.atk > 0 && J.est === 'corre';
  for (const e of J.ents) {
    e.t++; const sx = e.x - J.x; if (sx > 300) continue;
    if (e.k === 'drone') { e.oy = 14 + Math.sin(e.t * .07 + e.ph) * 4; if (e.at && sx < 210 && sx > 90 && !e.fez) { e.fez = 1; ent('tiro', e.x - 12, e.y - 12, { vx: -.9 }); som('tiro'); } }
    if (e.vx) e.x += e.vx; if (e.vy) e.y += e.vy;
    if (e.ref) { const c = J.ch; if (c && Math.hypot(e.x - (J.x + c.x - PX), e.y - c.y) < 30) { e.morto = 1; danoCh(2); esquenta(4); } else if (sx > 280) e.morto = 1; continue; }
    const y1 = e.y - e.oy, y0 = y1 - e.h, l = e.x - e.w / 2, r = e.x + e.w / 2;
    if (e.k === 'moeda' || e.k === 'pimenta') { const dx = J.x - e.x, dy = J.y - 14 - e.y, q = Math.hypot(dx, dy); if (J.fv && q < 90) { e.x += dx * .2 + J.v; e.y += dy * .2; } if (q < 17) { e.morto = 1; if (e.k === 'moeda') { J.moe++; if (!J.fv) J.ferv = Math.min(100, J.ferv + .8); som('moeda', 1 + (J.moe % 8) * .06); faisca(e.x, e.y, 3, ['#c0ff90', '#fff'], 1.2); } else { esquenta(16 + mel('pim') * 5); som('fogo'); texto('Quente!', e.x, e.y - 14, '#ff9050'); faisca(e.x, e.y, 14, ['#ff4838', '#ffb840', '#ffe080'], 2.2); } } continue; }
    if (e.c && (at && r > J.x - 6 && l < J.x + alc() && y1 > J.y - 40 && y0 < J.y + 14 || J.fv && r > J.x - 10 && l < J.x + 22 && y1 > J.y - 40 && y0 < J.y + 8)) { if (e.k === 'missil') { e.ref = 1; const c = J.ch; if (!c) { quebra(e, 1); continue; } const dx = J.x + c.x - PX - e.x, dy = c.y - e.y, q = Math.hypot(dx, dy) / 6.5; e.vx = dx / q + J.v; e.vy = dy / q; som('escudo'); J.para = 4; J.combo++; if (!J.fv) J.ferv = Math.min(100, J.ferv + 7); faisca(e.x, e.y, 10, ['#fff', OURO]); } else quebra(e, 1); continue; }
    if (e.d && r > J.x - 5 && l < J.x + 5 && y1 > J.y - 24 && y0 < J.y - 1) { if (J.fv) { if (e.k === 'antena') quebra(e, 1); } else if (!J.inv) { machuca(e.k === 'poca' ? 11 : 10); if (e.c) quebra(e, 0); } }
  }
  J.ents = J.ents.filter(e => !e.morto && e.x > J.x - 130); J.plats = J.plats.filter(p => p.x + p.w > J.x - 130); gera();
  if (J.est === 'ganhou') { if (++J.et === 90) J.fimG(); return; }
  if (J.ferv >= 100 && !J.fv) { J.ferv = 0; J.cut = 1; som('especial'); return; }
  J.calor -= (J.inf ? .02 + Math.min(.03, J.x / 700000) : .021 + J.f * .0042) * (J.f || J.inf ? 1 : .8) * (1 - mel('fria') * .13) * (S.op.calmo ? .5 : 1) * (J.tent > 2 ? .6 : 1) * (J.fv ? 0 : J.ch ? .75 : 1);
  if (!J.inf && !J.cp && J.x > F.len / 2 && J.chao) { J.cp = F.len / 2; texto('Metade do caminho!', J.x + 30, J.y - 50, '#a0ffd0'); som('carta'); }
  if (J.arena && J.x > J.arena + 120) { if (F.chefe !== undefined) { if (!J.ch) iniCh(F.chefe); else passoCh(); } else ganhar(); }
  if (J.calor <= 0) { J.calor = 0; J.est = 'frio'; J.et = 0; J.v = 0; Som.musica('triste'); som('nao'); }
}
function ganhar() { if (J.est !== 'corre') return; J.est = 'ganhou'; J.et = 0; J.inv = 999; som('cartela'); Som.musica(''); }
// ---------- chefes ----------
const CHF = [{ n: 'ZANGÃO-MOR', hp: 12, at: ['mis', 'cx', 'cansa', 'mis2', 'laser', 'cansa'] }, { n: 'GUINDASTRON', hp: 18, at: ['cx2', 'mis2', 'laser', 'cansa', 'mis3', 'laser2', 'cx2', 'cansa'] }, { n: 'PRESIDENTE 9.0', hp: 26, at: ['mis3', 'laser2', 'cx2', 'cansa', 'mista', 'mis4', 'laser2', 'cansa'] }];
function iniCh(i) { J.ch = { i, ...CHF[i], max: CHF[i].hp, x: 400, y: 60, est: 'entra', t: 0, k: 0, br: 0 }; J.cp = J.F.len; Som.musica('chefe'); som('golpao'); J.ents = J.ents.filter(e => !e.d); }
function danoCh(n) { const c = J.ch; if (!c || c.est === 'morre' || c.est === 'entra') return; c.hp -= n; c.br = 8; som('critico'); tremer(5); J.para = 4; faisca(J.x + c.x - PX, c.y, 14, ['#fff', OURO, '#ff8838'], 3); if (c.hp <= 0) { c.hp = 0; c.est = 'morre'; c.t = 0; J.ents = J.ents.filter(e => !e.d); J.laser = null; } }
function passoCh() {
  const c = J.ch, t = ++c.t, gy = 130, wx = J.x + c.x - PX, vai = (x, y, k = .06) => { c.x += (x - c.x) * k; c.y += (y - c.y) * k; }; if (c.br) c.br--; if (J.laser) { const l = J.laser; l.t++; if (l.t > 48 && l.t < 64 && (l.alto ? J.y < gy - 26 : J.y > gy - 13)) machuca(12); if (l.t === 48) { som('bum'); tremer(4); } if (l.t > 70) J.laser = null; }
  if (c.est === 'morre') { vai(230, 80, .02); if (t % 7 === 0) { faisca(wx + rnd(-30, 30), c.y + rnd(-24, 24), 14, ['#fff', '#ffd84a', '#ff6838'], 3); som('bum', 1.3); tremer(5); } if (t === 100) { faisca(wx, c.y, 90, ['#fff', '#ffd84a', '#ff6838', '#30c8c0'], 5); som('golpao'); J.flash = 12; tremer(14); c.fora = 1; } if (t > 130) ganhar(); return; }
  if (c.est === 'entra') { vai(252, 62); if (t > 80) { c.est = 'espera'; c.t = 0; } return; }
  if (J.t % 680 === 0) ent('pimenta', J.x + 260, gy - 34);
  const ri2 = c.hp < c.max / 2 ? .8 : 1;
  if (c.est === 'espera') { vai(250 + Math.sin(J.t * .04) * 10, 62 + Math.sin(J.t * .06) * 10); if (t > 46 * ri2) { c.est = c.at[c.k++ % c.at.length]; c.t = 0; } return; }
  const fim = n => { if (t > n) { c.est = 'espera'; c.t = 0; } }, mis = h => { ent('missil', wx - 20, gy - h, { vx: -.5 }); som('tiro', .7); };
  if (c.est.startsWith('mis') && c.est !== 'mista') { const n = +c.est[3] || 1, g = 44 * ri2; vai(256, 74 + Math.sin(J.t * .1) * 6); if (t % ri(g) === 20 && t < g * n) mis([8, 30, 8, 30][t / g | 0]); fim(g * n + 40); }
  else if (c.est === 'cx' || c.est === 'cx2') { const n = c.est === 'cx' ? 2 : 4; vai(250, 50); if (t % 46 === 10 && t < 46 * n) { ent(c.i === 2 && t % 92 > 46 ? 'antena' : 'caixa', J.x + 250, gy); som('pulo', .5); } fim(46 * n + 60); }
  else if (c.est === 'laser' || c.est === 'laser2') { vai(262, 100); if (t === 10 || (c.est === 'laser2' && t === 96)) { J.laser = { t: 0, alto: t === 96 }; som('aviso'); } if (t < 58 && t % 12 === 0) som('aviso', 1 + t / 60); fim(c.est === 'laser2' ? 180 : 96); }
  else if (c.est === 'mista') { vai(256, 66); if (t === 10 || t === 100) mis(8); if (t === 52 || t === 142) ent('caixa', J.x + 250, gy); fim(200); }
  else if (c.est === 'cansa') { vai(PX + 38, 104, .05); if (t === 1) texto('Agora!', J.x + 40, 60, OURO, 1); if (J.atk === 11 && Math.abs(c.x - PX) < alc() + 34) danoCh(1); fim(c.i ? 130 : 150); }
}
