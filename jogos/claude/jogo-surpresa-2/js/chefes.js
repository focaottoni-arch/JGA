// Guardiões. J.g = { z, x, y, hp, max, est, t, aberto (pode ser ferido), vivo }
const GVIDA = [11, 24, 30, 46, 100];
function iniciarGuardiao(z, denovo) {
  const s = MUNDO.salas[z]; J.g = { z, x: s.x, y: s.y - 30, hp: GVIDA[z], max: GVIDA[z], est: 'entra', t: 0, vivo: 1, n: 0, vx: 0, vy: 0, br: 0, aberto: 0, tent: [], dir: -1, sombra: [], cic: 0 };
  if (z === 1) J.g.y = s.y + s.ry - 34; if (denovo) J.g.hp *= Math.max(.6, 1 - J.quedas * .1); J.tiros = []; J.ents = J.ents.filter(e => !(e.k === 'ser' && Math.abs(e.x - s.x) < s.rx && Math.abs(e.y - s.y) < s.ry));
  som('ruge'); tremer(8); Som.musica('chefe'); if (!denovo) falar(FALAS['g' + z]);
}
function tocaGuardiao(x, y) { const c = J.g, r = [c.cheio ? 32 : 19, 34, 28, 34, 27][c.z], ry = [c.cheio ? 32 : 15, 30, 26, 17, 25][c.z]; return ((x - c.x) / r) ** 2 + ((y - c.y) / ry) ** 2 < 1; }
function baterGuardiao(d) {
  const c = J.g; if (!c.vivo || c.est === 'entra') return; if (c.z === 4) { som('tink', .4); if (!c.dica) { c.dica = 1; aviso(dica('O arpão só assusta. Mas segurar {a} mantém a luz nela!'), 260); } return; }
  if (!c.aberto) { som('tink'); if (++c.tk % 4 === 0) aviso('Agora não fura. Espere a brecha!', 110); c.tk = c.tk || 1; return; } c.hp -= d; c.br = 5; som('acerta', .7); tremer(2); if (c.hp <= 0) vencerGuardiao();
}
function vencerGuardiao() { const c = J.g; c.vivo = 0; c.est = 'morre'; c.t = 0; J.tiros = []; c.tent = []; J.para = 14; som('morre', .5); tremer(12); J.clarao = 12; J.quedas = 0; catalogar(20 + c.z, c.x, c.y); }
const irG = (c, e) => { c.est = e; c.t = 0; };
const dentroSala = (o, s, f = 1) => ((o.x - s.x) / (s.rx * f)) ** 2 + ((o.y - s.y) / (s.ry * f)) ** 2;
const segura = (o, s, f) => { const d = dentroSala(o, s, f); if (d <= 1) return false; const k = 1 / Math.sqrt(d); o.x = s.x + (o.x - s.x) * k; o.y = s.y + (o.y - s.y) * k; return true; };
const tiroG = (x, y, a, v, o = {}) => J.tiros.push({ k: 'g', x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, t: 0, passa: 1, d: 190, ...o });
function passoGuardiao() {
  const c = J.g, p = J.p, s = MUNDO.salas[c.z], t = ++c.t, r = c.hp < c.max * .5; if (c.br) c.br--; if (!J.fim && c.est !== 'morre') segura(p, s, .93);
  J.tiros = J.tiros.filter(f => f.k !== 'g' || dentroSala(f, s, 1.05) < 1); const a = Math.atan2(p.y - c.y, p.x - c.x), d = dist(p, c), toque = m => { if (d < m && c.vivo && !J.fim) ferir(1, c.x, c.y); };
  if (c.est === 'entra') { if (t > 80) irG(c, ['nada', 'anda', 'espera', 'ronda', 'vaga'][c.z]); return; }
  if (c.est === 'morre') { c.x += rnd(-1, 1); if (t % 9 === 0) { faiscas(c.x + rnd(-24, 24), c.y + rnd(-20, 20), OURO, 8, 2.4); bolhas(c.x, c.y, 4, 2); som('acerta', .5); } if (t > 90) { J.g = null; Som.musica('z' + c.z); if (c.z < 4) J.ents.push({ k: 'frag', z: c.z, x: s.x, y: s.y, morto: 0 }); else calmou(); } return; }
  if (c.z === 0) {
    if (c.est === 'nada') { c.cheio = 0; c.aberto = 1; c.vx += (Math.cos(a) * .85 - c.vx) * .04; c.vy += (Math.sin(a) * .85 - c.vy) * .04; c.dir = p.x > c.x ? 1 : -1; toque(22); if (t > (r ? 170 : 210)) { irG(c, 'aviso'); som('alerta'); } }
    else if (c.est === 'aviso') { c.vx *= .9; c.vy *= .9; if (t % 8 === 0) bolhas(c.x, c.y, 4, 2); if (t > 48) { irG(c, 'cheio'); c.cheio = 1; c.aberto = 0; som('ruge'); c.vx = Math.cos(a) * 1.5; c.vy = Math.sin(a) * 1.5; } }
    else if (c.est === 'cheio') { if (t % (r ? 80 : 100) === 40) { const n = r ? 10 : 8, o = rnd(PI2); for (let i = 0; i < n; i++) tiroG(c.x + Math.cos(o + i / n * PI2) * 26, c.y + Math.sin(o + i / n * PI2) * 26, o + i / n * PI2, 1.35, { r: 3 }); som('arpao', .6); } toque(34); if (t > 200) { irG(c, 'murcha'); c.cheio = 0; c.aberto = 1; bolhas(c.x, c.y, 24, 3); som('bolha', .6); } }
    else { c.vx *= .95; c.vy = .15; if (t > 110) irG(c, 'nada'); }
    c.x += c.vx; c.y += c.vy; if (dentroSala(c, s, c.cheio ? .78 : .88) > 1) { segura(c, s, c.cheio ? .78 : .88); const n = Math.atan2(c.y - s.y, c.x - s.x), v = c.vx * Math.cos(n) + c.vy * Math.sin(n); if (v > 0) { c.vx -= 2 * v * Math.cos(n); c.vy -= 2 * v * Math.sin(n); if (c.cheio) { tremer(4); som('acerta', .4); } } }
  } else if (c.z === 1) {
    const chao = s.y + s.ry - 34; if (c.est === 'anda') { c.aberto = 0; c.x += lim(p.x - c.x, -.55, .55); c.dir = Math.sign(p.x - c.x) || 1; if (t % (r ? 48 : 66) === 40) { for (const q of r ? [-.3, 0, .3] : [-.16, .16]) tiroG(c.x + c.dir * 30, c.y - 6, a + q, 1.5, { r: 4, c: '#c8d0e8' }); som('arpao', .4); } toque(36); if (t > (r ? 150 : 200)) irG(c, 'agacha'); }
    else if (c.est === 'agacha') { if (t === 1) som('alerta'); if (t > 38) { irG(c, 'pula'); c.vx = lim((p.x - c.x) / 62, -2, 2); c.vy = -3.8; som('impulso', .5); } }
    else if (c.est === 'pula') { c.vy += .125; c.x += c.vx; c.y += c.vy; toque(36); if (c.y >= chao) { c.y = chao; tremer(10); som('bomba'); for (let i = 0; i < (r ? 6 : 4); i++) tiroG(s.x + rnd(-.8, .8) * s.rx, s.y - s.ry * .5, Math.PI / 2, rnd(.4, .9), { g: .018, r: 4, c: '#88687c', d: 260 }); irG(c, 'cansado'); } }
    else { c.aberto = 1; if (d < 30) ferir(1, c.x, c.y); if (t % 20 === 0) bolhas(c.x, c.y - 20, 2); if (t > 150) irG(c, 'anda'); }
    c.x = lim(c.x, s.x - s.rx * .6, s.x + s.rx * .6);
  } else if (c.z === 2) {
    c.y = s.y - 34 + Math.sin(J.t * .03) * 5; c.x += lim(p.x - c.x, -.25, .25); c.x = lim(c.x, s.x - 60, s.x + 60); toque(28);
    if (c.est === 'espera') { c.aberto = 0; if (t > 34) irG(c, 'golpe'); }
    else if (c.est === 'golpe') { const passo = r ? 56 : 64, n = r ? 4 : 3; if (t % passo === 1 && c.n < n) { c.n++; for (const o of r && c.n % 2 ? [0, 1.7] : [0]) { const b = rnd(PI2), x0 = s.x + Math.cos(b) * s.rx * 1.02, y0 = s.y + Math.sin(b) * s.ry * 1.02, q = Math.atan2(p.y - y0, p.x - x0) + (o ? .5 : 0); c.tent.push({ x: x0, y: y0, a: q, t: 0 }); } som('bipe', .6); } if (c.n >= n && !c.tent.length) { c.n = 0; irG(c, 'olho'); som('ruge'); } }
    else { c.aberto = t > 15; if (t % (r ? 52 : 62) === 34) { for (const q of [-.35, 0, .35]) tiroG(c.x, c.y, a + q, 1.15, { k: 'g', c: '#b070d8', r: 4 }); som('bolha', .4); } if (t > 185) irG(c, 'espera'); }
    for (const q of c.tent) { q.t++; if (q.t === 56) som('impulso', .7); const l = q.t < 56 ? 0 : q.t < 68 ? (q.t - 56) / 12 : q.t < 84 ? 1 : 1 - (q.t - 84) / 16; q.l = lim(l, 0, 1) * 250; if (q.l > 10 && !J.fim) { const u = (p.x - q.x) * Math.cos(q.a) + (p.y - q.y) * Math.sin(q.a), w = Math.abs(-(p.x - q.x) * Math.sin(q.a) + (p.y - q.y) * Math.cos(q.a)); if (u > 0 && u < q.l && w < 9) ferir(1, q.x, q.y); } } c.tent = c.tent.filter(q => q.t < 100);
  } else if (c.z === 3) {
    if (c.est === 'ronda') { c.aberto = 0; const k = J.t * .012; c.x += (s.x + Math.cos(k) * 80 - c.x) * .03; c.y += (s.y + Math.sin(k) * 38 - c.y) * .03; c.dir = -Math.sin(k) > 0 ? 1 : -1; if (d < 26) toque(26); if (t < 20) c.som = null; if ((c.som && t > 45) || t > (r ? 100 : 150)) { c.alvo = c.som ? { ...c.som } : { x: p.x + rnd(-24, 24), y: p.y + rnd(-14, 14) }; c.viaSom = !!c.som; irG(c, 'mira'); som('alerta'); } }
    else if (c.est === 'mira') { c.dir = c.alvo.x > c.x ? 1 : -1; if (t > (r ? 32 : 42)) { const q = Math.atan2(c.alvo.y - c.y, c.alvo.x - c.x); c.vx = Math.cos(q) * (r ? 4.6 : 4); c.vy = Math.sin(q) * (r ? 4.6 : 4); irG(c, 'ataque'); som('ruge'); } }
    else if (c.est === 'ataque') { c.x += c.vx; c.y += c.vy; bolhas(c.x, c.y, 1); toque(27); if (dentroSala(c, s, .86) > 1) { segura(c, s, .86); tremer(10); som('bomba'); for (let i = 0; i < (r ? 6 : 3); i++) tiroG(c.x, c.y, Math.atan2(s.y - c.y, s.x - c.x) + (i - (r ? 2.5 : 1)) * .42, 1.3, { c: '#90b4f4', r: 3 }); c.n++; if (r && c.n % 2) irG(c, 'ronda'); else irG(c, 'tonto'); } }
    else { c.aberto = 1; if (t > 160) { irG(c, 'ronda'); c.som = null; } }
  } else {
    // o final: a luz acalma, o arpão não
    const L = J.tinta <= 0 && d < alcanceLuz() + 34 && Math.abs(difAng(a + Math.PI, p.ang)) < .55; c.luz = L; if (L) { c.hp -= .085; if (J.t % 12 === 0) faiscas(c.x + rnd(-20, 20), c.y + rnd(-20, 20), '#8cf4e4', 2); } c.aberto = L;
    const f3 = c.hp < 34 ? 2 : c.hp < 67 ? 1 : 0; if (f3 !== c.fase) { if (c.fase !== undefined) { som('ruge'); tremer(8); c.sombra = []; irG(c, 'foge'); aviso(['', '"...não vai embora..."', '"...fica... fica..."'][f3], 150); } c.fase = f3; }
    if (c.est === 'foge' || c.est === 'vaga') { const k = J.t * .008, v = c.est === 'foge' ? .05 : L ? .008 : .02; c.x += (s.x + Math.cos(k) * 84 - c.x) * v; c.y += (s.y + Math.sin(k * 1.7) * 40 - c.y) * v; if (t > 90) irG(c, ['anel', 'maos', 'filhas'][c.cic++ % (f3 + 1 > 2 ? 3 : f3 + 1)]); }
    else if (c.est === 'anel') { if (t % 64 === 30) { const n = 13, o = rnd(PI2); for (let i = 0; i < n; i++) if (i % 13 > 2) tiroG(c.x, c.y, o + i / n * PI2, 1.05, { c: '#8cf4e4', r: 3 }); som('bolha', .4); } if (t > 200) irG(c, 'vaga'); }
    else if (c.est === 'maos') { if (t % 62 === 1 && t < 190) { const b = rnd(PI2), x0 = s.x + Math.cos(b) * s.rx, y0 = s.y + Math.sin(b) * s.ry; c.tent.push({ x: x0, y: y0, a: Math.atan2(p.y - y0, p.x - x0), t: 0 }); som('bipe', .4); } if (t > 230) irG(c, 'vaga'); }
    else if (c.est === 'filhas') { if (t % 50 === 10 && c.sombra.length < 3) { const b = rnd(PI2); c.sombra.push({ x: s.x + Math.cos(b) * s.rx * .9, y: s.y + Math.sin(b) * s.ry * .9, t: 0 }); som('ruge'); } if (t > 220) irG(c, 'vaga'); }
    for (const q of c.sombra) { q.t++; const dd = dist(q, p) || 1; q.luz = iluminado(q.x, q.y, 10); if (q.luz) q.v = (q.v || 0) + 1; else { q.x += (p.x - q.x) / dd * .75; q.y += (p.y - q.y) / dd * .75; } if (dd < 15 && !J.fim) { ferir(1, q.x, q.y); q.v = 99; } } c.sombra = c.sombra.filter(q => !(q.v > 55) && q.t < 560);
    for (const q of c.tent) { q.t++; const l = q.t < 52 ? 0 : q.t < 64 ? (q.t - 52) / 12 : q.t < 80 ? 1 : 1 - (q.t - 80) / 16; q.l = lim(l, 0, 1) * 250; if (q.l > 10 && !J.fim) { const u = (p.x - q.x) * Math.cos(q.a) + (p.y - q.y) * Math.sin(q.a), w = Math.abs(-(p.x - q.x) * Math.sin(q.a) + (p.y - q.y) * Math.cos(q.a)); if (u > 0 && u < q.l && w < 10) ferir(1, q.x, q.y); } } c.tent = c.tent.filter(q => q.t < 96);
    toque(24); if (c.hp <= 0 && c.vivo) vencerGuardiao();
  }
}
function calmou() { J.avisos.length = 0; J.calma = 1; falar(FALAS.calma, () => { S.frag[4] = 1; guardarMapa(); salvar(); escolherFim(); }); }
function desGuardiao(luzes) {
  const c = J.g, t = J.t, s = MUNDO.salas[c.z], z = c.z, o = { v: c.dir < 0, br: c.br > 0 }; let q = SP['g' + z][0], n = 24 + (J.quedas ? 0 : 0);
  if (c.est !== 'morre') for (let i = 0; i < 60; i++) { const a = i / 60 * PI2 + t * .004; ret(s.x + Math.cos(a) * s.rx * .99, s.y + Math.sin(a) * s.ry * .99, 2, 2, i % 3 ? '#404c74' : ZONAS[z].eco); if (i % 6 === 0) luzes.push([s.x + Math.cos(a) * s.rx, s.y + Math.sin(a) * s.ry, 8]); }
  for (const k of c.tent) { const l = 270; if (k.t < 56 && !k.l) { for (let i = 0; i < l; i += 9) ret(k.x + Math.cos(k.a) * i, k.y + Math.sin(k.a) * i, 3, 3, k.t % 12 < 6 ? '#ff5a50' : '#883450'); for (let i = 10; i < l; i += 36) luzes.push([k.x + Math.cos(k.a) * i, k.y + Math.sin(k.a) * i, 12]); } else for (let i = 0; i < k.l; i += 8) { const w = Math.sin(i * .06 + t * .2) * 3; desC(SP.tent, k.x + Math.cos(k.a) * i - Math.sin(k.a) * w, k.y + Math.sin(k.a) * i + Math.cos(k.a) * w); if (i % 32 === 0) luzes.push([k.x + Math.cos(k.a) * i, k.y + Math.sin(k.a) * i, 24]); } }
  if (z === 0) { q = SP.g0[c.cheio ? 1 : 0]; if (c.est === 'aviso') o.s = 1 + Math.sin(t * .6) * .12; } if (z === 1) q = SP.g1[c.aberto ? 1 : 0]; if (z === 2) q = SP.g2[c.aberto ? 1 : 0]; if (z === 3) q = SP.g3[c.aberto ? 1 : 0]; if (z === 4) { q = SP.g4[c.luz || !c.vivo ? 1 : 0]; for (const k of c.sombra) { desC(SP.sombra[t >> 3 & 1], k.x, k.y, { al: k.luz ? .6 : 1 }); luzes.push([k.x - 4, k.y - 3, 5], [k.x + 4, k.y - 3, 5]); } n = c.luz ? 40 : 14; for (const [x, y] of [[-10, -6], [10, -6], [0, 8]]) luzes.push([c.x + x, c.y + y, 8]); }
  luzes.push([c.x, c.y, z === 4 ? n : z === 3 ? 68 : 52]); desC(q, c.x, c.y + (z === 1 ? 0 : Math.sin(t * .05) * 2), o); if (c.aberto && c.vivo && z < 4 && c.est !== 'nada') { const y = c.y - q.h / 2 - 6 + Math.sin(t * .2) * 2; for (let i = 0; i < 4; i++) ret(c.x - 3 + i, y + i, 7 - i * 2, 1, OURO); }
  if (c.est === 'mira') { const a = c.alvo; g.strokeStyle = '#ff5a50'; g.strokeRect(ri(a.x - 8) + .5, ri(a.y - 8) + .5, 16, 16); luzes.push([a.x, a.y, 16]); }
}
