// EP 13 — o Samurai como chefe. Ele luta como no EP 11, só que agora as marcas ficam no 17: cada corte deixa uma, e o SAQUE abre todas de uma vez.
// Quem joga é o 17 com raiva (l13r): mesmo corpo, mesmos golpes, outro jeito. Ele grita, ofega e responde. Nada aqui é poder: é o treino dele sem o freio.
Object.assign(F4, { s13: F4.sam, vul13: F4.sam, l13a: F4.l13, pol2: F4.pol2 || F4.pol });
FOL.s13 = { ...FOL.sam, p: { ...FOL.sam.p } }; { const p = FOL.s13.p; Object.assign(p, { ag: p.bl, ag1: p.pa, mo: p.bl, cl0: p.bl, cl1: p.pa, ar0: p.b0, ar1: p.b1, re1: p.fo }); }
FOL.vul13 = FOL.s13;
TIPO.s13 = { hp: 1900, v: 96, al: 50, chefe: 1, ia: 1, d13: 1, r: 9, fases: [.66, .33] };
DADOS6.s13 = { nome: 'SAMURAI', arte: '#05-6', dif: 5, cor: '#7ca8c4', mus: 'chefe13' };
const gira13 = o => ({ p: 'c0', q: ['c1', 'c2', 'c3'], pre: .5, at: .26, pos: .42, t: 'circ', al: 62, d: 12, f: 1, s: 'lamina13', ...o });
MOV6.s13 = {
  corte: [s12('a0', 'a1', .42, .14, .1, 50, 8, 110, { s: 'lamina13' }), s12('b0', 'b1', .22, .14, .36, 50, 9, 100, { s: 'lamina13' })],
  tres: [s12('a0', 'a1', .42, .14, .1, 50, 8, 110, { s: 'lamina13' }), s12('b0', 'b1', .22, .14, .08, 50, 8, 100, { s: 'lamina13' }), gira13({ pre: .36 })],
  queda: [s12('d0', 'd1', .6, .15, .5, 58, 15, 170, { f: 1, s: 'lamina13' })], giro: [gira13()],
  chuva: [s12('a0', 'a1', .4, .13, .06, 50, 7, 120, { s: 'lamina13' }), s12('b0', 'b1', .2, .13, .06, 50, 7, 120, { s: 'lamina13' }), s12('a0', 'a1', .2, .13, .06, 50, 7, 120, { s: 'lamina13' }), s12('b0', 'b1', .2, .13, .06, 50, 7, 120, { s: 'lamina13' }), s12('d0', 'd1', .46, .16, .1, 60, 15, 190, { f: 1, s: 'lamina13', cansa: 1.8 })],
  contra: [s12('pa', 'b1', .16, .18, .4, 60, 12, 90, { f: 1, s: 'lamina13' })] };
IA6.s13 = { espera: [.35, .75], pp: ['id0', 'id1'], anda(L, e, dx, dy, d, dt) { const v = e.T.v * [1, 1.12, 1.24][e.fase]; if (d > 78) { vaiPara(L, e, L.j.x, L.j.y, v, dt); e.po = 'z' + Math.floor(e.t * 11) % 4; } else { const a = Math.atan2(-dy, -dx) + e.gira * .6; vaiPara(L, e, L.j.x + Math.cos(a) * 66, L.j.y + Math.sin(a) * 52, v * .6, dt); e.po = e.mov ? 's' + Math.floor(e.t * 7) % 4 : 'g0'; } },
  decide(L, e, d) { if (d > 84) return null; const o = ['corte', 'corte', 'tres', 'queda', 'giro', 'pose', ...(e.fase ? ['tres', 'queda'] : []), ...(e.fase > 1 ? ['chuva', 'chuva'] : [])]; return sorteia(o.filter(q => q !== e.ult)); } };
function ia13(L, e, dt) {  // devolve 1 quando cuida do quadro inteiro; de perto valem os golpes de MOV6
  const j = L.j, dx = j.x - e.x, dy = j.y - e.y, d = hyp(dx, dy) || 1, f = e.fase, lento = L.dif.r > 1 ? 1.24 : L.dif.r < 1 ? .85 : 1; e.disp = (e.disp ?? 9) - dt; e.silT = (e.silT ?? 4) - dt; e.saqT = (e.saqT ?? 3) - dt;
  if (e.st === 'anda') { if (e.cd > .05 || j.hp <= 0 || ['chao', 'voa', 'foco', 'preso'].includes(j.st)) return 0; if (f && e.silT < 0) { e.silT = 21 - f * 3; muda(e, 'sil'); e.n = 0; e.volta = 0; aviso(L, 'silencio13', { e }); return 1; } if (e.saqT < 0 && (d > 110 || Math.random() < .5)) { e.saqT = rnd(3.4, 5.6) - f * .5; e.rep = 1 + f; e.seg = 0; muda(e, 'saq'); aviso(L, 'saque13', { e }); return 1; } return 0; }
  if (e.st === 'saq') {  // guarda a espada, mira, atravessa. Na 2ª e na 3ª fase, mais de uma vez
    e.t += dt; e.mov = 0; const pre = (e.seg ? .5 : .72) * lento, R = .34, u = e.t - pre; if (u < 0) { if (e.t < pre * .72) { olha(e, dx, dy); e.mx = dx / d; e.my = dy / d; } e.po = 'i0'; e.brilha = 1; return 1; }
    if (u < R) { e.brilha = 0; e.po = 'i1'; if (!e.foi) { e.foi = 1; aviso(L, 'risca13', { e, x: e.x, y: e.y }); } const x0 = e.x, y0 = e.y; anda(L, e, e.mx * 740 * dt, e.my * 740 * dt); for (const o of cena.obj) if (o.n === 'coluna13' && hyp(o.x - e.x, o.y - 5 - e.y) < 34) quebra13(o); e.mov = 700; fx('rastro', { e: 'sam', p: 'i1', x: x0, y: y0, dir: e.dir, d: .22, cor: '#9cc4dc' });
      if (!e.feito && hyp(j.x - e.x, (j.y - e.y) * 1.2) < 27) { if (j.st === 'defesa' && e.disp < 0) { e.disp = 17; e.feito = 1; L.nd = L.nd === 'equil' ? 'escapa' : 'equil'; prende6(L, e, L.nd); L.pr.tx = L.nd === 'escapa' ? ['LÂMINA CONTRA AS MÃOS', 'Alterne SOCO e CHUTE para empurrar ele!'] : ['LÂMINA CONTRA AS MÃOS', 'Toque em SOCO quando a marca passar no verde']; aviso(L, 'trava13', { e }); return 1; } const n = j.marca || 0; e.abre = 1; L.abre13 = 1; const r = apanha(L, 9 + n * 4, e.x - e.mx * 20, e.y - e.my * 20, 1, e); L.abre13 = 0; if (e.st !== 'saq') return 1; e.feito = 1; if (r) { aviso(L, 'abre13', { x: j.x, y: j.y, n }); j.marca = 0; } else e.vazio = j.st === 'esquiva'; }
      return 1; }
    olha(e, dx, dy); e.po = 'i2'; if (e.vazio && u > R + .06) { e.vazio = 0; tonto6(L, e, 1.35, 'O SAQUE PASSOU! ATAQUE!'); return 1; } if (u > R + (e.seg + 1 < e.rep ? .16 : .5)) { if (++e.seg < e.rep) { muda(e, 'saq'); som('bainha11', 1.2); } else volta6(e, .35); } return 1; }
  if (e.st === 'sil') {  // Silêncio: a sala escurece, ele some, os riscos aparecem no chão e só depois a lâmina passa
    e.t += dt; e.inv = .2; e.brilha = 0; if (e.t < .55) { olha(e, dx, dy); e.po = 'fo'; return 1; } if (!e.fora && !e.volta) { e.fora = 1; e.vx0 = e.x; e.vy0 = e.y; e.x = -500; e.solto = 1; } const N = 5 + f * 2, p = .36 * lento, u = e.t - .6; if (e.n < N && u > e.n * p) { e.n++; const a = rnd(0, 3.14); risca13(L, j.x + j.ux * Math.min(30, j.mov * .25) + rnd(-10, 10), j.y + j.uy * Math.min(24, j.mov * .2) + rnd(-8, 8), a, 560, .72 * lento, 8); }
    if (u > N * p + .7) { if (e.x < 0) { const l = [[58, 0], [-58, 0], [0, 48], [0, -44], [40, 30], [-40, 30]].filter(([a, b]) => !bate(L, j.x + a, j.y + b, 10)), [a, b] = l.length ? sorteia(l) : [e.vx0 - j.x, e.vy0 - j.y]; e.x = j.x + a; e.y = j.y + b; e.solto = 0; e.fora = 0; e.volta = 1; e.t2 = e.t; olha(e, -a, -b); aviso(L, 'alerta', { e, forte: 1 }); som('saque11', .8); } const w = e.t - e.t2; e.po = w < .5 * lento ? 'ga0' : 'ga1'; e.brilha = w < .5 * lento; if (w > .5 * lento && !e.feito) { e.feito = 1; som('bainha11', .8); const n = j.marca || 0; L.abre13 = 1; if (apanha(L, 5 + n * 4, e.x, e.y, 0, e)) { aviso(L, 'abre13', { x: j.x, y: j.y, n: Math.max(1, n) }); j.marca = 0; } L.abre13 = 0; } if (w > .5 * lento + .12) { e.fora = 0; tonto6(L, e, 1.3, 'ELE ESTÁ ABERTO!'); } } return 1; }
  return 0;
}
function fere13(L, e, cai, ux, uy, foco) {  // de vez em quando ele apara com a lâmina e responde; quanto mais raiva do outro lado, menos dá tempo
  if (e.st === 'sil') return 1; if (foco || e.st !== 'anda' || (e.esqT || 0) > 0 || Math.random() > [.34, .26, .18][e.fase]) return 0; e.esqT = 2.6; olha(e, -ux, -uy); aviso(L, 'bloqueou', { x: e.x - ux * 12, y: e.y - uy * 8, e }); comeca6(L, e, 'contra'); L.para = .06; return 1;
}
// ---- riscos no chão: primeiro o aviso, depois o corte ----
const risca13 = (L, x, y, a, l, pre, d) => { (L.ris = L.ris || []).push({ x, y, a, l, pre, d, t: 0 }); som('tique', 1.5); };
function passoRis13(dt) {
  if (!L || !L.ris) return; if (L.para > 0) return; const j = L.j; for (const r of L.ris) { r.t += dt * (L.lento > 0 ? .35 : 1); if (r.t < r.pre) continue; if (!r.on) { r.on = 1; som('lamina11', rnd(.9, 1.25)); treme(1.5, .08); const X = Math.cos(r.a), Y = Math.sin(r.a); for (let i = 0; i < 4; i++) fx('rastro', { e: 'sam', p: i % 2 ? 'i1' : 'es0', x: r.x + X * (i * 74 - 110), y: r.y + Y * (i * 74 - 110), dir: Math.abs(X) > Math.abs(Y) ? X > 0 ? 2 : 3 : Y > 0 ? 0 : 1, d: .2 + i * .04, cor: '#05060c' }); }
    if (!r.ok && r.t < r.pre + .13) { const dx = j.x - r.x, dy = j.y - r.y, p = dx * Math.cos(r.a) + dy * Math.sin(r.a), q = Math.abs(-dx * Math.sin(r.a) + dy * Math.cos(r.a)); if (Math.abs(p) < r.l / 2 && q < 13) { if (apanha(L, r.d, j.x - Math.cos(r.a) * 20, j.y - Math.sin(r.a) * 20, 0) || j.st === 'esquiva' || j.st === 'defesa') r.ok = 1; } } }
  L.ris = L.ris.filter(r => r.t < r.pre + .4);
}
function pisoRis13(g, ox) { if (!L || !L.ris) return; for (const r of L.ris) { const k = r.t / r.pre; if (k < 1) { risco11(g, r.x - ox, r.y, r.a, r.l * Math.min(1, k * 2.4), 22, '#c02c34', .16 + .2 * k); risco11(g, r.x - ox, r.y, r.a, r.l * Math.min(1, k * 2.4), 3, '#ff6058', .5 + .4 * (tempo * 14 % 1 > .5)); } } }
function cimaRis13(g, ox) { if (!L || !L.ris) return; for (const r of L.ris) if (r.on) { const q = Math.min(1, (r.t - r.pre) / .4); risco11(g, r.x - ox, r.y - 12, r.a, r.l * 1.1, 16 * (1 - q), '#9cc4dc', .4 * (1 - q)); risco11(g, r.x - ox, r.y - 12, r.a, r.l, 7 * (1 - q) + .5, '#ffffff', 1 - q * .7); } }
function quebra13(o) { o.n = 'colq13'; som('bum', .8); som('louco', .7); treme(7, .35); cacos(o.x, o.y, 40, '#8c96a8', 16); cacos(o.x, o.y, 20, '#5c6478', 10); poeira(o.x, o.y + 2, 16); fx('lam', { x: o.x, y: o.y, z: 34, a: -.5, l: 120, w: 8, d: .3 }); }
// ---- a sala: chuva lá fora, emergência, água do teto ----
const SAG13 = { rai: 4, esc: 0, fase: 0 };
function vidaSag13(g, ox, dt) {
  vida6(dt); if (MODO === 'luta') passoRis13(dt); const e = L && L.d13 && L.ini[0], S1 = SAG13; S1.rai -= dt; if (S1.rai < 0) { S1.rai = rnd(6, 13); brilho = Math.max(brilho, .22); som('trovao13', rnd(.8, 1.1)); } const oy = cena.cam.oy || 0;
  if (e) { for (const o of [e]) if (o.st === 'mov' && o.foi && !['pose'].includes(o.mv)) { const s = MOV6.s13[o.mv][o.i], u = s ? (o.t - s.pre * .8) : 1, a = Math.atan2(o.uy, o.ux), k = cl(u / .26, 0, 1); if (s && k < 1) { const c = s.t === 'circ', z = o.dir === 3 ? -1 : 1, i0 = a - z * (c ? 3 : 1.5), i1 = a + z * (c ? 3 : 1.1), fim = i0 + (i1 - i0) * Math.min(1, k * 1.5), ini = i0 + (i1 - i0) * Math.max(0, k * 1.2 - .6); lua11(g, o.x - ox, o.y - 17, s.al * .8, ini, fim, 15, '#9cc4dc', .4 * (1 - k * k)); lua11(g, o.x - ox, o.y - 17, s.al * .74, ini, fim, 9, '#ffffff', 1 - k * k); } }
    const f = e.st === 'sil' && e.t > .3 && (e.fora || e.t < .7); S1.esc += ((f ? .74 : 0) - S1.esc) * Math.min(1, dt * (f ? 6 : 9)); if (S1.esc > .02) { g.fillStyle = `rgba(4,5,12,${S1.esc})`; g.fillRect(-300, -300, 1800, 1500); const j = L.j; if (S1.esc > .2) { pisoRis13(g, ox); boneco(g, HEROI, j.dir, poseJ(j), j.x - ox, j.y - j.z, { al: Math.min(1, S1.esc * 1.2) }); } } }
  cimaRis13(g, ox); if (L && L.d13) { const j = L.j; for (let i = 0; i < (j.marca || 0); i++) risco11(g, j.x - ox + [0, -5, 5, -2, 3][i], j.y - j.z - [28, 20, 22, 34, 14][i], [.7, -.8, .5, -.5, 1][i], 20, 3, '#e8f4ff', .5 + .35 * Math.sin(tempo * 7 + i)); }
  if (S1.fase) { const k = .5 + .5 * Math.sin(tempo * 3.4); g.fillStyle = `rgba(170,24,34,${.05 + k * .09})`; g.fillRect(-300, -300, 1800, 1500); } if (S1.fase > 1) { g.fillStyle = '#b8d0ec'; for (let i = 0; i < 70; i++) { const x = (i * 97 + tempo * 40) % 760, y = (i * 53 + tempo * (420 + i % 7 * 30)) % 460; g.globalAlpha = .28; g.fillRect(Math.round(cena.cam.x - 380 - ox + x), Math.round(oy + y - 20), 1, 7); } g.globalAlpha = 1; if (Math.random() < dt * 14) fx('anel', { x: cena.cam.x + rnd(-320, 320), y: cena.cam.y + rnd(-140, 170), z: 0, r: 6, d: .3, c: '#a8c4e4', ch: .5 }); }
}
// ---- o rosto dele cortando a tela ----
let CI13 = null; const corta13 = (s, e = 'l13r', d = .95) => { CI13 = { t: 0, d, s, q: pessoa(e, { vira: 1, v: 1, olho: 'firme', sobr: 'franze' }) }; CI13.q.boca = 'larga'; };
function faixa13(dt) {
  if (!CI13) return; const C1 = CI13; C1.t += dt; if (C1.t > C1.d) { CI13 = null; return; } const k = Math.min(1, C1.t * 9, (C1.d - C1.t) * 9), h = 118 * k, y = 170, q = C1.q; cx.save(); cx.beginPath(); cx.moveTo(0, y - h / 2 + 14); cx.lineTo(VW, y - h / 2 - 14); cx.lineTo(VW, y + h / 2 - 14); cx.lineTo(0, y + h / 2 + 14); cx.clip(); cx.fillStyle = q.nome === 's13' ? '#141c28' : '#2a0a10'; cx.fillRect(0, 0, VW, VH); for (let i = 0; i < 26; i++) { cx.fillStyle = q.nome === 's13' ? (i % 3 ? '#26384c' : '#5c84a0') : i % 3 ? '#5c1420' : '#c02c44'; cx.globalAlpha = .55; const w = 90 + i % 5 * 60; cx.fillRect(((i * 211 - C1.t * (1500 + i % 4 * 400)) % (VW + 300) + VW + 300) % (VW + 300) - 200, 100 + i * 23 % 140, w, 2 + i % 3); } cx.globalAlpha = 1;
  q.t += dt; q.fala = 0; q.pis = 9; q.v = q.vira = 1; q.boca = C1.t > .14 ? 'larga' : 'fecha'; const K = 3.5 + C1.t * .5; cx.translate(VW * .36 + rnd(-1, 1) * 1.5 + C1.t * 26, 196 + (NH - 50) * K); cx.scale(K, K); cx.imageSmoothingEnabled = false; corpoGente(q); cx.restore(); cx.fillStyle = q.nome === 's13' ? '#9cc4dc' : '#ff4058'; for (const s of [-1, 1]) { cx.beginPath(); cx.moveTo(0, y + s * h / 2 + 14); cx.lineTo(VW, y + s * h / 2 - 14); cx.lineTo(VW, y + s * h / 2 - 11); cx.lineTo(0, y + s * h / 2 + 17); cx.fill(); } if (C1.s) txt0(C1.s, VW * .7, 172, { t: 34, a: 'center', w: VW * .46 });
}
function painel13() { const n = L.j.marca || 0; for (let i = 0; i < 5; i++) { const X = 68 + i * 14; cx.lineCap = 'round'; cx.strokeStyle = '#0c0a12'; cx.lineWidth = 6; cx.beginPath(); cx.moveTo(X, 60); cx.lineTo(X + 7, 51); cx.stroke(); cx.strokeStyle = i < n ? '#e8f4ff' : '#4a4656'; cx.lineWidth = 3; cx.stroke(); } if (n >= 3 && tempo * 3 % 1 > .3) txt('CUIDADO COM O SAQUE', 144, 56, { t: 14, c: '#ff9080' }); }
function cam13(c) { const e = L.ini[0], j = L.j, base = MW >= 560 ? 1 : MW / 560; c.v = 4; if (!e || e.fora) { c.ax = j.x; c.ay = j.y; c.az = base * 1.12; return; } const d = hyp(e.x - j.x, (e.y - j.y) * 1.6); c.az = L.pr ? 1.45 : base * cl(1.2 - (d - 90) / 900, .86, 1.2); c.ax = j.x + cl((e.x - j.x) / 2, -120, 120); c.ay = j.y + cl((e.y - j.y) / 2, -80, 70) - 10; }
function pose13a(j) {  // 17 com as mãos presas: anda, corre, abaixa e rola
  if (j.st === 'livre') return j.mov > 8 ? (MODO === 'luta' && j.mov > 62 ? 'ar' : 'aw') + Math.floor(j.an * (MODO === 'luta' ? 11 : 8)) % 4 : MODO === 'luta' ? 'alb' : 'alg'; if (j.st === 'esquiva') return j.t < .3 ? 'ald' : 'alb'; return { dor: 'hu', voa: 'hu', chao: 'ca', caiu: j.z > 0 ? 'hu' : 'ca' }[j.st] || 'alb';
}
// ---- som e resposta: antes ele batia calado ----
const FEZ13 = { n: 0, t: 0 };
function aviso13(v) {
  const e = v.e, j = L.j, raiva = HEROI === 'l13r'; switch (v.k) {
    case 'vento': if (raiva && v.x === undefined && j.st === 'golpe') { FEZ13.n++; const forte = j.g === 's4' || j.g === 'c2'; if (forte || FEZ13.n % 3 === 0) { som('grito13', forte ? .9 : rnd(1.05, 1.2)); if (forte && Math.random() < .4 && !cena.falando) fx('num', { x: j.x, y: j.y, z: 62, d: .7, s: sorteia(['HAA!', 'RAAH!', 'GRAH!']), t2: 22, c: '#ff8088' }); } } break;
    case 'foco': if (raiva) { som('berro13'); corta13('CHEGA!'); L.para = .75; } break; case 'arte': if (raiva) { som('grito13', 1 + v.i * .05); treme(3, .12); } break;
    case 'lamina13': som('lamina11', rnd(.9, 1.15)); break; case 'saque13': som('bainha11', 1.2); fx('num', { x: e.x, y: e.y, z: 66, d: .7, s: '!', c: '#ff4038', t2: 46 }); L.dSaq || (L.dSaq = 1, dica('SAQUE: saia da linha vermelha ou ESQUIVE na hora', 4)); break; case 'risca13': som('saque11'); treme(3, .14); break;
    case 'apanhou': if (!L.abre13 && L.d13) { j.marca = Math.min(5, (j.marca || 0) + 1); fx('lam', { x: v.x, y: v.y, z: 22, a: rnd(-1, 1), l: 60, w: 6, d: .24 }); som('toca11'); } if (raiva && Math.random() < .5) som('grito13', .75); break;
    case 'perfeita': if (j.marca) { j.marca = Math.max(0, j.marca - 2); fx('num', { x: j.x, y: j.y, z: 58, d: .8, s: 'MARCAS -2', t2: 18, c: '#a8e0c0' }); } break;
    case 'abre13': if (v.n > 0) { som('abre11'); brilho = Math.max(brilho, .2 + v.n * .06); treme(2 + v.n, .24); for (let i = 0; i < v.n; i++) fx('lam', { x: v.x + rnd(-9, 9), y: v.y, z: 14 + i * 5, a: i * 1.9 + rnd(-.3, .3), l: 92, w: 8, d: .34, t: -i * .045 }); if (v.n > 2) dizer('ELE ABRIU AS MARCAS!'); } break;
    case 'silencio13': som('silencio11'); ARTE = { s: 'SILÊNCIO', t: 0, i: 0 }; L.dSil || (L.dSil = 1, dica('SILÊNCIO: não pise nos riscos. No fim, ESQUIVE ou DEFENDA', 4.5)); break; case 'trava13': som('metal'); som('grito13', .8); treme(6, .3); break;
    case 'aberto6': dizer(v.s); som('metal', .7); som('sorte'); fx('anel', { x: e.x, y: e.y, z: 20, r: 34, d: .4, c: '#ffe070' }); break; case 'prendeu': som('pancada', .7); brilho = .2; break; case 'certo6': som('ok'); som('grito13', 1.1); fx('anel', { x: v.x, y: v.y, z: 20, r: 30, d: .3, c: '#80f0a0' }); treme(1.5, .1); break; case 'aperta': som('dano', .8); treme(2.5, .15); fx('num', { x: v.x, y: v.y, z: 40, d: .5, s: String(v.d), c: '#ff8078', t2: 20 }); break; case 'forca6': som('tique', .8 + Math.random() * .4); break; case 'pose6': som('escudo', .8); L.dPose || (L.dPose = 1, dica('Ele levantou a lâmina: espere ele baixar', 3)); break;
    case 'fase6': L.muda13 = e.fase; L.ris = []; break; }
}
const FALAS13 = [[
  [['l13r', 'Ele nem viu você chegar!'], ['s13', 'É assim que se faz. Ele não teve tempo de ter medo.']],
  [['l13r', 'Ele estava tentando me CONTAR uma coisa!'], ['s13', 'E contou. O erro foi meu. Esperei um segundo a mais.']],
  [['s13', 'Respira. Você está batendo sem pensar.'], ['l13r', 'EU ESTOU PENSANDO NELE!']],
  [['s13', 'Eu li a sua ficha no avião. Nenhuma falha. Nenhuma pergunta.'], ['l13r', 'Quem escreveu aquilo nunca perguntou o meu nome!']]], [
  [['l13r', 'Vinte e um nomes naquela lista! Você leu algum?!'], ['s13', 'Para mim só mandaram os números.']],
  [['s13', 'Raiva erra o alvo. Todos nós aprendemos isso.'], ['l13r', 'Eu ACERTEI o alvo!']],
  [['s13', 'Eu também tive alguma coisa antes do número. Escolhi não lembrar.'], ['l13r', 'Eu não escolhi! TIRARAM DE MIM!']],
  [['l13r', 'Ela me chamava todo dia! TODO DIA! E eu esqueci a voz dela!'], ['s13', '...']]], [
  [['s13', 'Se eu cair aqui, nada muda. A CCA continua de pé.'], ['l13r', 'Por enquanto.']],
  [['l13r', 'Quantos iguais a mim você já apagou?!'], ['s13', 'Eu não conto.'], ['l13r', 'ENTÃO EU CONTO POR VOCÊ!']],
  [['s13', 'As suas mãos ainda estão tremendo.'], ['l13r', 'EU SEI! E mesmo assim elas não param!']],
  [['s13', 'Você podia ter ido embora.'], ['l13r', 'Era o que ele queria! E eu não escutei!']]]];
function* duelo13(E, fase) {  // três fases, sem parar o jogo para conversar
  cena.at = cena.at.filter(a => a.fica); Object.assign(L, { d13: 1, a13: 1, cam12: cam13, ris: [], artes: FOCO.map((f, i) => [f[0], A17[i]]) }); L.j.marca = 0; const b = poe(L, 's13', 560, 330); b.cd = 1; if (fase) { b.fase = fase; b.hp = b.max * [1, .66, .33][fase]; L.j.hp = L.j.max; } SAG13.fase = fase; SAG13.esc = 0; CI13 = null; const co = combate([[]], ''); let t = 5, n = 0, f0 = fase; MODO = 'luta'; const fa = E.cv; cena.tela = dt => { fa(dt); faixa13(dt); };
  yield jogando(dt => { if (ONDA && ONDA.perdeu) { VOLTA13 = b.fase + 1; cena.falando = 0; } if (E.livre !== 0) t -= dt; const l = FALAS13[b.fase]; if (t < 0 && n < l.length && !L.pr && L.j.hp > 0) { t = 7.5; E.fila.push(...l[n++]); }
    if (L.muda13 > f0) { f0 = L.muda13; n = 0; t = 7; L.j.hp = Math.min(L.j.max, L.j.hp + 45); L.j.marca = 0; E.fila.length = 0; som('berro13'); treme(8, .7); corta13(f0 === 1 ? 'DEVOLVE!' : 'NÃO ACABOU!', 'l13r', 1.25); L.para = 1.25; SAG13.fase = f0; if (f0 === 1) { som('louco'); som('vidro13'); E.fila.push(['s13', 'Você não luta assim. A ficha dizia que você nunca muda.'], ['l13r', 'A FICHA É DELES!']); } else { Som.musica('chefe13b'); som('bum', .7); for (const o of cena.obj) if (o.n === 'coluna13') quebra13(o); E.fila.push(['s13', 'Por que você não cai?'], ['l13r', 'Porque agora eu tenho um motivo!']); dica('Ele está sem fôlego. Não deixe ele respirar!', 3); } }
    co.p(dt); return ONDA && ONDA.venceu && !ONDA.perdeu; });
  guardaEst(); POS13 = { jx: L.j.x, jy: L.j.y, bx: b.x, by: b.y }; ONDA = null; cena.tela = null; CI13 = null; MODO = 'cut'; ROT.semPular = 0; NOTA.t = 0; PLACA = null; ARTE = null;
}
let POS13 = null, VOLTA13 = 0; const volta13 = () => { const v = REVER ? 0 : VOLTA13; VOLTA13 = 0; return v; };  // quem cai volta para a fase em que estava, sem repetir a conversa
