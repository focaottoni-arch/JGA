// Temporada 2 · EP 01 — Cutscene 03: o litoral, Daniel Ottoni e a partida. Tudo aqui é cena, sem jogo.
// Regras do autor: não contar para onde o 17 vai, nem o passado do Daniel ou o que ele é do 17. O episódio continua depois do barco.
[['dan', 0], ['danr', 1], ['dans', 2]].forEach(([e, i]) => { F4[e] = { n: 'bustosdan', r: 'bustosdanr', b: 8 * i, fb: 39 * i, tr: 8 * i + 5, g: {}, d: -1 }; NOMES[e] = 'DANIEL OTTONI'; BIP[e] = ['triangle', 294, .045, .24]; });
Object.assign(NOMES, { l14fantasma: '17', l14casa: '17' }); BIP.l14fantasma = BIP.l14casa = BIP.l17;
DADOS6.dan = { nome: 'DANIEL OTTONI', arte: 'AGENTE', dif: 5, cor: '#f0c024' }; DADOS6.l14 = { nome: '17', arte: '#17-7', dif: 6, cor: '#c02c44' };
const p2 = v => Math.round(v / 2) * 2, rajada14 = t => Math.sin(t * 5.2) + Math.sin(t * 2.1) * .8 > 0, vento14 = t => [0, 1, 2, 1][Math.floor(t * 5) % 4];
// ---- mar e céu do amanhecer ----
function mar14(x0, w, H, t, o = {}) {  // x0: onde começa na tela, H: horizonte, o.px: quanto o céu andou, o.sol: x do sol, o.v: correnteza
  const px = cl(o.px || 0, 0, Math.max(0, 2000 - w)), sx = o.sol ?? x0 + w * .62; cx.imageSmoothingEnabled = false; cx.drawImage(IMG.ceu14, px / 2, 0, w / 2, 120, x0, H - 240, w, 240);
  brilha2('255,196,120', sx, H - 8, 420, 260, .5); cx.save(); cx.beginPath(); cx.rect(x0, H - 60, w, 60); cx.clip(); for (const [r, c] of [[24, '#ffeeb8'], [20, '#fffef4']]) for (let y = -r; y <= r; y += 2) { const a = p2(Math.sqrt(r * r - y * y)); cx.fillStyle = c; cx.fillRect(p2(sx) - a, H - 8 + y, a * 2, 2); } cx.restore();
  const fim = o.fim || 360, q = cx.createLinearGradient(0, H, 0, fim); q.addColorStop(0, '#d88c84'); q.addColorStop(.1, '#8c6484'); q.addColorStop(.35, '#3c4c7c'); q.addColorStop(1, '#142446'); cx.fillStyle = q; cx.fillRect(x0, H, w, fim - H); cx.fillStyle = '#ffd8a8'; cx.globalAlpha = .7; cx.fillRect(x0, H, w, 1); cx.globalAlpha = 1;
  const v = o.v ?? 1; for (let j = 0; j < 40; j++) {  // ondas: cada fileira mais larga e mais rápida quanto mais perto
    const u = j / 40, y = p2(H + 3 + u * u * (fim - H)), n = 6; if (y > fim) break; const sobe = p2(Math.sin(t * 1.3 + j * .8) * u * 4);
    for (let i = 0; i < n; i++) { const r = Math.abs(Math.sin(i * 91.7 + j * 47.3)), l = 8 + u * 70 * r, s = w + 160, x = (((r * 7 + i / n) * s - px * (.4 + u) - t * (5 + u * 46) * v) % s + s) % s - 80; cx.globalAlpha = .26 + .2 * Math.sin(t * 1.8 + i * 2 + j); cx.fillStyle = u < .2 ? '#f0a890' : u < .5 ? '#8c88b8' : '#6484b8'; cx.fillRect(x0 + p2(x), y + sobe, p2(l), 2); if (u > .3 && r > .6) { cx.globalAlpha *= .9; cx.fillStyle = '#0c1a38'; cx.fillRect(x0 + p2(x) + 4, y + sobe + 2, p2(l * .8), 2); if (r > .86) { cx.fillStyle = '#e8f0f8'; cx.globalAlpha = .55 + .3 * Math.sin(t * 2 + i); cx.fillRect(x0 + p2(x) + p2(l * .3), y + sobe - 2, p2(l * .35), 2); } } }
    const lw = 16 + u * 120, r2 = Math.abs(Math.sin(j * 5.1)); cx.globalAlpha = (.8 - u * .5) * (.6 + .4 * Math.sin(t * 3 + j * 1.7)); cx.fillStyle = u < .4 ? '#ffe4ac' : '#ffc498'; cx.fillRect(p2(sx - lw * .4 + Math.sin(t * 1.7 + j * 2.3) * lw * .3), y + sobe, p2(lw * (.3 + .4 * r2)), 2);
  } cx.globalAlpha = 1;
}
const GAI14 = [[.1, 44, 13, 1], [.34, 66, 17, .3], [.72, 36, 11, .8], [.86, 82, 15, .5]];
function gaivotas14(x0, w, t, y = 0) { GAI14.forEach(([a, h, v, f], i) => { const x = x0 + ((a * w + t * v * (i % 2 ? 1.6 : 2.2)) % (w + 60)) - 30; cx.drawImage(IMG.gaivota14, [0, 1, 2, 1][Math.floor(t * 5 + f * 9) % 4] * 12, 0, 12, 8, p2(x), p2(y + h + Math.sin(t * .9 + f * 7) * 8), 24, 16); }); }
// ---- gente, carro, barco ----
function gente14(e, dir, po, x, y, t, k = 2, som_ = 1) { if (som_) { cx.fillStyle = 'rgba(16,12,28,.34)'; cx.beginPath(); cx.ellipse(x, y - 1, 11 * k, 3.4 * k, 0, 0, 7); cx.fill(); } cx.save(); cx.translate(Math.round(x), Math.round(y)); cx.scale(k, k); boneco(cx, e + (rajada14(t + x * .01) ? '1' : ''), dir, po, 0, 0); cx.restore(); }
const CK = 1.6; function carro14(c, t, dentro) {  // c: x, y, porta (0 a 2), gira (rodas), bal (suspensão), farol
  const x = Math.round(c.x), y = Math.round(c.y - 57 * CK + (c.bal || 0)); cx.fillStyle = 'rgba(10,8,20,.42)'; cx.beginPath(); cx.ellipse(x + 85 * CK, c.y - 2, 88 * CK, 7, 0, 0, 7); cx.fill(); if (c.farol) { brilha2('255,220,150', x - 50, y + 56, 260, 60, .42 * c.farol); brilha2('255,60,70', x + 164 * CK, y + 30 * CK, 60, 44, .5 * c.farol); }
  cx.drawImage(IMG.carlado14, c.porta * 170, 0, 170, 58, x, y, 170 * CK, 58 * CK); if (dentro && c.porta) { cx.save(); cx.beginPath(); cx.rect(x + 57 * CK, y + 9 * CK, 39 * CK, 32 * CK); cx.clip(); dentro(x, y); cx.restore(); }
  for (const r of [32, 138]) { cx.save(); cx.translate(x + r * CK, c.y - 13.5 * CK); cx.rotate(-c.gira); cx.drawImage(IMG.roda14, -11 * CK * .84, -11 * CK * .84, 22 * CK * .84, 22 * CK * .84); cx.restore(); }
}
const ESP14 = []; function espuma14(dt, vx = 0) { for (let i = ESP14.length - 1; i >= 0; i--) { const f = ESP14[i]; f.t += dt; f.x += (f.vx + vx) * dt; f.y += f.vy * dt; f.vy += f.g * dt; if (f.t > f.d) { ESP14.splice(i, 1); continue; } const s = p2(Math.max(2, f.s * (1 - f.t / f.d * .6))); cx.globalAlpha = .85 * (1 - f.t / f.d); cx.fillStyle = f.c; cx.fillRect(p2(f.x), p2(f.y), s, f.g ? s : 2); } cx.globalAlpha = 1; }
function solta14(x, y, k, dt, força) { for (let n = força * 60 * dt; n > 0; n--) if (Math.random() < n && ESP14.length < 220) { const popa = Math.random() < .6; ESP14.push(popa ? { x: x + 8 * k + rnd(-6, 6), y: y + 60 * k + rnd(-3, 5) * k / 2, vx: -rnd(30, 120), vy: rnd(-3, 6), g: 0, t: 0, d: rnd(.7, 1.9), s: rnd(6, 20), c: Math.random() < .7 ? '#f4f4fa' : '#a8c0dc' } : { x: x + rnd(120, 160) * k, y: y + 58 * k, vx: -rnd(20, 90), vy: -rnd(16, 56) * força, g: 130, t: 0, d: rnd(.4, .8), s: rnd(2, 6), c: '#f4f4fa' }); } }
function barco14(b, t, k, quem) {  // b: x, y (canto de cima), v (0 a 1); quem(px, py) desenha a pessoa entre o fundo e a frente do casco
  const by = b.y + Math.sin(t * 1.7) * (2 + b.v * 2) * k / 2, a = Math.sin(t * 1.25) * .012 - b.v * .035; cx.save(); cx.translate(Math.round(b.x + 95 * k), Math.round(by + 52 * k)); cx.rotate(a); cx.translate(-95 * k, -52 * k);
  cx.drawImage(IMG.barco14, 0, 0, 190, 74, 0, 0, 190 * k, 74 * k); if (quem) quem(68 * k, 47 * k); cx.drawImage(IMG.barco14, 0, 74, 190, 74, 0, 0, 190 * k, 74 * k); cx.restore();
  // linha d'água: o casco some na água e deixa reflexo e espuma
  const y = b.y + 59 * k; for (let i = 0; i < 9; i++) { cx.globalAlpha = .5 - i * .05; cx.fillStyle = i % 3 ? '#2c3c68' : '#ece6ea'; const l = (150 - i * 9) * k, s = Math.sin(t * 2.4 + i) * 4; cx.fillRect(p2(b.x + 20 * k + s), p2(y + i * 2 * k / 1.4), p2(l), 2); } cx.globalAlpha = .8; cx.fillStyle = '#f0f4fa'; for (let i = 0; i < 12; i++) if (Math.sin(t * 3 + i * 2.1) > -.4) cx.fillRect(p2(b.x + (14 + i * 12.4) * k), p2(y + Math.sin(t * 2 + i) * 2), p2(7 * k), 2); cx.globalAlpha = 1;
}
const MOT14 = { t: 0 }; function motor14(dt, v) { if ((MOT14.t -= dt) <= 0) { MOT14.t = .2; som('motor9', v); } }
const mundo14 = (V, f) => { cx.save(); cx.translate(VW / 2, 180); cx.scale(V.z, V.z); cx.translate(-V.x, -V.y); cx.imageSmoothingEnabled = false; f(VW / V.z); cx.restore(); veu6(); };
const anda14 = (p, x, y, v = 112, solta = 'id') => { let x0, y0, D; const dir = Math.abs(x - p.x) >= Math.abs(y - p.y) ? (x > p.x ? 2 : 3) : y > p.y ? 0 : 1; let s = 0, an = 0; return { ini() { x0 = p.x; y0 = p.y; D = Math.hypot(x - x0, y - y0) || 1; p.d = dir; }, p(dt) { s = Math.min(1, s + v * dt / D); an += dt * v / 13; p.po = 'w' + Math.floor(an) % 4; if (Math.floor(an) % 2 === 0 && p.pa !== Math.floor(an)) { p.pa = Math.floor(an); som('passo', .5); } p.x = x0 + (x - x0) * s; p.y = y0 + (y - y0) * s; if (s >= 1) { p.po = solta; return 1; } return 0; }, fim() { p.x = x; p.y = y; p.d = dir; p.po = solta; } }; };
const poses14 = (p, l, s = .16) => { let t = 0; return { p(dt) { t += dt; const i = Math.floor(t / s); if (i >= l.length) { p.po = l[l.length - 1]; return 1; } p.po = l[i]; return 0; }, fim() { p.po = l[l.length - 1]; } }; };
function capsula14() { Som.clima(0); Som.mar(.5); Som.brisa(.5); ESP14.length = 0; TJ = { leg: 344 }; }
function cabelo14(q, dan) {  // o vento no retrato: mechas soltas e a gola batendo
  const P = poseGente(q), t = tempo, x = Math.round(P.hx), y = Math.round(P.hy), f = Math.sin(t * 5) + Math.sin(t * 2.3) * .7, L = dan ? [[69, 64, 4], [71, 71, 3], [119, 64, 4], [117, 71, 3]] : [[79, 28, 5], [88, 23, 5], [100, 22, 5], [110, 27, 5]];
  L.forEach(([a, b, s], i) => { const o = Math.round(f * (dan ? 1.1 : 1.7) + Math.sin(t * 7 + i) * .8); cx.fillStyle = dan ? '#2a1c26' : '#120e14'; if (dan) { cx.fillRect(x + a - 1 - o, y + b, s + 1, s); cx.fillRect(x + a - o, y + b - 1, s - 1, s + 2); cx.fillStyle = '#6c6460'; cx.fillRect(x + a - o, y + b, 2, 1); } else for (let j = 0; j < s; j++) { cx.fillStyle = j < 2 ? '#211e25' : '#17141a'; cx.fillRect(x + a - 1 - Math.round(o * j / 5), y + b - j, Math.max(2, 6 - j), 1); } });
}
// ==== o porto ====
function porto14(o = {}) {  // monta o porto; devolve as peças que as cenas mexem
  const P = { V: { x: 1040, y: 180, z: 1 }, p: { x: 330, y: 266, d: 2, po: 'id', on: 1 }, D: { x: 1000, y: 250, d: 2, po: 'quad', on: 1 }, b: { x: 1086, y: 50, v: 0, corda: 1, quem: null }, t: 0, gv: 2, lig: 0 };
  P.tela = dt => { P.t += dt; const { V, p, D, b, t } = P; if ((P.gv -= dt) < 0) { P.gv = rnd(4, 9); som(Math.random() < .3 ? 'sinoporto14' : 'gaivota14', rnd(.8, 1.1)); } if (P.lig) motor14(dt, P.lig);
    mundo14(V, w => { mar14(V.x - w / 2 - 2, w + 4, 124, t, { px: 420 + V.x * .25, sol: 1010 + V.x * .1, fim: 190 }); gaivotas14(V.x - w / 2, w, t, -8); if (b.v > 0) solta14(b.x, b.y, 2, dt, b.v); barco14(b, t, 2, b.quem && ((x, y) => gente14('l14m', 2, b.quem, x, y, t, 2, 0))); espuma14(dt);
      cx.drawImage(IMG.porto14, 0, 0, 1520, 360); if (b.corda) { cx.strokeStyle = '#e0c090'; cx.lineWidth = 2; cx.beginPath(); cx.moveTo(1086, 166); cx.quadraticCurveTo(1098, 182, b.x + 24, b.y + 94 + Math.sin(t * 1.7) * 2); cx.stroke(); } for (const x of [640, 1284]) brilha2('255,214,140', x, 36, 90, 70, .4 + .05 * Math.sin(t * 9));
      [p, D].filter(q => q.on).sort((a, c) => a.y - c.y).forEach(q => gente14(q === p ? 'l14m' : 'dan', q.d, q.po, q.x, q.y - (q.z || 0), t, 2, !q.z)); }); };
  return P;
}
const duo14 = (a, b, k0, k1, d) => plano('fundoporto14', [[a, .24, k0, k1, 150], [b, .76, k0, k1, 150]], { dur: d, dia: 1, luz: .5 }), so14 = (q, k0, k1, d, x = .5) => plano('fundoporto14', [[q, x, k0, k1, 152]], { dur: d, dia: 1, luz: .6 });
