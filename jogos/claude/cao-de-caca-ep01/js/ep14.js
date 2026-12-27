// Temporada 2 · EP 01 — Introdução. A abertura termina com o 17 sumindo na cidade.
const ALVOS14 = [
  { id: 'troca', x: 106, y: 185, s: 'TROCAR', d: 1, dur: 1.22 },
  { id: 'direita', x: 242, y: 180, s: 'PEGAR', d: 1, dur: .54 },
  { id: 'esquerda', x: 306, y: 180, s: 'PEGAR', d: 1, dur: .54 },
  { id: 'katana', x: 373, y: 180, s: 'PEGAR', d: 1, dur: .77 },
  { id: 'porta', x: 603, y: 180, s: 'SAIR', d: 1, dur: .66 },
];
for (const [i, e] of ['l14casa', 'l14fantasma'].entries()) {
  F4[e] = { n: 'bustos14', r: 'bustos14r', b: 8 * i, fb: 39 * i, tr: 8 * i + 5, g: {}, d: 1 };
}

const bloco14 = (g, c, x, y, w, h) => { g.fillStyle = c; g.fillRect(Math.round(x), Math.round(y), Math.round(w), Math.round(h)); };
function forma14(g, c, l) { g.fillStyle = c; g.beginPath(); for (const [x, y] of l) g.lineTo(Math.round(x), Math.round(y)); g.closePath(); g.fill(); }
function luz14(g, x, y, rx, ry, c, a) { g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = a; g.imageSmoothingEnabled = true; g.drawImage(bola(c), x - rx, y - ry, rx * 2, ry * 2); g.restore(); }
// ---- a parede: as armas ficam nos ganchos até o 17 pegar ----
function arma14(g, x, y, k, vira) { g.save(); g.translate(x, y); g.scale(vira ? -k : k, k); g.drawImage(IMG.armas14, 0, 0, 56, 38, -28, -19, 56, 38); g.restore(); }
function itens14(g, tirou) {
  const gancho = (x, y) => { bloco14(g, '#0e0a10', x - 1, y - 1, 8, 13); bloco14(g, '#8c8494', x, y, 5, 10); bloco14(g, '#c8c4d0', x, y, 2, 9); }, som1 = f => { g.save(); g.globalAlpha = .35; g.filter = 'none'; g.translate(4, 6); g.globalCompositeOperation = 'source-over'; f(); g.restore(); };
  for (const [x, y] of [[50, 66], [88, 58], [165, 58], [203, 66], [58, 146], [186, 136]]) gancho(x, y);
  if (!tirou.direita) { bloco14(g, 'rgba(6,3,8,.4)', 34, 46, 76, 14); arma14(g, 72, 62, 1.5); }
  if (!tirou.esquerda) { bloco14(g, 'rgba(6,3,8,.4)', 152, 46, 76, 14); arma14(g, 188, 62, 1.5, 1); }
  if (!tirou.katana) { forma14(g, 'rgba(6,3,8,.42)', [[24, 146], [120, 141], [234, 127], [234, 133], [120, 149], [24, 154]]); g.drawImage(IMG.armas14, 0, 40, 200, 28, 19, 118, 220, 31); }
}
function chuvaJanela14(g, x, y, w, h) { g.fillStyle = '#a8c0f0'; for (let i = 0; i < w * h / 130; i++) { const v = 60 + i % 5 * 18, a = (i * 37.7) % w, b = (tempo * v + i * 29) % (h + 8) - 8, y0 = Math.max(0, b), y1 = Math.min(h, b + 7); g.globalAlpha = .22 + i % 3 * .1; if (y1 > y0) g.fillRect(Math.round(x + a), Math.round(y + y0), 1, Math.round(y1 - y0)); } g.globalAlpha = 1; }
function quarto14(tirou = {}, estado = {}) {
  cenario('sala14', 350, 246, 1);
  cena.piso = (g, ox, dt) => {
    const [px, py, pw, ph] = PAREDE14, a = 63 - ox, ab = estado.armario || 0, f = 42 - 32 * ab, osc = 1 + Math.sin(tempo * .9) * .03;
    chuvaJanela14(g, 506 - ox, 20, 52, 66);
    g.save(); g.fillStyle = 'rgba(4,2,8,.5)'; g.fillRect(px - ox + 3, py + 4, pw, ph); g.translate(px - ox, py); g.scale(pw / 538, ph / 192); g.imageSmoothingEnabled = true; g.drawImage(IMG.painel14, 0, 0); itens14(g, tirou); g.restore();
    // luminária em cima da parede
    bloco14(g, '#0e0c14', px + 60 - ox, 19, 150, 7); bloco14(g, '#4c4a58', px + 61 - ox, 20, 148, 3); bloco14(g, '#fff0cc', px + 64 - ox, 24, 142, 2);
    if (ab > .15 && !tirou.troca) { forma14(g, '#17161c', [[a + 31, 56], [a + 53, 56], [a + 60, 66], [a + 58, 92], [a + 26, 92], [a + 24, 66]]); forma14(g, '#2c2b34', [[a + 34, 57], [a + 50, 57], [a + 56, 67], [a + 54, 91], [a + 30, 91], [a + 28, 67]]); bloco14(g, '#4c4a56', a + 42, 58, 1, 33); bloco14(g, '#8c8494', a + 37, 50, 11, 2); bloco14(g, '#8c8494', a + 42, 44, 1, 6); bloco14(g, '#1c1b22', a + 31, 94, 22, 14); }
    for (const x of [a, a + 84 - f]) { bloco14(g, '#1a1218', x, 42, f, 86); bloco14(g, '#4a3234', x + 1, 43, f - 2, 84); bloco14(g, '#6a4c46', x + 1, 43, f - 2, 1); if (f > 14) { bloco14(g, '#38262a', x + 6, 49, f - 12, 32); bloco14(g, '#38262a', x + 6, 87, f - 12, 34); bloco14(g, '#5c4040', x + 7, 80, f - 13, 1); bloco14(g, '#5c4040', x + 7, 120, f - 13, 1); } }
    if (f > 14) { bloco14(g, '#c8a058', a + f - 5, 80, 2, 9); bloco14(g, '#c8a058', a + 87 - f, 80, 2, 9); }
    if (estado.abriu) { bloco14(g, '#2c2a38', 575 - ox, 45, 12, 85); bloco14(g, '#4c4a5c', 575 - ox, 45, 2, 85); forma14(g, 'rgba(120,150,220,.16)', [[587 - ox, 132], [628 - ox, 132], [672 - ox, 250], [552 - ox, 250]]); }
    else { bloco14(g, '#4a4a5a', 576 - ox, 45, 53, 85); bloco14(g, '#6a6a7e', 576 - ox, 45, 53, 1); bloco14(g, '#6a6a7e', 576 - ox, 45, 1, 85); for (const [y, h] of [[51, 30], [88, 36]]) { bloco14(g, '#363644', 582 - ox, y, 41, h); bloco14(g, '#5a5a6c', 582 - ox, y + h - 1, 41, 1); } bloco14(g, '#d0aa58', 617 - ox, 82, 6, 3); bloco14(g, '#1c1a24', 600 - ox, 62, 5, 5); }
    luz14(g, px + 135 - ox, 84, 170, 100, '255,196,126', .34 * osc); luz14(g, px + 135 - ox, 190, 180, 66, '255,176,110', .16 * osc); luz14(g, 532 - ox, 120, 110, 90, '96,130,230', .2); luz14(g, 540 - ox, 322, 46, 30, '120,170,240', .2 + .04 * Math.sin(tempo * 7));
    if (!estado.abriu) luz14(g, 645 - ox, 71, 9, 9, '255,60,70', .4 + .3 * Math.sin(tempo * 3)); else luz14(g, 645 - ox, 71, 9, 9, '80,255,140', .7);
    // poeira no facho da lâmpada
    g.fillStyle = '#ffe4b8'; for (let i = 0; i < 16; i++) { g.globalAlpha = .16 + .14 * Math.sin(tempo + i * 2); g.fillRect(Math.round(px + (i * 47 + tempo * (3 + i % 4)) % pw - ox), Math.round(40 + (i * 31 + tempo * 5) % 130), 1, 1); } g.globalAlpha = 1;
  };
}
function detalhe14(a, b, dur) {  // a câmera corre pela parede: de [x, y, largura] até [x, y, largura]
  let t = 0; return dt => {
    t += dt; const k = suave(cl(t / dur, 0, 1)), w = entre(a[2], b[2], k), z = VW / w, x = entre(a[0], b[0], k), y = entre(a[1], b[1], k);
    cx.fillStyle = '#0a080e'; cx.fillRect(0, 0, VW, VH); cx.save(); cx.translate(VW / 2, VH / 2); cx.scale(z, z); cx.translate(-x, -y); cx.imageSmoothingEnabled = false; cx.drawImage(IMG.painel14, 0, 0); itens14(cx, {}); cx.restore();
    luz14(cx, VW * (.35 + .1 * Math.sin(t * .5)), 40, VW * .55, 250, '255,206,140', .3); cx.fillStyle = '#ffe4b8'; for (let i = 0; i < 22; i++) { cx.globalAlpha = .14 + .14 * Math.sin(t + i * 2); cx.fillRect((i * 97 + t * (6 + i % 5 * 3)) % VW, (i * 53 + t * (4 + i % 3 * 4)) % 360, 2, 2); } cx.globalAlpha = 1; veu6(); veu6();
  };
}
function* parede14() {
  Som.musica(null); Som.clima(.35); quarto14(); const a = ator('l14casa', 346, 196, 1, { an: 'olha', sem: 1 });
  corta(350, 170, .7); yield junto(abre(1.2), move(4.4, k => corta(entre(350, 346, k), entre(170, 118, k), entre(.7, 1, k)))); Som.musica('segredo10'); yield .5;
  cena.tela = detalhe14([70, 60, 210], [190, 66, 190], 2.6); yield 2.5; cena.tela = detalhe14([60, 134, 190], [180, 128, 170], 2.3); som('metal', .3); yield 2.2;
  cena.tela = detalhe14([330, 60, 250], [440, 62, 200], 3); yield 2.9; cena.tela = detalhe14([392, 50, 130], [392, 47, 96], 1.8); yield 1.7;
  const r = pessoa('l14casa', { v: .5, vira: .5, olho: 'frente', sobr: 'calma' }); cena.tela = plano('fundosala14', [[r, .52, 2.5, 2.9, 116]], { quente: true, dur: 4.6, fq: .8, luz: .2 }); yield 1.7; r.olho = 'lado'; yield 1; r.olho = 'firme'; r.sobr = 'franze'; yield 1.8;
  cena.tela = null; TJ = null; a.an = 'pensa'; corta(346, 128, 1.1); yield move(2.4, k => corta(346, entre(128, 138, k), entre(1.1, .85, k))); yield some2(.6); TJ = null;
}
// ---- o detetive: a sala dele, de madrugada, e o café ----
function sala14det() {
  cenario('escrit14', 280, 150, 1.2);
  cena.piso = (g, ox) => { chuvaJanela14(g, 196 - ox, 10, 150, 62); luz14(g, 271 - ox, 176, 120, 56, '100,136,235', .18); g.fillStyle = 'rgba(4,4,12,.45)'; g.fillRect(218 - ox, 236, 128, 6); g.drawImage(IMG.mesa14, 214 - ox, 174); };
  cena.extra = (g, ox) => { luz14(g, 236 - ox, 192, 70, 46, '255,206,130', .42 + .02 * Math.sin(tempo * 6)); };
}
function olheira14(q) {  // noites sem dormir: a pele funda e roxa embaixo dos olhos, presa ao rosto
  const p = poseGente(q), L = [['#8a5a78', .55, [[1, 0, 9], [0, 1, 11], [1, 2, 10], [2, 3, 7]]], ['#5c3460', .6, [[1, 1, 8], [3, 2, 5]]], ['#3e2348', .55, [[0, 0, 2], [1, 1, 2]]]];
  cx.save(); cx.translate(Math.round(p.hx), Math.round(p.hy)); for (const [x, v] of [[OX14[0], 1], [OX14[1], -1]]) for (const [c, a, l] of L) { cx.fillStyle = c; cx.globalAlpha = a; for (const [dx, dy, w] of l) cx.fillRect(v > 0 ? x + dx : x + 11 - dx - w, OX14[2] + dy, w, 1); } cx.restore();
}
const OX14 = [80, 96, 63];
function cafe14(q, t, gole) {  // a mão sobe com a xícara até a boca; o vapor acompanha
  const p = poseGente(q), x = Math.round(p.x + 100 - gole * 27), y = Math.round(p.y + 92 - gole * 40); cx.save(); cx.imageSmoothingEnabled = false; cx.translate(x + 20, y + 20); cx.rotate(-gole * .2); cx.drawImage(IMG.xicara14, -20, -20); cx.restore();
  if (gole < .7) for (let i = 0; i < 5; i++) { const k = (t * .42 + i / 5) % 1; cx.globalAlpha = Math.sin(k * 3.14) * .34 * (1 - gole); cx.fillStyle = '#e8ecf8'; cx.fillRect(Math.round(x + 14 + i * 3 + Math.sin(t * 2 + i * 1.7 + k * 4) * 3), Math.round(y + 8 - k * 30), 2, 4); } cx.globalAlpha = 1;
}
function* detetive14() {
  Som.musica(null); Som.clima(.5); sala14det(); ator('det', 322, 172, 1, { an: 'id', sem: 1 }); corta(280, 140, .8); yield junto(abre(.9), move(3.4, k => corta(entre(280, 290, k), entre(140, 146, k), entre(.8, 1, k)))); yield .2;
  const q = pessoa('det', { olho: 'meio', sobr: 'calma', vira: .5, v: .5 }); q.semBraco = 1; let t = 0, gole = 0; q.por = () => { olheira14(q); cafe14(q, t, gole); }; const tela = p => { cena.tela = dt => { t += dt; p(dt); }; };
  tela(plano('fundoesc14', [[q, .47, 2.15, 2.3, 122]], { dur: 7, luz: .2 })); yield 1.3; yield move(1.1, k => { gole = suave(k); }); q.olho = 'fecha'; som('tique', .3); yield .8; yield move(1.2, k => { gole = 1 - suave(k); }); q.olho = 'meio'; yield 1.2;
  tela(plano('fundoesc14', [[q, .5, 2.35, 2.6, 104]], { dur: 5, luz: .24 })); q.olho = 'meio'; q.sobr = 'franze'; yield 1.2; yield naTV(q, '17...', { olho: 'meio', sobr: 'franze', vol: .55 }); yield 1.2; yield some2(.6); cena.tela = null; TJ = null;
}
// ---- a preparação ----
function lista14(feito, ocupado) {
  const n = (feito.direita ? 1 : 0) + (feito.esquerda ? 1 : 0), L0 = [['TRAJE', feito.troca], ['PISTOLAS ' + n + '/2', n === 2], ['KATANA', feito.katana]]; let x = 16;
  cx.fillStyle = 'rgba(10,8,16,.74)'; cx.fillRect(x, 14, 352, 34); cx.fillStyle = '#c02c44'; cx.fillRect(x, 14, 4, 34); x += 16;
  for (const [s, ok] of L0) { caixa(x, 23, 16, 16, ok ? '#9c2c40' : '#2c2834'); if (ok) { cx.strokeStyle = '#ffe9d8'; cx.lineWidth = 2.5; cx.beginPath(); cx.moveTo(x + 4, 31); cx.lineTo(x + 7, 34); cx.lineTo(x + 12, 27); cx.stroke(); } txt(s, x + 22, 32, { t: 19, c: ok ? '#f0d8c0' : '#a8a0b0' }); x += 40 + larg(s, 19); }
  if (ocupado) return; const s = !feito.troca ? 'Abra o guarda-roupa' : n < 2 ? 'Pegue as duas pistolas na parede' : !feito.katana ? 'Pegue a katana' : 'Saia pela porta'; const w = larg(s, 21) + 30; cx.fillStyle = 'rgba(10,8,16,.7)'; cx.fillRect(VW / 2 - w / 2, 56, w, 28); txt(s, VW / 2, 70, { t: 21, a: 'center', c: '#f4e0c8' });
}
function traje14() {  // a troca pronta: o rosto sai do escuro
  const q = pessoa('l14fantasma', { v: .5, vira: .5, olho: 'fecha', sobr: 'franze' }), p = plano('fundosala14', [[q, .6, 2.3, 2.55, 112]], { dur: 3.4, luz: .1 }); let t = 0;
  return dt => { t += dt; if (t > 1) q.olho = 'firme'; p(dt); const e = 1 - suave(cl((t - .15) / .8, 0, 1)); cx.fillStyle = `rgba(4,3,8,${e})`; cx.fillRect(0, 0, VW, VH); const k = suave(cl((t - 1) / .45, 0, 1)); if (k > 0) { cx.globalAlpha = k; cx.fillStyle = 'rgba(8,6,12,.78)'; cx.fillRect(0, 232, VW * .52 * k, 62); cx.fillStyle = '#c02c44'; cx.fillRect(0, 232, 8, 62); txt('TRAJE', 28, 249, { t: 18, c: '#f05068' }); txt('FANTASMA URBANO', 28, 274, { t: 34, w: VW * .52 - 44 }); cx.globalAlpha = 1; } };
}
function* preparo14() {
  const feito = {}, estado = { armario: 0, abriu: false }; Som.clima(.3); Som.musica('preparo12'); quarto14(feito, estado); const j = J(343, 215, 1); L.cam12 = c => { c.ax = j.x; c.ay = j.y - 46; c.az = 1.12; }; let acao = null, ativa = null, mostra = 0;
  j.desenha = (g, ox) => { sombra(g, j.x - ox, j.y, 10); boneco(g, feito.troca ? 'l14fantasma' : 'l14casa', j.dir, ativa || (j.mov > 8 ? passoP(j.an, 8) : 'id'), j.x - ox, j.y); return true; };
  cena.frente = () => { if (!mostra) lista14(feito, acao); }; ROT.semPular = 1; yield abre(.6); MODO = 'anda';
  yield jogando(dt => {
    if (mostra) { j.x = 106; j.y = 187; j.mov = 0; if ((mostra -= dt) <= 0) { mostra = 0; MODO = 'anda'; cena.tela = null; TJ = null; } return false; }
    if (acao) {
      const a = acao.alvo, k = Math.min(1, (acao.t += dt) / a.dur); j.x = acao.x; j.y = acao.y; j.dir = a.d; j.mov = 0; ativa = a.id + Math.min(4, Math.floor(k * 5)); if (a.id === 'troca') estado.armario = suave(Math.min(1, k * 1.7));
      if (k >= .57 && !feito[a.id] && a.id !== 'troca') { feito[a.id] = true; if (a.id === 'porta') estado.abriu = true; som(a.id === 'porta' ? 'porta' : 'metal', .82); }
      if (k < 1) return false; ativa = acao = null;
      if (a.id === 'troca') { feito.troca = true; estado.armario = 0; mostra = 3.4; MODO = 'cut'; som('tecido', .9); cena.tela = traje14(); return false; }
      if (a.id === 'porta') return true;
    }
    const alvos = ALVOS14.filter((a, i) => !feito[a.id] && (i === 0 || (feito.troca && (i < 4 || feito.direita && feito.esquerda && feito.katana)))), perto = alvos.find(a => Math.hypot(j.x - a.x, j.y - a.y) < 31), guia = perto || alvos[0]; cena.seta = guia && { x: guia.x, y: guia.y - 36 };
    cena.acao = perto ? { s: perto.s, f: () => { acao = { alvo: perto, x: j.x, y: j.y, t: 0 }; if (perto.id === 'troca') som('porta', .4); cena.acao = cena.seta = null; } } : null; if (!perto) C.ok = 0; return false;
  });
  MODO = 'cut'; cena.frente = null; cena.seta = cena.acao = null; const sai = jAtor(); sai.e = 'l14fantasma'; yield vai(sai, 602, 137, 68); yield some2(.5);
}
// ---- a cidade em perspectiva, desenhada num quadro menor (cada ponto vale 1,5) ----
let TELA14 = null; const RUA14 = { q: 1.5 };
function rua14(p, dt, { dentro = 0 } = {}) {
  const q = RUA14.q, W = Math.ceil(VW / q), H = 240, { foco: F, alt: A, hor: hz, casa, faixa: LF, eu } = PISTA14; if (!TELA14) { TELA14 = document.createElement('canvas'); TELA14.height = H; } if (TELA14.width !== W) TELA14.width = W;
  const g = TELA14.getContext('2d'), cam = p.x * LF * .45, m = W / 2, X = (x, d) => m + (x - cam) * F / d, Y = d => hz + F * A / d, v = p.viagem; g.imageSmoothingEnabled = false; g.globalAlpha = 1;
  const s = g.createLinearGradient(0, 0, 0, hz); s.addColorStop(0, '#0d0f26'); s.addColorStop(.6, '#2a2150'); s.addColorStop(1, '#6c3a68'); g.fillStyle = s; g.fillRect(0, 0, W, hz + 2);
  const bg = IMG.predios1; if (bg) for (let i = -1; i < 2; i++) g.drawImage(bg, 0, 0, 480, 270, Math.round(m - 120 - cam * 4 + i * 240), hz - 118, 240, 135); luz14(g, m - cam * 4, hz, 150, 46, '255,110,150', .4);
  // chão, linha a linha
  for (let y = hz + 1; y < H; y++) { const d = F * A / (y - hz + .5), z = d + v, k = F / d, c = m - cam * k, par = z % 8 < 4, lon = cl(1 - d / 90, 0, 1); g.fillStyle = par ? '#2c2a3c' : '#282637'; g.fillRect(0, y, W, 1); g.fillStyle = z % 2.6 < .12 && d < 40 ? '#1c1a28' : par ? '#454258' : '#3f3c52'; g.fillRect(c - casa * k, y, casa * 2 * k, 1);
    g.fillStyle = '#6a667e'; g.fillRect(c - 4.15 * k, y, 8.3 * k, 1); g.fillStyle = par ? '#1f1e2c' : '#1c1b28'; g.fillRect(c - 3.95 * k, y, 7.9 * k, 1); g.fillStyle = '#c8a858'; g.globalAlpha = .75; for (const e of [-3.75, 3.67]) g.fillRect(c + e * k, y, Math.max(1, .08 * k), 1); if (z % 9 < 4) { g.fillStyle = '#d8d4e0'; for (const e of [-1.3, 1.2]) g.fillRect(c + e * k, y, Math.max(1, .1 * k), 1); } g.globalAlpha = 1; if (lon < .5) { g.fillStyle = `rgba(70,44,84,${.6 - lon})`; g.fillRect(0, y, W, 1); } }
  // fachadas: uma fatia da imagem por coluna
  const im = IMG.fachadas14, M = 16; for (let x = 0; x < W; x++) { const o = x + .5 - m, l = o < 0 ? -casa : casa, d = (l - cam) * F / o; if (d < 0 || d > 120) continue; const h = 240 / M * F / d, b = Y(d), u = o < 0 ? (d + v) * M % 1536 : 1535.9 - ((d + v) * M + 760) % 1536; g.drawImage(im, u | 0, 0, 1, 240, x, Math.round(b - h), 1, Math.ceil(h) + 1); }
  { const n = g.createLinearGradient(m - 170, 0, m + 170, 0), c = '88,48,96'; n.addColorStop(0, `rgba(${c},0)`); n.addColorStop(.42, `rgba(${c},.55)`); n.addColorStop(.58, `rgba(${c},.55)`); n.addColorStop(1, `rgba(${c},0)`); g.fillStyle = n; g.fillRect(m - 170, 0, 340, hz + 6); }
  // asfalto molhado: a cidade de cabeça para baixo
  g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = .24; g.translate(0, hz * 2); g.scale(1, -1); g.drawImage(TELA14, 0, 0, W, hz - 2, 0, hz - (H - hz), W, H - hz); g.restore();
  // postes, carros e luzes, do fundo para a frente
  const N = []; for (let z = Math.ceil((v + 3) / 17) * 17; z < v + 105; z += 17) N.push({ d: z - v, poste: (z / 17) % 2 ? 1 : -1 }); for (const c of p.carros) N.push(c); if (!dentro) N.push({ d: p.eu, x: p.x, eu: 1 }); N.sort((a, b) => b.d - a.d);
  for (const c of N) { const d = c.d, k = F / d;
    if (c.poste) { const l = c.poste, x = X(l * 4.6, d), y = Y(d), h = 6.4 * k, w = Math.max(1, .13 * k), bx = x - l * 1.5 * k; luz14(g, bx, y, 2.6 * k, .55 * k, '255,190,120', .3); g.fillStyle = '#14121e'; g.fillRect(Math.round(x), Math.round(y - h), Math.ceil(w), Math.ceil(h)); g.fillRect(Math.round(Math.min(x, bx)), Math.round(y - h), Math.ceil(1.5 * k), Math.ceil(w)); g.fillStyle = '#ffe8b8'; g.fillRect(Math.round(bx - .3 * k), Math.round(y - h + w), Math.ceil(.6 * k), Math.ceil(w)); luz14(g, bx, y - h + w, 1.5 * k, 1.5 * k, '255,200,130', .6); continue; }
    const f = c.eu ? c.x : c.faixa, x = X(f * LF, d), y = Y(d), e = k / 50, cor = c.eu ? 0 : c.cor; if (d < 2.6 && !c.eu) g.globalAlpha = cl((d - 1.6), 0, 1);
    if (c.eu) for (const o of [-26, 26]) luz14(g, x + o * e * .7, hz + (y - hz) * .62, 34 * e, 40 * e, '255,236,190', .2);
    g.fillStyle = 'rgba(6,4,12,.62)'; g.fillRect(Math.round(x - 45 * e), Math.round(y - 5 * e), Math.round(90 * e), Math.max(1, Math.round(6 * e))); for (const o of [-33, 33]) luz14(g, x + o * e, y + 12 * e, 13 * e, 26 * e, '255,40,60', .34);
    g.save(); g.translate(Math.round(x), Math.round(y)); if (c.gira) g.rotate(c.gira); if (c.eu) { g.rotate(cl((p.faixa - p.x) * .07, -.07, .07)); g.translate(0, Math.sin(tempo * 31) * .5); } g.drawImage(IMG.carros14, cor * 96, 0, 96, 80, Math.round(-48 * e), Math.round(-78 * e), Math.max(3, Math.round(96 * e)), Math.max(3, Math.round(80 * e))); g.restore(); g.globalAlpha = 1;
    for (const o of [-33, 33]) luz14(g, x + o * e, y - 33 * e, 20 * e, 13 * e, '255,50,70', c.eu && p.lentidao ? .95 : .5);
    if (c.eu) { g.fillStyle = '#c8d4f0'; for (let i = 0; i < 12; i++) { const a = (tempo * 3 + i * .37) % 1; g.globalAlpha = (1 - a) * .3; g.fillRect(Math.round(x + (i % 2 ? 1 : -1) * (30 + a * 26 + i % 4 * 3) * e), Math.round(y - (2 + Math.sin(a * 3) * 9) * e), 2, 1); } g.globalAlpha = 1; for (const o of p.fag) { g.fillStyle = o.t > .3 ? '#fff0b0' : '#ff9a48'; g.fillRect(Math.round(x + o.x), Math.round(y + o.y), 2, 2); } } }
  chove(g, W, H, dt, 1, dentro ? 0 : 70); const tr = p.treme > 0 ? Math.sin(tempo * 70) * 5 * p.treme : 0; cx.save(); cx.imageSmoothingEnabled = false; cx.drawImage(TELA14, tr - 6, dentro === 1 ? -40 : tr * .4 - 3, W * q + 12, 366); cx.restore();
}
function cabine14(p) {
  let t = 0; const q = pessoa('l14fantasma', { olho: 'firme', v: .5, vira: .5, sobr: 'calma' }), gota = [...Array(46)].map((_, i) => [(i * 73.7) % 480, (i * 41.3) % 140 + 24, 2 + i % 3]);
  return dt => {
    t += dt; p.viagem += 15 * dt; rua14(p, dt, { dentro: 1 }); const e = VW / 480, h = 360 / 228, tr = Math.sin(t * 23) * .5; cx.save(); cx.scale(e, h); cx.translate(0, tr);
    const lp = Math.abs(Math.sin(t * 1.5)); cx.fillStyle = '#c0d0f8'; for (const [x, y, s] of gota) { const y2 = 24 + (y + t * s * 6) % 138; cx.globalAlpha = .4; cx.fillRect(x, y2, 1, s + 1); } cx.globalAlpha = 1; cx.lineCap = 'round'; cx.strokeStyle = '#07060c'; cx.lineWidth = 3; for (const x of [96, 262]) { const a = -.25 - lp * 1.75; cx.beginPath(); cx.moveTo(x, 166); cx.lineTo(x + Math.cos(a) * 118, 166 + Math.sin(a) * 118); cx.stroke(); }
    cx.imageSmoothingEnabled = false; cx.drawImage(IMG.cabine14, -2, -2, 484, 232); cx.restore();
    // o olhar dele no retrovisor
    cx.save(); cx.beginPath(); cx.rect(208 * e, 18 * h, 64 * e, 16 * h); cx.clip(); animaGente(q, dt); cx.fillStyle = '#141428'; cx.fillRect(208 * e, 18 * h, 64 * e, 16 * h); cx.translate(240 * e, 26 * h + 101 * 1.7); cx.scale(1.7, 1.7); corpoGente(q); cx.restore(); luz14(cx, 240 * e, 26 * h, 60, 22, '120,140,220', .18);
    const mx = 168 * e, my = 172 * h; for (const [o, c, k] of [[-30, '90,220,255', .62 + .05 * Math.sin(t * 3)], [30, '255,80,100', .45 + .08 * Math.sin(t * 5)]]) { cx.fillStyle = '#07060c'; cx.beginPath(); cx.arc(mx + o * e, my + 8, 21 * e, 0, 7); cx.fill(); cx.strokeStyle = `rgb(${c})`; cx.lineWidth = 2; cx.beginPath(); cx.arc(mx + o * e, my + 8, 17 * e, 2.4, 2.4 + 4.6 * k); cx.stroke(); cx.strokeStyle = '#ffe8d8'; cx.beginPath(); cx.moveTo(mx + o * e, my + 8); cx.lineTo(mx + o * e + Math.cos(2.4 + 4.6 * k) * 13 * e, my + 8 + Math.sin(2.4 + 4.6 * k) * 13 * e); cx.stroke(); luz14(cx, mx + o * e, my + 8, 34 * e, 30 * e, c, .3); }
    cx.fillStyle = '#0a1420'; cx.fillRect(292 * e, 172 * h, 66 * e, 25 * h); cx.fillStyle = '#58c8e8'; for (let i = 0; i < 12; i++) { const a = 3 + Math.abs(Math.sin(t * 4 + i * 1.3)) * 15; cx.globalAlpha = .8; cx.fillRect((297 + i * 5) * e, (194 - a) * h, 3 * e, a * h); } cx.globalAlpha = 1; luz14(cx, 325 * e, 184 * h, 70, 40, '80,190,230', .22);
    cx.save(); cx.translate(mx, 360 + 46 * h); cx.rotate(Math.sin(t * .9) * .05); cx.imageSmoothingEnabled = false; cx.drawImage(IMG.volante14, -75 * h * 1.05, -92 * h * 1.05 - 40 * h, 150 * h * 1.05, 92 * h * 1.05); cx.restore();
    const u = (t * .8) % 1; luz14(cx, VW * (1.1 - u * 1.2), 250, 160, 120, Math.floor(t * .8) % 2 ? '255,90,130' : '255,190,120', .16 * Math.sin(u * 3.14)); veu6();
  };
}
function seta14(x, lado, p) {
  const y = VH - 92, w = 98, h = 76, k = area(x, y, w, h, () => { faixa14(p, lado); som('menu', .72); }, lado < 0 ? 'esq14' : 'dir14'); caixa(x, y, w, h, '#2c2834', { press: k ? 2 : 0, a: .82 }); const m = x + w / 2, v = y + h / 2; forma14(cx, '#0c0a12', [[m + lado * 19, v], [m - lado * 12, v - 21], [m - lado * 12, v + 21]]); forma14(cx, k ? '#ffe08c' : '#f4e8d8', [[m + lado * 15, v], [m - lado * 9, v - 16], [m - lado * 9, v + 16]]);
}
function hud14(p, sai) {
  if (p.sai > 0) return; const pt = Math.floor(p.pontos); cx.fillStyle = 'rgba(10,8,16,.72)'; cx.fillRect(14, 12, 196, 54); cx.fillStyle = '#c02c44'; cx.fillRect(14, 12, 4, 54); txt(pt, 28, 32, { t: 34 }); txt('RECORDE ' + Math.max(pt, S.rec14 || 0), 28, 55, { t: 17, c: '#c8b8c4' }); txt(Math.round(p.vel * 3.6) + ' km/h', 200, 32, { t: 20, a: 'right', c: '#e8c890' });
  const w = Math.min(250, VW - 360), x = VW / 2 - w / 2 + 20, k = cl(p.tempo / PISTA14.dura, 0, 1); cx.fillStyle = '#0c0a12'; cx.fillRect(x - 2, 20, w + 4, 10); cx.fillStyle = '#3c3448'; cx.fillRect(x, 22, w, 6); cx.fillStyle = '#c02c44'; cx.fillRect(x, 22, w * k, 6); cx.fillStyle = '#ffe9d8'; cx.fillRect(x + w * k - 2, 17, 5, 16);
  bot(VW - 102, 14, 88, 38, 'MENU', sai, { t: 20, id: 'menu14' }); if (!p.fim) { seta14(18, -1, p); seta14(VW - 116, 1, p); }
  if (p.aviso) { const b = p.frase[0] === 'C', e = 1 + Math.max(0, p.aviso - .75) * .6; cx.save(); cx.translate(VW / 2, 92); cx.scale(e, e); txt(p.frase, 0, 0, { t: 32, a: 'center', c: b ? '#ff7484' : '#ffe08c' }); cx.restore(); } else if (p.tempo < 5) txt('Desvie dos carros: troque de faixa', VW / 2, 92, { t: 24, a: 'center', c: '#f4e8d8', w: VW - 40 });
}
function* dirigindo14() {
  cenario(null); ROT.semPular = 1; Som.clima(.6); Som.musica(null); som('carro'); const p = novaDirecao14(); cena.tela = cabine14(novaDirecao14()); yield abre(.8); yield 3.4; yield some2(.35);
  let antes = 0, sai = 0; Som.musica('caca'); MODO = 'direcao14'; cena.tela = dt => rua14(p, PAUSA ? 0 : dt); cena.frente = () => hud14(p, () => { sai = 1; }); preto = 1; pretoV = -2;
  yield jogando(dt => { const l = Math.sign(C.dx); if (l && l !== antes) faixa14(p, l); antes = l; const r = passoDirecao14(p, dt); if (r === 'bate') som('pancada', .9); else if (r) som('corte', .4); if (p.sai > 2.6 && pretoV <= 0) pretoV = .7; return sai || p.acabou; });
  S.rec14 = Math.max(S.rec14 || 0, Math.floor(p.pontos)); salva(); cena.frente = null; if (sai) { paraMenu(); return; } MODO = 'cut'; preto = 1; pretoV = 0; cena.tela = null; yield .6; yield telaFinal(); paraMenu();
}
