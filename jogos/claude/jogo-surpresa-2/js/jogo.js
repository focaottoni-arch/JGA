// O mergulho: submarino, luz, sonar, bichos, tesouros.
let J = null, MUNDO = null, MAPA = null;
const MW = LW / 4, MH = LH / 4;
function prepararMundo() {
  if (MUNDO && MUNDO.seed === S.seed) return; MUNDO = gerar(S.seed, S.abertos); _tz.length = 0; MAPA = new Uint8Array(MW * MH);
  for (let i = 0; i < S.mapa.length; i++) { const v = S.mapa.charCodeAt(i) - 48; for (let b = 0; b < 6; b++) if (v >> b & 1) MAPA[i * 6 + b] = 1; }
}
function guardarMapa() { let s = ''; for (let i = 0; i < MAPA.length; i += 6) { let v = 0; for (let b = 0; b < 6; b++) if (MAPA[i + b]) v |= 1 << b; s += String.fromCharCode(48 + v); } S.mapa = s; }
const marcar = (x, y) => { const i = (y >> 2) * MW + (x >> 2); if (i >= 0 && i < MAPA.length) MAPA[i] = 1; };
const zonaDe = y => lim(Math.floor(y / (ZH * T)), 0, NZ - 1);
const limiteFundo = () => (nv('casco') + 1) * ZH * T + (nv('casco') < 4 ? 32 : 999);
const vidaMax = () => 3 + nv('casco'), arMax = () => AR[nv('ar')], cabe = () => 8 + nv('porao') * 5;

function mergulhar(de = 0) {
  prepararMundo(); const o = de ? MUNDO.est[de - 1] : DOCA; S.mer++; salvar();
  J = { t: 0, ents: povoar(MUNDO, (S.seed + S.mer * 7919) | 0, S.gar), tiros: [], part: [], txts: [], pings: [], eco: new Int32Array(LW * LH), carga: [], bombas: nv('bomba') * 2, ar: arMax(), hp: vidaMax(), cam: { x: 0, y: 0 }, trem: 0, para: 0, avisos: [], g: null, zona: -1, tinta: 0, fora: !de, clarao: 0, abrindo: [], cartao: 0,
    p: { x: o.x + (de ? 0 : 6), y: o.y + (de ? 0 : 46), vx: 0, vy: 0, ang: .3, dir: 1, inv: 60, cd: 0, cs: 0, ci: 0, imp: 0 } };
  J.ents.forEach(e => { if (e.k !== 'ser') return; const s = ESP[e.i]; e.hp = s.hp || 1; e.t = rnd(999) | 0; e.vx = e.vy = 0; e.dir = rnd() < .5 ? 1 : -1; e.fase = rnd(PI2); if (s.m === 'toca') { let n = 0; while (n++ < 60 && !duro(MUNDO, e.x + e.dir * 10, e.y)) e.x += e.dir; e.hx = e.x; e.hy = e.y; e.dir *= -1; } if (s.m === 'fixo') { let n = 0; while (n++ < 90 && !duro(MUNDO, e.x, e.y + 8)) e.y++; } });
  camera(1); CENA = cMar;
}
const aviso = (s, d = 200) => { if (!J.avisos.some(a => a.s === s)) J.avisos.push({ s, d }); };
const flut = (s, x, y, c = OURO) => J.txts.push({ s, x, y, c, t: 0 });
const bolhas = (x, y, n = 1, f = 1) => { for (let i = 0; i < n; i++) J.part.push({ k: 'b', x: x + rnd(-3, 3), y: y + rnd(-3, 3), vx: rnd(-.5, .5) * f, vy: rnd(-.7, .1) * f, t: 0, d: rnd(30, 70) }); };
const faiscas = (x, y, c, n = 8, f = 1.6) => { for (let i = 0; i < n; i++) { const a = rnd(PI2), v = rnd(.3, f); J.part.push({ k: 'f', x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, t: 0, d: rnd(14, 34), c }); } };
const tremer = n => { if (S.op.tremor) J.trem = Math.max(J.trem, n); };
const viu = (k, f) => { if (S.viu[k]) return false; S.viu[k] = 1; f && f(); return true; };

function ferir(d, x, y) {
  const p = J.p; if (p.inv > 0 || J.hp <= 0) return false; if (S.op.calmo) d *= .5; J.hp -= d; p.inv = 90; J.para = 5; tremer(6); som('dano'); J.clarao = 5; faiscas(p.x, p.y, '#ff6050', 10); bolhas(p.x, p.y, 8, 2);
  if (x !== undefined) { const a = Math.atan2(p.y - y, p.x - x); p.vx = Math.cos(a) * 2.6; p.vy = Math.sin(a) * 2.6; p.imp = 0; }
  if (J.hp <= 0) apagar(); return true;
}
function apagar() { J.hp = 0; J.fim = 1; som('implode'); bolhas(J.p.x, J.p.y, 30, 3); faiscas(J.p.x, J.p.y, OURO, 24, 3); tremer(12); }
function resgate() {
  if (J.g) { const g0 = J.g; trocar(cMar, () => { J.fim = 0; J.hp = vidaMax(); J.ar = Math.max(J.ar, arMax() * .6); J.tiros = []; J.g = null; J.quedas = (J.quedas || 0) + 1; J.p.inv = 90; const s = MUNDO.salas[g0.z]; J.p.x = s.x; J.p.y = s.y + 50; J.p.vx = J.p.vy = 0; J.p.imp = 0; J.avisos.length = 0; Som.musica('z' + g0.z); iniciarGuardiao(g0.z, 1); camera(1); }); return; }
  let perdeu = 0; if (!S.op.calmo) { perdeu = Math.floor(J.carga.length / 2); for (let i = 0; i < perdeu; i++) J.carga.splice(rnd(J.carga.length) | 0, 1); }
  irBase(() => perdeu && viu('morte', () => falar(FALAS.morte)));
}

function mover(e, vx, vy, w, h) { // anda e escorrega nas paredes; devolve se bateu
  let b = 0; if (!caixa(MUNDO, e.x + vx, e.y, w, h)) e.x += vx; else b |= 1; if (!caixa(MUNDO, e.x, e.y + vy, w, h)) e.y += vy; else b |= 2; return b;
}
function iluminado(x, y, folga = 0) { if (J.tinta > 0) return false; const p = J.p, d = Math.hypot(x - p.x, y - p.y), L = alcanceLuz(); return d < 26 || (d < L * .9 + folga && Math.abs(difAng(Math.atan2(y - p.y, x - p.x), p.ang)) < .46 && vePonto(MUNDO, p.x, p.y, x, y)); }
const alcanceLuz = () => 84 + nv('luz') * 26;

function pingar() { J.pings.push({ x: J.p.x, y: J.p.y, r: 0, m: 120 + nv('sonar') * 45 }); som('sonar'); J.p.cs = 64; if (J.g) J.g.som = { x: J.p.x, y: J.p.y, n: 1 }; }
function passoPing(q) {
  const a = q.r; q.r += 4.6; const dur = 170 + nv('sonar') * 90, x0 = Math.max(0, Math.floor((q.x - q.r) / T)), x1 = Math.min(LW - 1, Math.floor((q.x + q.r) / T)), y0 = Math.max(0, Math.floor((q.y - q.r) / T)), y1 = Math.min(LH - 1, Math.floor((q.y + q.r) / T));
  for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) { const d = Math.hypot(x * T + 4 - q.x, y * T + 4 - q.y); if (d < q.r && d >= a) { J.eco[y * LW + x] = J.t + dur; marcar(x, y); } }
  for (const e of J.ents) { const d = Math.hypot(e.x - q.x, e.y - q.y); if (d < q.r && d >= a) { e.eco = J.t + dur; if (e.k === 'ser') { const s = ESP[e.i]; if (d < 92 && vePonto(MUNDO, q.x, q.y, e.x, e.y)) catalogar(e.i, e.x, e.y); if (s.m === 'caca' && d < 150) { if (!e.bravo) som('alerta'); e.bravo = 260; e.ax = q.x; e.ay = q.y; } } } }
}
function catalogar(i, x, y) { const s = ESP[i]; if (S.cat[s.id]) return; S.cat[s.id] = 1; S.din += s.p; som('nova'); flut('+' + s.p, x, y - 10); aviso('Nova no diário: ' + s.n + '!', 170); salvar(); }

function atirar() {
  const p = J.p; let a = Math.hypot(I.x, I.y) > .2 ? Math.atan2(I.y, I.x) : p.ang, m = .75, alvo = null; const L = 150;
  const cand = J.ents.filter(e => e.k === 'ser' && ESP[e.i].host); if (J.g && J.g.vivo) cand.push(J.g);
  for (const e of cand) { const d = dist(e, p); if (d > L || (d > 40 && !vePonto(MUNDO, p.x, p.y, e.x, e.y))) continue; const q = Math.abs(difAng(Math.atan2(e.y - p.y, e.x - p.x), a)) + d / 900; if (q < m) { m = q; alvo = e; } }
  J.alvo = alvo; if (alvo) a = Math.atan2(alvo.y - p.y, alvo.x - p.x);
  J.tiros.push({ k: 'arpao', x: p.x + Math.cos(a) * 10, y: p.y + 2 + Math.sin(a) * 8, vx: Math.cos(a) * 5.4, vy: Math.sin(a) * 5.4, t: 0, a }); p.cd = 21; p.vx -= Math.cos(a) * .5; p.vy -= Math.sin(a) * .5; som('arpao');
}
function explodir(x, y, r, meu) {
  som('bomba'); tremer(9); J.para = 4; faiscas(x, y, '#ffb050', 26, 3.4); bolhas(x, y, 18, 3); J.part.push({ k: 'o', x, y, r, t: 0, d: 16 });
  if (dist(J.p, { x, y }) < r) ferir(1, x, y);
  for (const e of J.ents) if (e.k === 'ser' && Math.hypot(e.x - x, e.y - y) < r + 8) bater(e, meu ? 6 : 3);
  if (meu && J.g && Math.hypot(J.g.x - x, J.g.y - y) < r + 26) baterGuardiao(4);
  const cx = Math.floor(x / T), cy = Math.floor(y / T), v = new Set(), fila = [];
  for (let j = -5; j <= 5; j++) for (let i = -5; i <= 5; i++) if (i * i + j * j < 26 && bloco(MUNDO, cx + i, cy + j) === 2) { const q = (cy + j) * LW + cx + i; if (!v.has(q)) { v.add(q); fila.push(q); } }
  if (fila.length) { for (let k = 0; k < fila.length; k++) for (const d of [1, -1, LW, -LW]) { const q = fila[k] + d; if (MUNDO.m[q] === 2 && !v.has(q)) { v.add(q); fila.push(q); } } fila.forEach((q, k) => J.abrindo.push({ q, t: J.t + (k >> 2) })); S.abertos.push(...fila); som('frag'); salvar(); }
}
function bater(e, d) {
  const s = ESP[e.i]; if (!s.host) return false; if (e.morto) return false; if (s.m === 'mina') { e.morto = 1; explodir(e.x, e.y, 34); return true; }
  e.hp -= d; e.br = 5; e.bravo = 300; e.ax = J.p.x; e.ay = J.p.y; e.vx *= .2; e.vy *= .2; som('acerta'); if (e.hp <= 0) { e.morto = 1; som('morre'); faiscas(e.x, e.y, '#fff', 12); bolhas(e.x, e.y, 10, 2); if (rnd() < .6) J.ents.push({ k: 'bolha', x: e.x, y: e.y, solta: 1 }); } return true;
}

function passoSer(e) {
  const s = ESP[e.i], p = J.p, dx = p.x - e.x, dy = p.y - e.y, d = Math.hypot(dx, dy) || 1; e.t++; if (e.br) e.br--; if (e.bravo) e.bravo--; const vx0 = e.vx; let raio = 11;
  const vai = (x, y, v, k = .05) => { const q = Math.hypot(x - e.x, y - e.y) || 1; e.vx += ((x - e.x) / q * v - e.vx) * k; e.vy += ((y - e.y) / q * v - e.vy) * k; };
  const passeia = (r = 40, v = s.v * .6) => vai(e.hx + Math.sin(e.t * .008 + e.fase) * r, e.hy + Math.cos(e.t * .011 + e.fase * 2) * r * .5, v, .03);
  switch (s.m) {
    case 'cardume': if (d < 40 && s.id !== 'vela') { e.vx -= dx / d * .16; e.vy -= dy / d * .16; } else if (s.id === 'vela' && d < 110) vai(p.x + Math.cos(e.fase + e.t * .01) * 26, p.y + Math.sin(e.fase + e.t * .01) * 22, s.v, .04); else vai(e.hx + Math.cos(e.t * .009 + e.hx) * 46 + Math.cos(e.fase) * 12, e.hy + Math.sin(e.t * .013 + e.hx) * 22 + Math.sin(e.fase) * 9, s.v, .05); break;
    case 'calmo': passeia(); break;
    case 'deriva': e.vx = Math.sin(e.t * .01 + e.fase) * .2; e.vy = Math.sin(e.t * .05) * s.v; if (Math.abs(e.y - e.hy) > 24) e.vy = Math.sign(e.hy - e.y) * .3; raio = s.id === 'medusa' ? 15 : 9; break;
    case 'fixo': e.vx = e.vy = 0; break;
    case 'caca': { raio = s.id === 'tubarao' ? 14 : 10; const ve = d < 78 && vePonto(MUNDO, e.x, e.y, p.x, p.y) && (s.id !== 'lancinha' || Math.hypot(p.vx, p.vy) > 1); if (ve) { if (!e.bravo) som('alerta'); e.bravo = Math.max(e.bravo, 120); e.ax = p.x; e.ay = p.y; } if (e.bravo) { const c = e.t % 150; vai(e.ax, e.ay, c < 90 ? s.v : c < 110 ? .15 : s.v * 1.7, .06); if (Math.hypot(e.ax - e.x, e.ay - e.y) < 8 && !ve) e.bravo = 0; } else passeia(50); break; }
    case 'toca': { if (e.bote) { e.bote--; const k = e.bote > 44 ? 0 : e.bote > 22 ? (44 - e.bote) / 22 : e.bote / 22; e.x = e.hx + e.bx * 46 * k; e.y = e.hy + e.by * 46 * k; if (!e.bote) e.t = 0; } else if (d < 58 && e.t > 90) { e.bote = 62; e.bx = dx / d; e.by = dy / d; e.dir = Math.sign(dx) || 1; som('alerta'); } if (d < raio && ferir(1, e.x, e.y)) e.bote = Math.min(e.bote || 0, 20); return; }
    case 'mina': if (e.on) { if (e.on % 14 === 0) som('bipe', 1.2); if (!--e.on && !e.morto) { e.morto = 1; explodir(e.x, e.y, 36); } } else if (d < 34) { e.on = 58; som('bipe'); } e.vx = 0; e.vy = Math.sin(e.t * .03) * .08; e.y += e.vy; return;
    case 'choque': passeia(50); if (d < 100) vai(p.x, p.y, s.v, .03); { const c = e.t % 220; e.choque = c > 170 ? c - 170 : 0; if (c === 195) { som('choque'); if (d < 42) ferir(1, e.x, e.y); } } break;
    case 'isca': raio = 14; if (e.bravo) { const c = e.bravo; vai(p.x, p.y, c > 200 ? s.v : s.v * .45, .07); e.revelado = 1; } else { passeia(10, .12); if (d < 44) { e.bravo = 260; som('ruge'); } } break;
    case 'tinta': raio = 11; { const lon = d < 120; if (lon) { vai(p.x - dx / d * 70, p.y - dy / d * 50, s.v, .04); if (e.t % 190 === 0 && vePonto(MUNDO, e.x, e.y, p.x, p.y)) { J.tiros.push({ k: 'tinta', x: e.x, y: e.y, vx: dx / d * 1.7, vy: dy / d * 1.7, t: 0, ini: 1 }); som('bolha', .5); } } else passeia(); } break;
    case 'sombra': raio = 12; { const l = iluminado(e.x, e.y, 6); e.luz = l; if (l) { e.vx *= .7; e.vy *= .7; } else if (d < 170) vai(p.x, p.y, s.v, .05); else passeia(); } break;
  }
  const b = mover(e, e.vx, e.vy, 5, 4); if (b & 1) e.vx *= -.6; if (b & 2) e.vy *= -.6; if (Math.abs(e.vx) > .12) e.dir = e.vx > 0 ? 1 : -1; void vx0;
  if (s.host && d < raio + 5 && !e.br && ferir(1, e.x, e.y)) { e.vx = -dx / d * 2; e.vy = -dy / d * 2; e.bravo = 0; }
}

function pegar(e) {
  const p = J.p; if (e.k === 'tes') { if (J.carga.length >= cabe()) { if (!J.cheio) { som('cheio'); aviso('Porão cheio! Hora de vender.'); } J.cheio = 60; return; } J.carga.push(e.t); e.morto = 1; const q = TES[e.t]; som('pega', q.raro ? 1.3 : 1); flut(q.n, e.x, e.y - 6, q.raro ? '#ffd27a' : '#fff'); faiscas(e.x, e.y, q.raro ? OURO : '#fff', q.raro ? 12 : 5); viu('volta', () => aviso('Volte à superfície para vender. O ar não dura!', 260)); }
  else if (e.k === 'bolha') { if (J.ar > arMax() - 2) return; J.ar = Math.min(arMax(), J.ar + 14 + nv('ar') * 4); e.morto = 1; som('bolha'); bolhas(e.x, e.y, 8); flut('+ar', e.x, e.y - 6, '#bff4ff'); }
  else if (e.k === 'garrafa') { e.morto = 1; S.gar.push(e.n); salvar(); som('garrafa'); faiscas(e.x, e.y, '#80c8b0', 16); lerCarta(e.n); }
  else if (e.k === 'frag') { e.morto = 1; S.frag[e.z] = 1; som('frag'); J.para = 10; faiscas(e.x, e.y, OURO, 40, 3); J.clarao = 14; J.hp = vidaMax(); J.ar = arMax(); guardarMapa(); salvar(); aviso('Caco da lente ' + S.frag.reduce((a, b) => a + b) + ' de 5', 240); falar(FALAS['f' + e.z]); }
  void p;
}

const cMar = {
  passo() {
    if (I.ap.pausa) return menuPausa(); if (J.para > 0) { J.para--; return; } J.t++; const p = J.p;
    if (J.trem > 0) J.trem -= .5; if (J.tinta > 0) J.tinta--; if (J.clarao > 0) J.clarao--; if (J.cheio) J.cheio--; if (J.cartao > 0) J.cartao--;
    if (J.fim) { if (++J.fim === 70) resgate(); } else passoSub();
    const z = zonaDe(p.y); if (z !== J.zona && !J.g) { J.zona = z; J.cartao = 150; Som.musica('z' + z); if (z && FALAS['z' + z]) viu('z' + z, () => falar(FALAS['z' + z])); }
    for (const q of J.pings) passoPing(q); J.pings = J.pings.filter(q => q.r < q.m);
    for (const e of J.ents) { if (Math.abs(e.x - p.x) > 260 || Math.abs(e.y - p.y) > 200) { continue; } if (e.k === 'ser') { passoSer(e); continue; } if (e.solta) { e.y -= .12; e.solta++; if (e.solta > 600) e.morto = 1; } const d = dist(e, p); if (e.k === 'tes' && d < 26 && J.carga.length < cabe()) { e.x += (p.x - e.x) * .12; e.y += (p.y - e.y) * .12; } if (e.k === 'frag') e.y += Math.sin(J.t * .05) * .1; if (d < 13 && !J.fim) pegar(e); }
    passoTiros(); if (J.g) passoGuardiao(); else if (!J.fim) { const zz = zonaDe(p.y), s = MUNDO.salas[zz]; if (!S.frag[zz] && !J.ents.some(e => e.k === 'frag') && ((p.x - s.x) / (s.rx * .72)) ** 2 + ((p.y - s.y) / (s.ry * .75)) ** 2 < 1) iniciarGuardiao(zz); }
    J.ents = J.ents.filter(e => !e.morto); for (const a of J.abrindo) if (a.t <= J.t) { MUNDO.m[a.q] = 0; const x = a.q % LW, y = Math.floor(a.q / LW); a.ok = 1; bolhas(x * T + 4, y * T + 4, 1); for (let j = -3; j <= 3; j++) for (let i = -3; i <= 3; i++) if (x + i >= 0 && x + i < LW && y + j >= 0 && y + j < LH) { const zz = zonaDe((y + j) * T); if (_tz[zz]) pintarBloco(MUNDO, _tz[zz], zz, x + i, y + j - zz * ZH); } } J.abrindo = J.abrindo.filter(a => !a.ok);
    for (const q of J.part) { q.t++; q.x += q.vx || 0; q.y += q.vy || 0; if (q.k === 'b') { q.vy -= .012; q.vx *= .97; } else if (q.k === 'f') { q.vx *= .94; q.vy *= .94; } } J.part = J.part.filter(q => q.t < q.d); if (J.part.length > 260) J.part.splice(0, J.part.length - 260);
    for (const q of J.txts) { q.t++; q.y -= .35; } J.txts = J.txts.filter(q => q.t < 60); if (J.avisos[0] && --J.avisos[0].d <= 0) J.avisos.shift(); tutorial(); camera(0);
  },
  des: () => desMar(),
};
function passoSub() {
  const p = J.p, v = 1.25 + nv('motor') * .22; for (const k of ['inv', 'cd', 'cs', 'ci', 'imp']) if (p[k] > 0) p[k]--;
  if (p.imp > 0) { bolhas(p.x - p.dir * 12, p.y, 1); } else { const m = Math.hypot(I.x, I.y); p.vx += (I.x * v - p.vx) * (m > .1 ? .09 : .04); p.vy += (I.y * v - p.vy) * (m > .1 ? .09 : .04); if (m > .2) { p.ang += difAng(Math.atan2(I.y, I.x), p.ang) * .14; if (Math.abs(I.x) > .2) p.dir = I.x > 0 ? 1 : -1; } }
  if (I.seg.a && J.alvo && !J.alvo.morto && J.alvo.vivo !== 0 && dist(J.alvo, p) < 170) { p.ang += difAng(Math.atan2(J.alvo.y - p.y, J.alvo.x - p.x), p.ang) * .3; p.dir = J.alvo.x > p.x ? 1 : -1; } // atirar mantém a mira e a luz no alvo
  if (I.ap.d && p.ci <= 0 && !p.imp) { const a = Math.hypot(I.x, I.y) > .2 ? Math.atan2(I.y, I.x) : p.dir > 0 ? 0 : Math.PI; p.vx = Math.cos(a) * 4.2; p.vy = Math.sin(a) * 4.2; p.imp = 14; p.inv = Math.max(p.inv, 16); p.ci = 62 - nv('motor') * 10; som('impulso'); bolhas(p.x, p.y, 10, 2); }
  const b = mover(p, p.vx, p.vy, 8, 6); if (b & 1) p.vx *= -.2; if (b & 2) p.vy *= -.2; if (p.y < 6) { p.y = 6; p.vy = Math.max(0, p.vy); }
  if (J.t % 26 === 0 && Math.hypot(p.vx, p.vy) > .4) bolhas(p.x - p.dir * 13, p.y, 1); if (J.t % 12 === 0) for (let j = -7; j <= 7; j += 2) for (let i = -9; i <= 9; i += 2) marcar(Math.floor(p.x / T) + i, Math.max(0, Math.floor(p.y / T) + j));
  // pontos de parada
  J.perto = null; if (!J.g) { if (dist(p, { x: DOCA.x + 6, y: DOCA.y + 6 }) < 30) J.perto = { k: 'doca' }; for (const e of MUNDO.est) if (dist(p, e) < 26) { J.perto = { k: 'est', e }; if (!S.est.includes(e.z)) { S.est.push(e.z); S.est.sort(); som('nova'); guardarMapa(); salvar(); viu('est', () => falar(FALAS.est)); } if (J.ar < arMax()) J.ar = Math.min(arMax(), J.ar + 1.2); if (J.hp < vidaMax() && J.t % 20 === 0) { J.hp = Math.min(vidaMax(), J.hp + 1); som('bolha', 1.4); } J.bombas = nv('bomba') * 2; } }
  if (I.ap.b) { if (J.perto && (J.perto.k === 'est' || J.t > 30)) return J.perto.k === 'doca' ? irBase() : menuEstacao(J.perto.e); if (p.cs <= 0) pingar(); }
  if (I.seg.a && p.cd <= 0) atirar();
  if (I.ap.c) { if (!nv('bomba')) { som('nao'); aviso('Sem bombas. A Ivone vende na oficina.'); } else if (J.bombas > 0) { J.bombas--; J.tiros.push({ k: 'bomba', x: p.x, y: p.y + 4, vx: p.vx * .3, vy: .4, t: 0 }); som('bipe'); } else { som('nao'); aviso('Acabaram as bombas desta descida.'); } }
  // ar e pressão
  if (p.y < 24) J.ar = Math.min(arMax(), J.ar + 1); else if (!J.g && !(J.perto && J.perto.k === 'est')) { const a = J.ar; J.ar -= (S.op.calmo ? .55 : 1) / 60; if (a > 20 && J.ar <= 20) { som('alerta'); aviso('Pouco ar! Siga a seta.', 220); } if (J.ar < 12 && J.t % 60 === 0) som('bipe', .8); if (J.ar <= 0) { J.ar = 0; if (J.t % 100 === 0) { p.inv = 0; ferir(1); } } }
  const lf = limiteFundo(); J.press = p.y > lf; if (J.press) { p.vy -= .05; if (J.t % 45 === 0) som('bipe', .5); if (J.t % 110 === 0) { p.inv = 0; ferir(1); } aviso('Pressão demais! Este casco aguenta ' + (nv('casco') + 1) * ZH + ' m.', 120); }
}
function passoTiros() {
  const p = J.p; for (const f of J.tiros) {
    f.t++; f.x += f.vx; f.y += f.vy;
    if (f.k === 'arpao') { if (f.t > 27) f.morto = 1; if (duro(MUNDO, f.x, f.y)) { f.morto = 1; som('tink', .7); faiscas(f.x, f.y, '#fff', 3); } for (const e of J.ents) if (!f.morto && e.k === 'ser' && ESP[e.i].host && Math.abs(e.x - f.x) < 13 && Math.abs(e.y - f.y) < 10 && bater(e, FORCA[nv('arpao')])) { f.morto = 1; faiscas(f.x, f.y, '#fff', 5); } if (!f.morto && J.g && J.g.vivo && tocaGuardiao(f.x, f.y)) { f.morto = 1; faiscas(f.x, f.y, '#fff', 5); baterGuardiao(FORCA[nv('arpao')]); } }
    else if (f.k === 'bomba') { f.vx *= .95; if (duro(MUNDO, f.x, f.y + 5)) f.vy = 0; if (duro(MUNDO, f.x + Math.sign(f.vx) * 5, f.y)) f.vx = 0; if (f.t % 15 === 0) som('bipe', 1 + f.t / 80); if (f.t > 66) { f.morto = 1; explodir(f.x, f.y, 40, 1); } }
    else { if (f.g) f.vy += f.g; if (f.t > (f.d || 170)) f.morto = 1; if (!f.passa && duro(MUNDO, f.x, f.y)) f.morto = 1; if (Math.hypot(f.x - p.x, f.y - p.y) < (f.r || 5) + 6 && !J.fim) { if (f.k === 'tinta') { if (p.inv <= 0) { J.tinta = 200; ferir(f.ini ? .5 : 1, f.x, f.y); } f.morto = 1; } else if (ferir(1, f.x, f.y)) f.morto = f.fica ? 0 : 1; } if (f.morto) faiscas(f.x, f.y, f.c || '#fff', 3); }
  } J.tiros = J.tiros.filter(f => !f.morto);
}
function tutorial() {
  if (S.tut >= 5 || J.g || J.avisos.length || DLG) return; const p = J.p, n = S.tut || 0; J.tt = (J.tt || 0) + 1;
  if (n === 0 && J.tt > 40) { aviso(dica('Mova o submarino com {mover}.'), 200); S.tut = 1; J.tt = 0; } else if (n === 1 && J.tt > 60 && p.y > 40) { aviso(dica('{b}: sonar. O eco mostra o que a luz não mostra.'), 260); S.tut = 2; J.tt = 0; } else if (n === 2 && J.tt > 60 && J.pings.length) { S.tut = 3; J.tt = 0; aviso('O sonar também registra bichos no diário. Cada um vale moedas!', 260); }
  else if (n === 3 && J.tt > 120) { aviso(dica('{a}: arpão.  {d}: impulso, atravessa perigos.'), 280); S.tut = 4; J.tt = 0; } else if (n === 4 && J.tt > 500) { aviso(dica('O mapa fica na pausa. Os cacos aparecem como {b}.').replace(dica('{b}'), 'losangos'), 240); S.tut = 5; }
}
function camera(ja) { const c = J.cam, p = J.p; let x = p.x - W / 2 + Math.cos(p.ang) * 26, y = p.y - H / 2 + Math.sin(p.ang) * 18; if (J.g) { const s = MUNDO.salas[J.g.z]; x = s.x - W / 2 + (p.x - s.x) * .12; y = s.y - H / 2 + (p.y - s.y) * .12; } x = lim(x, 0, LW * T - W); y = lim(y, -84, LH * T - H); const k = ja ? 1 : .07; c.x += (x - c.x) * k; c.y += (y - c.y) * k; }

// ---------- desenho ----------
function desC(sp, x, y, { v = 0, br = 0, al = 1, s = 1 } = {}) { g.globalAlpha = al; g.drawImage(br ? (v ? sp.bf : sp.b) : v ? sp.f : sp.c, ri(x - sp.w * s / 2), ri(y - sp.h * s / 2), ri(sp.w * s), ri(sp.h * s)); g.globalAlpha = 1; }
const _esc = novaTela(W, H), gx = _esc.getContext('2d');
const furo = (c, x, y) => gx.drawImage(c, ri(x - c.width / 2), ri(y - c.height / 2));
function desMar() {
  const c = { x: ri(J.cam.x + (J.trem > 0 ? rnd(-J.trem, J.trem) * .5 : 0)), y: ri(J.cam.y + (J.trem > 0 ? rnd(-J.trem, J.trem) * .5 : 0)) }, p = J.p, zp = ZH * T, zs = new Set([zonaDe(c.y), zonaDe(c.y + H)]);
  if (c.y < 0) desSuperficie(-c.x, -c.y);
  for (const z of zs) { const Y = z * zp - c.y; if (!_ag[z]) { _ag[z] = criarAgua(z); _lg[z] = criarLonge(z); } const a = Math.max(0, -Y), h = Math.min(zp - a, H - Math.max(0, Y)); if (h <= 0) continue; for (let x = 0; x < W; x += 16) g.drawImage(_ag[z], 0, a, 16, h, x, Math.max(0, Y), 16, h);
    g.save(); g.beginPath(); g.rect(0, Math.max(0, Y) + (z ? 0 : 30 - Math.min(30, Math.max(0, c.y))), W, h); g.clip(); const ox = -((c.x * .4 | 0) % 480), oy = -(((c.y * .4 | 0) % 320) + 320) % 320; for (let x = ox; x < W; x += 480) for (let y = oy; y < H; y += 320) g.drawImage(_lg[z], x, y); g.restore();
    if (z === 0) { for (let i = 0; i < 7; i++) { const x = ((i * 97 - c.x * .7) % 420 + 420) % 420 - 50; g.fillStyle = 'rgba(210,255,240,.07)'; for (let k = 0; k < 150; k += 3) g.fillRect(ri(x - k * .4), Math.max(0, Y) + k, 14 + (i % 3) * 8, 3); } for (let x = 0; x < W; x += 2) { const y = Math.sin((x + c.x) * .06 + J.t * .04) * 1.6 + Y; if (y > -3) { ret(x, y - 1, 2, 2, '#d8fff4'); ret(x, y + 1, 2, 1, '#7cd8d0'); } } }
    if (!_tz[z]) _tz[z] = pintarZona(MUNDO, z); g.drawImage(_tz[z], c.x, a, W, h, 0, Math.max(0, Y), W, h); }
  g.save(); g.translate(-c.x, -c.y); const dentro = (e, m = 40) => e.x > c.x - m && e.x < c.x + W + m && e.y > c.y - m && e.y < c.y + H + m, t = J.t, luzes = [];
  for (const e of MUNDO.est) if (dentro(e)) { const on = S.est.includes(e.z) ? 1 : 0; desC(SP.est[on], e.x, e.y + 4); if (on) luzes.push([e.x, e.y, 48]); }
  if (c.y < 60) { ret(DOCA.x - 34, 3, 30, 3, '#785058'); ret(DOCA.x - 34, 2, 30, 1, '#e8c088'); ret(DOCA.x - 14, 5, 3, 22, '#785058'); }
  for (const e of J.ents) { if (!dentro(e)) continue; const b = Math.sin(t * .05 + e.x) * 1.5;
    if (e.k === 'tes') { desC(SP[e.t], e.x, e.y + b); if ((t + (e.x | 0)) % 90 < 8) { ret(e.x + 3, e.y - 4 + b, 1, 3, '#fff'); ret(e.x + 2, e.y - 3 + b, 3, 1, '#fff'); } }
    else if (e.k === 'garrafa') { desC(SP.garrafa, e.x, e.y + b); luzes.push([e.x, e.y, 20]); } else if (e.k === 'frag') { desC(SP.frag[t >> 4 & 1], e.x, e.y); luzes.push([e.x, e.y, 60 + b * 2]); }
    else if (e.k === 'bolha') { for (let r = 0; r < 3; r++) { const y = e.y + 6 - ((t * .3 + r * 7 + e.x) % 20), x = e.x + Math.sin(t * .06 + r * 2) * 4, w = 4 + r; g.strokeStyle = '#bff4ff'; g.strokeRect(ri(x - w / 2) + .5, ri(y - w / 2) + .5, w, w); ret(x - w / 2 + 2, y - w / 2 + 2, 1, 1, '#fff'); } luzes.push([e.x, e.y, 14]); } else desSer(e, luzes); }
  if (J.g) desGuardiao(luzes); for (const f of J.tiros) desTiro(f, luzes);
  if (!J.fim && !(p.inv > 0 && !p.imp && (t >> 2) % 2)) { const s = Math.sin(t * .05) * .8; desC(SP.sub[Math.hypot(p.vx, p.vy) > .3 ? t >> 2 & 1 : t >> 4 & 1], p.x - p.dir, p.y - 2 + s, { v: p.dir < 0, br: p.imp > 8 }); }
  for (const q of J.part) { if (q.k === 'b') ret(q.x, q.y, 2, 2, '#c8f4ff'); else if (q.k === 'f') { ret(q.x, q.y, q.t < q.d / 2 ? 2 : 1, q.t < q.d / 2 ? 2 : 1, q.c); } else { g.strokeStyle = '#fff'; g.lineWidth = 3; g.beginPath(); g.arc(q.x, q.y, q.r * (q.t / q.d), 0, PI2); g.stroke(); g.lineWidth = 1; luzes.push([q.x, q.y, 70]); } }
  g.restore();
  // escuridão
  const f = lim(p.y / zp - .5, 0, NZ - 1.001), i = Math.floor(f), k = f - i; let e = ZONAS[i].esc + ((ZONAS[i + 1] || ZONAS[i]).esc - ZONAS[i].esc) * k; if (J.g && J.g.z === 4) e = 1; if (J.tinta > 0) e = Math.max(e, .97); J.escuro = e;
  if (e > .02) { gx.globalCompositeOperation = 'source-over'; gx.globalAlpha = 1; gx.clearRect(0, 0, W, H); gx.globalAlpha = e; gx.fillStyle = '#03040c'; const topo = Math.max(0, -c.y); gx.fillRect(0, topo, W, H); gx.globalAlpha = 1; gx.globalCompositeOperation = 'destination-out'; if (!J.fim) { const tin = J.tinta > 0; furo(luzRedonda(tin ? 26 : 40), p.x - c.x, p.y - c.y); if (!tin) furo(luzCone(alcanceLuz(), p.ang), p.x - c.x + Math.cos(p.ang) * 6, p.y - c.y + Math.sin(p.ang) * 4); } for (const [x, y, r] of luzes) furo(luzRedonda(r), x - c.x, y - c.y); g.drawImage(_esc, 0, 0); }
  desEco(c); g.save(); g.translate(-c.x, -c.y); for (const q of J.txts) txt(q.s, q.x, q.y, q.c, { al: .5, o: TINTA }); if (J.perto && !J.fim) { const o = J.perto.k === 'doca' ? { x: DOCA.x + 6, y: DOCA.y + 26 } : { x: J.perto.e.x, y: J.perto.e.y - 26 }; txt(dica('{b}: ') + (J.perto.k === 'doca' ? 'voltar ao farol' : 'estação'), o.x, o.y, OURO, { al: .5, o: TINTA }); } g.restore();
  if (J.clarao > 0 && S.op.flash) { g.globalAlpha = J.clarao / 30; ret(0, 0, W, H, '#fff'); g.globalAlpha = 1; } desHud(c);
}
function desEco(c) {
  const t = J.t, z0 = zonaDe(J.p.y), cor = ZONAS[z0].eco, forte = J.escuro > .4 ? 1 : .55, m = MUNDO.m; g.fillStyle = cor;
  for (let y = Math.max(1, Math.floor(c.y / T)); y <= Math.min(LH - 2, Math.floor((c.y + H) / T)); y++) for (let x = Math.max(1, Math.floor(c.x / T)); x <= Math.min(LW - 2, Math.floor((c.x + W) / T)); x++) { const i = y * LW + x, r = J.eco[i] - t; if (r <= 0 || !m[i]) continue; const U = !m[i - LW], D = !m[i + LW], L = !m[i - 1], R1 = !m[i + 1]; if (!(U || D || L || R1)) continue; g.globalAlpha = forte * (r > 90 ? .85 : r > 45 ? .55 : .25); const X = x * T - c.x, Y = y * T - c.y; if (U) g.fillRect(X, Y, 8, 1); if (D) g.fillRect(X, Y + 7, 8, 1); if (L) g.fillRect(X, Y, 1, 8); if (R1) g.fillRect(X + 7, Y, 1, 8); if (m[i] === 2) { g.fillRect(X + 2, Y + 3, 4, 1); g.fillRect(X + 4, Y + 2, 1, 4); } }
  for (const e of J.ents) { const r = (e.eco || 0) - t; if (r <= 0) continue; const X = e.x - c.x, Y = e.y - c.y; if (X < -9 || Y < -9 || X > W + 9 || Y > H + 9) continue; g.globalAlpha = r > 90 ? 1 : r > 45 ? .6 : .3; const h = e.k === 'ser', k = h ? (ESP[e.i].host ? '#ff5a50' : '#a0ffd0') : e.k === 'tes' ? OURO : e.k === 'garrafa' ? '#d8f8e8' : e.k === 'frag' ? '#fff' : '#90e0ff'; const n = 3 + (t >> 3) % 2; ret(X - n, Y - n, 2, 1, k); ret(X - n, Y - n, 1, 2, k); ret(X + n - 1, Y - n, 2, 1, k); ret(X + n, Y - n, 1, 2, k); ret(X - n, Y + n, 2, 1, k); ret(X - n, Y + n - 1, 1, 2, k); ret(X + n - 1, Y + n, 2, 1, k); ret(X + n, Y + n - 1, 1, 2, k); ret(X, Y, 1, 1, k); }
  for (const q of J.pings) { g.globalAlpha = lim(1 - q.r / q.m, .1, .9); g.fillStyle = cor; const n = Math.ceil(q.r * 1.1); for (let i = 0; i < n; i++) { const a = i / n * PI2; g.fillRect(ri(q.x - c.x + Math.cos(a) * q.r), ri(q.y - c.y + Math.sin(a) * q.r), 2, 2); } } g.globalAlpha = 1;
}
function desSer(e, luzes) {
  const s = ESP[e.i], t = J.t, q = SP[s.id][(e.t >> (s.v > 1 ? 3 : 4)) & 1], o = { v: e.dir < 0, br: e.br > 0 };
  if (s.luz) luzes.push([e.x, e.y, s.luz + Math.sin(t * .05 + e.x) * 2]); if (s.m === 'mina') { ret(e.x, e.y + 8, 1, 30, '#505880'); if (e.on && e.on % 10 < 5) { o.br = 1; } luzes.push([e.x, e.y, e.on ? 18 : 6]); }
  if (s.m === 'toca' && !e.bote) o.al = .8; if (s.m === 'isca') luzes.push([e.x + e.dir * 14, e.y - 9, 12]); if (s.m === 'sombra') luzes.push([e.x - 4 * e.dir, e.y - 3, 4], [e.x + 4, e.y - 3, 4]); if (e.bravo && s.m === 'caca') luzes.push([e.x + e.dir * 10, e.y - 1, 6]);
  if (e.choque) { const r = e.choque < 25 ? 8 + e.choque * .8 : 42; g.strokeStyle = e.choque < 25 ? '#ffd27a' : '#fff'; g.beginPath(); for (let i = 0; i <= 14; i++) { const a = i / 14 * PI2, k = r + rnd(-4, 4); g.lineTo(e.x + Math.cos(a) * k, e.y + Math.sin(a) * k); } g.stroke(); luzes.push([e.x, e.y, r + 6]); } desC(q, e.x + (s.m === 'sombra' && !e.luz ? rnd(-.6, .6) : 0), e.y, o); if (e.bravo > 0 && s.m === 'caca') txt('!', e.x, e.y - 20, '#ff5a50', { al: .5, o: TINTA });
}
function desTiro(f, luzes) {
  if (f.k === 'arpao') { const x = f.x - Math.cos(f.a) * 12, y = f.y - Math.sin(f.a) * 12; g.fillStyle = '#b8c4dc'; for (let i = 0; i < 12; i++) { g.fillStyle = i > 8 ? '#fff' : '#a8b8d8'; g.fillRect(ri(x + Math.cos(f.a) * i), ri(y + Math.sin(f.a) * i), i > 8 ? 2 : 1, i > 8 ? 2 : 1); } }
  else if (f.k === 'bomba') { ret(f.x - 3, f.y - 3, 7, 7, '#1c2248'); ret(f.x - 2, f.y - 4, 5, 9, '#30386a'); ret(f.x - 1, f.y - 2, 2, 2, f.t % 12 < 6 ? '#ff5040' : '#6a1e48'); luzes.push([f.x, f.y, 14]); }
  else { const r = f.r || 4; g.fillStyle = f.k === 'tinta' ? '#1c1030' : f.c || '#fff6c8'; g.fillRect(ri(f.x - r), ri(f.y - r + 1), r * 2, r * 2 - 2); g.fillRect(ri(f.x - r + 1), ri(f.y - r), r * 2 - 2, r * 2); ret(f.x - r / 2, f.y - r / 2, 2, 2, f.k === 'tinta' ? '#b070d8' : '#fff'); luzes.push([f.x, f.y, r * 3 + 4]); }
}
function desHud(c) {
  const m = vidaMax(), t = J.t; for (let i = 0; i < m; i++) { const s = SP.coracao[i < Math.ceil(J.hp) ? 1 : 0]; g.globalAlpha = i === Math.ceil(J.hp) - 1 && J.hp % 1 ? .6 : 1; g.drawImage(s.c, 5 + i * 11, 4); } g.globalAlpha = 1;
  const k = J.ar / arMax(), w = 60 + nv('ar') * 8, baixo = J.ar < 20; ret(5, 17, w + 4, 8, TINTA); ret(6, 18, w + 2, 6, '#1c2a4c'); ret(7, 19, w * k, 4, baixo && t % 30 < 15 ? '#fff' : baixo ? '#ee5a4f' : '#7cc4ec'); ret(7, 19, w * k, 1, baixo ? '#ffab8f' : '#d4f4ff'); txt('AR', w + 13, 17, baixo ? '#ff8070' : '#d4f4ff', { o: TINTA });
  g.drawImage(SP.moeda.c, 4, 27); txt(J.carga.length + '/' + cabe(), 17, 29, J.carga.length >= cabe() ? '#ff9c50' : '#fff', { o: TINTA }); if (nv('bomba')) { ret(47, 30, 6, 6, '#ee5a4f'); ret(49, 28, 2, 2, OURO); txt(J.bombas, 56, 29, '#fff', { o: TINTA }); }
  const dm = Math.max(0, ri(J.p.y / T)); txt(dm + ' m', W - (TOQUE ? 44 : 6), 6, J.press ? '#ff5a50' : '#fff', { al: 1, o: TINTA });
  if (!J.g && (J.ar < arMax() * .3 || J.carga.length >= cabe())) { let b = { x: DOCA.x, y: DOCA.y }, d = dist(J.p, b); for (const e of MUNDO.est) if (S.est.includes(e.z) && dist(J.p, e) < d) { d = dist(J.p, e); b = e; } if (d > 70) { const a = Math.atan2(b.y - J.p.y, b.x - J.p.x), X = J.p.x - c.x + Math.cos(a) * 30, Y = J.p.y - c.y + Math.sin(a) * 30; g.fillStyle = t % 40 < 28 ? OURO : '#fff'; for (let i = 0; i < 7; i++) for (let j = -i; j <= i; j++) g.fillRect(ri(X - Math.cos(a) * i - Math.sin(a) * j * .6), ri(Y - Math.sin(a) * i + Math.cos(a) * j * .6), 1, 1); } }
  if (J.cartao > 0 && !J.g) { const z = J.zona, q = J.cartao; g.globalAlpha = lim(Math.min(q, 150 - q) / 25, 0, 1); txt(ZONAS[z].n, W / 2, 48, '#fff', { al: .5, z: 2, o: TINTA }); txt(z * ZH + ' a ' + (z + 1) * ZH + ' metros', W / 2, 68, ZONAS[z].eco, { al: .5, o: TINTA }); g.globalAlpha = 1; }
  if (J.g && J.g.vivo) { const q = J.g, l = 150; txt(q.z === 4 ? 'O MEDO DELA' : ESP[20 + q.z].n, W / 2, H - 24, '#fff', { al: .5, o: TINTA }); ret(W / 2 - l / 2 - 2, H - 12, l + 4, 7, TINTA); ret(W / 2 - l / 2, H - 10, l, 3, '#3c1a3c'); ret(W / 2 - l / 2, H - 10, l * lim(q.hp / q.max, 0, 1), 3, q.z === 4 ? '#8cf4e4' : '#ee5a4f'); }
  if (J.avisos[0]) { const l = quebrar(J.avisos[0].s, 200), h = l.length * 11 + 9, w2 = Math.max(...l.map(larguraTxt)) + 18, y = J.g ? 40 : H - h - (TOQUE ? 40 : 14); painel(W / 2 - w2 / 2, y, w2, h); l.forEach((s, i) => txt(s, W / 2, y + 6 + i * 11, '#fff', { al: .5 })); }
}
