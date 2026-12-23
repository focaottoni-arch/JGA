// Toda a arte é desenhada por código.
const novaTela = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]];
class Px {
  constructor(w, h) { this.w = w; this.h = h; this.d = new Array(w * h).fill(null); }
  p(x, y, c) { x |= 0; y |= 0; if (x >= 0 && y >= 0 && x < this.w && y < this.h) this.d[y * this.w + x] = c; return this; }
  q(x, y) { return x < 0 || y < 0 || x >= this.w || y >= this.h ? null : this.d[y * this.w + x]; }
  r(x, y, w, h, c) { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) this.p(x + i, y + j, c); return this; }
  // elipse sombreada; dit = pontilhado entre tons
  e(cx, cy, rx, ry, rp, dit = 0) {
    if (typeof rp === 'string') rp = [rp];
    for (let y = Math.floor(cy - ry); y <= cy + ry; y++) for (let x = Math.floor(cx - rx); x <= cx + rx; x++) {
      const nx = (x + .5 - cx) / rx, ny = (y + .5 - cy) / ry, r = nx * nx + ny * ny; if (r > 1) continue;
      let l = (1 - (nx * -.5 + ny * -.62 + Math.sqrt(1 - r) * .6)) * .62; if (dit) l += (BAYER[y & 3][x & 3] / 16 - .5) * dit;
      this.p(x, y, rp[lim(Math.floor(l * rp.length), 0, rp.length - 1)]);
    } return this;
  }
  // bloco arredondado com volume de cilindro
  b(x, y, w, h, rp, q = 1) {
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
      const k = Math.min(i, w - 1 - i) + Math.min(j, h - 1 - j); if (k < q) continue;
      const u = i / w; this.p(x + i, y + j, rp[j === 0 || u < .14 ? 0 : u < .55 ? 1 : u < .86 ? 2 : 3]);
    } return this;
  }
  l(x0, y0, x1, y1, c, e = 1) { const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1); for (let i = 0; i <= n; i++) this.r(ri(x0 + (x1 - x0) * i / n), ri(y0 + (y1 - y0) * i / n), e, e, c); return this; }
  m(x, y, linhas, pal) { linhas.forEach((s, j) => [...s].forEach((c, i) => { if (pal[c]) this.p(x + i, y + j, pal[c]); })); return this; }
  olhos(x, y, d, h = 2, c = '#2a1426') { for (const k of [0, d]) { this.r(x + k, y, 2, h, c); this.p(x + k, y, '#fff'); } return this; }
  g(pts, c) { // polígono
    const ys = pts.map(p => p[1]); for (let y = Math.floor(Math.min(...ys)); y <= Math.max(...ys); y++) { const xs = []; pts.forEach(([x1, y1], i) => { const [x2, y2] = pts[(i + 1) % pts.length], Y = y + .5; if ((y1 <= Y && y2 > Y) || (y2 <= Y && y1 > Y)) xs.push(x1 + (Y - y1) / (y2 - y1) * (x2 - x1)); }); xs.sort((a, b) => a - b); for (let i = 0; i + 1 < xs.length; i += 2) for (let x = Math.round(xs[i]); x < Math.round(xs[i + 1]); x++) this.p(x, y, c); } return this;
  }
  o(c = TINTA) { // contorno
    const n = this.d.slice();
    for (let y = 0; y < this.h; y++) for (let x = 0; x < this.w; x++) if (!this.q(x, y) && (this.q(x - 1, y) || this.q(x + 1, y) || this.q(x, y - 1) || this.q(x, y + 1))) n[y * this.w + x] = c;
    this.d = n; return this;
  }
  fim() {
    const mk = f => { const c = novaTela(this.w, this.h), x = c.getContext('2d'); this.d.forEach((k, i) => { if (k) { x.fillStyle = f || k; x.fillRect(i % this.w, i / this.w | 0, 1, 1); } }); return c; };
    const c = mk(), vira = a => { const f = novaTela(this.w, this.h), x = f.getContext('2d'); x.translate(this.w, 0); x.scale(-1, 1); x.drawImage(a, 0, 0); return f; };
    const b = mk('#fff'); return { c, f: vira(c), b, bf: vira(b), w: this.w, h: this.h };
  }
}
const spr = (w, h, fn) => { const p = new Px(Math.ceil(w), Math.ceil(h)); fn(p); return p.o().fim(); };
// desenha sprite: x,y = centro-base
function des(sp, x, y, { v = 0, sx = 1, sy = 1, br = 0, al = 1, cx = g } = {}) {
  const im = br ? (v ? sp.bf : sp.b) : (v ? sp.f : sp.c), w = ri(sp.w * sx), h = ri(sp.h * sy);
  if (al < 1) cx.globalAlpha = al; cx.drawImage(im, ri(x - w / 2), ri(y - h), w, h); if (al < 1) cx.globalAlpha = 1;
}



const SP = {};
const hx = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16));
// ---------- personagens: um só molde de rosto, muitos cabelos ----------
// cab: [luz, base, sombra]; olho: [claro, base, escuro]
const PELES = [['#ffdcc4', '#ecab94'], ['#d89c74', '#a86c58'], ['#985c48', '#6c3c38'], ['#f0bc94', '#c48470']];
const GENTE = {
  yumi: { n: 'Yumi', cab: ['#5c78b8', '#2c3870', '#181c44'], olho: ['#fff0a0', '#e88830', '#702c28'], pele: PELES[0], roupa: ['#ffc838', '#d88828', '#ffffff'], est: 'rabo', cach: '#e8303c', bl: '#ff9080' },
  toshio: { n: 'Seu Toshio', cab: ['#ffffff', '#d4d0dc', '#9890a8'], olho: ['#ffd890', '#704830', '#402828'], pele: PELES[3], roupa: ['#4868a8', '#304478', '#ffffff'], est: 'curto', velha: 1 },
  davi: { n: 'Davi', cab: ['#ff9090', '#d83848', '#841c3c'], olho: ['#a8f0ff', '#3c8ce0', '#1c2c80'], pele: PELES[1], roupa: ['#30c8c0', '#188890', '#ffffff'], est: 'espeto' },
  bia: { n: 'Bia', cab: ['#c08858', '#7c4c34', '#482830'], olho: ['#c0f0a0', '#58a858', '#205038'], pele: PELES[0], roupa: ['#58a868', '#387850', '#ffffff'], est: 'longo', bl: '#ff9c94' },
  nilo: { n: 'Nilo', cab: ['#584870', '#2c2040', '#181028'], olho: ['#ffd890', '#a86830', '#502818'], pele: PELES[2], roupa: ['#5878c0', '#384c88', '#ffd84a'], est: 'cacho', serio: 1 },
  cida: { n: 'Cida', cab: ['#ffb060', '#d86830', '#903828'], olho: ['#d0c0ff', '#7860d0', '#342870'], pele: PELES[3], roupa: ['#a85090', '#703068', '#ffe090'], est: 'coque', bl: '#f08c7c', brinco: '#ffd84a' },
  leo: { n: 'Léo', cab: ['#a0f0d0', '#38a890', '#1c5c60'], olho: ['#ffc0f0', '#d058b8', '#702068'], pele: PELES[1], roupa: ['#383050', '#201830', '#e8405c'], est: 'curto', bl: '#d87860', brinco: '#fff' },
};
const _bst = {};
function busto(id, ex = 'normal') {
  const k = id + ex; if (_bst[k]) return _bst[k]; const d = GENTE[id], [cl, cb, cs] = d.cab, [pl, ps] = d.pele, [r0, r1, r2] = d.roupa, L = '#2c1838';
  return _bst[k] = spr(96, 104, p => {
    // cabelo de trás
    if (d.est === 'rabo') { p.g([[66, 18], [84, 10], [93, 26], [88, 40], [94, 58], [82, 78], [84, 60], [74, 46], [66, 34]], cb).g([[80, 26], [88, 40], [94, 58], [82, 78], [84, 60], [78, 44]], cs).g([[72, 18], [83, 13], [87, 22], [78, 22]], cl); p.g([[22, 30], [74, 30], [72, 66], [66, 58], [30, 58], [24, 66]], cs); }
    if (d.est === 'longo') { p.g([[18, 30], [78, 30], [86, 100], [74, 90], [70, 103], [26, 103], [22, 90], [10, 100]], cs).g([[18, 34], [28, 34], [24, 88], [12, 96]], cb).g([[70, 34], [78, 34], [84, 96], [74, 86]], cb); }
    if (d.est === 'espeto') p.g([[20, 40], [12, 50], [20, 52], [16, 64], [28, 60], [68, 60], [80, 64], [76, 52], [84, 50], [76, 40]], cs);
    if (d.est === 'curto') p.g([[20, 34], [76, 34], [82, 62], [74, 70], [22, 70], [14, 62]], cs);
    if (d.est === 'coque') { p.e(48, 9, 11, 9, [cl, cb, cs]); p.r(42, 15, 13, 2, '#e8405c'); p.g([[24, 34], [72, 34], [72, 58], [24, 58]], cs); }
    // corpo
    p.g([[41, 62], [55, 62], [56, 80], [40, 80]], ps); p.g([[38, 76], [58, 76], [78, 84], [86, 104], [10, 104], [18, 84]], r0).g([[62, 78], [78, 84], [86, 104], [68, 104]], r1);
    if (d.xad) for (let y = 78; y < 104; y++) for (let x = 8; x < 88; x++) { const q = p.q(x, y); if (q !== r0 && q !== r1) continue; const u = (x + 2) % 12, v = (y + 3) % 12; if (u < 2 && v < 2) p.p(x, y, '#fff'); else if (u < 2 || v < 2) p.p(x, y, d.xad); else if (u > 5 && v > 5) p.p(x, y, r1); }
    if (d.lenco) p.g([[36, 74], [60, 74], [68, 82], [48, 98], [28, 82]], d.lenco).g([[48, 86], [60, 78], [68, 82], [48, 98]], '#a82848');
    if (id === 'akari' || id === 'super') { p.g([[37, 75], [48, 92], [59, 75], [70, 82], [50, 100], [46, 100], [26, 82]], r2).g([[41, 74], [55, 74], [48, 88]], ps).g([[48, 90], [38, 97], [40, 104], [48, 97], [56, 104], [58, 97]], '#e8405c').r(46, 90, 5, 5, '#ff8098'); p.l(30, 83, 45, 96, '#fff').l(66, 83, 51, 96, '#fff'); }
    else if (d.est === 'espeto') { p.g([[36, 72], [48, 84], [60, 72], [64, 80], [52, 104], [44, 104], [32, 80]], r1).r(47, 84, 3, 20, r2).g([[36, 72], [44, 84], [36, 88], [30, 78]], '#5858a0').g([[60, 72], [52, 84], [60, 88], [66, 78]], '#5858a0'); }
    else if (d.lenco) p.r(45, 88, 6, 5, '#fff'); else if (d.fone) p.g([[38, 74], [58, 74], [62, 84], [48, 90], [34, 84]], r2).r(40, 94, 16, 10, r2).r(43, 96, 10, 6, '#30c0b0'); else if (d.velha) p.g([[38, 75], [48, 98], [58, 75], [64, 78], [50, 104], [44, 104], [32, 78]], r2).g([[42, 74], [54, 74], [48, 90]], ps); else p.g([[38, 75], [58, 75], [66, 82], [48, 88], [30, 82]], r2);
    // rosto
    p.e(24, 46, 4, 6, pl).e(72, 46, 4, 6, ps); p.g([[24, 28], [72, 28], [73, 48], [68, 58], [54, 69], [48, 71], [42, 69], [28, 58], [23, 48]], pl); p.g([[68, 30], [73, 30], [73, 48], [68, 58], [54, 69], [48, 71], [62, 58], [68, 46]], ps); p.g([[26, 28], [71, 28], [70, 35], [56, 33], [48, 37], [38, 33], [27, 37]], ps);
    // olhos
    const [o0, o1, o2] = d.olho, fecha = ex === 'feliz' || (d.velha && ex !== 'brava' && ex !== 'surpresa'), peq = d.velha || d.serio ? 1 : 0;
    for (const s of [0, 1]) { const x = s ? 53 : 31, X = i => s ? x + 11 - i : x + i; if (fecha) { for (let i = 0; i < 12; i++) p.r(X(i), 48 - ri(Math.sin(i / 11 * Math.PI) * 4), 1, 2, L); continue; }
      const h = ex === 'surpresa' ? 15 : ex === 'brava' ? 11 : 13 - peq * 2, y = 52 - h + 1; p.r(x + 1, y, 10, h, '#fff').r(x + 1, y, 10, 2, '#d0c8e0'); const w = ex === 'surpresa' ? 5 : 7, ox = x + 2 + (w < 7 ? 1 : 0) + (s ? -0 : 1); p.r(ox, y + 1, w, h - 1, o1).r(ox, y + 1, w, Math.ceil(h * .4), o2).r(ox + 1, y + h - 4, w - 2, 3, o0).r(ox + (w >> 1), y + 4, w > 6 ? 2 : 1, h - 8, o2).r(ox + 1, y + 2, 3, 3, '#fff').p(ox + w - 2, y + h - 3, '#fff'); if (d.risco) p.r(ox, y + 5, w, 1, '#fff').r(ox, y + 8, w, 1, '#383050');
      for (let i = -1; i < 12; i++) p.r(X(i), y - 1 - (i > 1 && i < 9 ? 1 : 0) + (ex === 'brava' ? ri((i - 4) * .3) : ex === 'triste' ? ri((4 - i) * .25) : 0), 1, 2, L); p.r(X(-1), y, 1, 4, L); p.r(x + 3, y + h, 6, 1, ps); if (ex === 'triste') p.r(X(1), y + h - 1, 2, 4, '#c0f0ff'); }
    for (const s of [0, 1]) for (let i = 0; i < 10; i++) { const x = s ? 63 - i : 32 + i, y = ex === 'brava' ? 33 + i * .5 : ex === 'triste' ? 36 - i * .45 : ex === 'surpresa' ? 30 - Math.sin(i / 9 * 3) : 35 - Math.sin(i / 9 * 3) * 1.5; p.r(x, y, 1, 2, cs); }
    if (d.velha) p.r(27, 55, 4, 1, ps).r(64, 55, 4, 1, '#b07c78').r(37, 60, 1, 4, ps).r(58, 60, 1, 4, ps); else if (!d.serio && !d.risco) for (const x of [28, 60]) { p.r(x, 55, 7, 2, d.bl || '#ff9c98'); if (ex === 'corada') { p.r(x - 1, 53, 9, 5, d.bl); for (const i of [1, 4, 7]) p.r(x + i, 53, 1, 4, '#fff0e8'); } } if (d.sarda) for (const [a, b] of [[30, 54], [33, 56], [36, 54], [61, 54], [64, 56], [67, 54]]) p.p(a, b, '#c07860'); p.r(48, 56, 1, 2, ps);
    // boca
    if (ex === 'corada') { p.r(45, 62, 6, 1, L).p(44, 61, L).p(51, 61, L); } else if (ex === 'feliz') p.g([[42, 60], [55, 60], [52, 67], [45, 67]], '#b03050').r(43, 60, 11, 1, '#fff').r(46, 65, 5, 2, '#ff8080'); else if (ex === 'brava') p.g([[43, 61], [54, 61], [56, 66], [41, 66]], '#902848').r(43, 61, 11, 2, '#fff'); else if (ex === 'surpresa') p.e(48.5, 63, 3, 4, '#902848'); else if (ex === 'triste') p.r(45, 63, 7, 1, L).p(44, 64, L).p(52, 64, L); else p.r(45, 62, 7, 1, L).p(d.serio || d.risco ? 44 : 52, 61, L);
    if (id === 'toshio') p.g([[48, 57], [58, 60], [64, 66], [54, 63], [48, 61], [42, 63], [32, 66], [38, 60]], '#fff').r(40, 61, 16, 1, '#b8b0c8');
    // franja
    const tri = (a, c) => p.g(a, c); if (d.est === 'rabo') { tri([[20, 38], [22, 18], [36, 6], [54, 4], [70, 12], [77, 28], [76, 44], [71, 34], [67, 46], [62, 30], [55, 42], [49, 28], [41, 44], [37, 30], [29, 46], [26, 34], [22, 48]], cb); tri([[70, 14], [77, 28], [76, 44], [71, 34], [67, 46], [63, 30]], cs); tri([[30, 14], [48, 8], [62, 12], [60, 16], [47, 13], [33, 19]], cl); tri([[24, 40], [20, 40], [18, 66], [24, 60]], cb); tri([[72, 40], [76, 40], [78, 66], [72, 60]], cs); tri([[52, 5], [60, -2], [58, 7]], cb); p.r(68, 12, 6, 9, d.cach).r(72, 12, 2, 9, '#c87830'); }
    if (d.orelha) { tri([[24, 18], [18, -2], [38, 8]], cb); tri([[26, 14], [22, 3], [34, 9]], '#ff8098'); tri([[62, 8], [80, -2], [74, 18]], cb); tri([[66, 9], [76, 3], [72, 14]], '#ff8098'); }
    if (d.est === 'espeto') { tri([[18, 46], [12, 34], [19, 34], [14, 20], [25, 22], [24, 8], [37, 14], [44, 1], [52, 12], [66, 3], [66, 14], [80, 12], [75, 24], [85, 30], [77, 34], [81, 46], [73, 40], [66, 30], [66, 46], [56, 32], [48, 50], [42, 30], [33, 42], [31, 30], [24, 38]], cb); tri([[66, 14], [80, 12], [75, 24], [85, 30], [77, 34], [81, 46], [73, 40], [66, 28], [70, 22]], cs); tri([[30, 18], [44, 10], [58, 14], [56, 19], [44, 16], [32, 24]], cl); }
    if (d.est === 'curto') { tri([[18, 56], [18, 24], [30, 8], [50, 4], [68, 9], [78, 26], [78, 58], [71, 50], [70, 34], [30, 32], [26, 50]], cb); tri([[70, 14], [78, 26], [78, 58], [71, 50], [70, 34], [66, 26]], cs); tri([[28, 32], [60, 26], [66, 40], [56, 34], [46, 42], [44, 34], [34, 43]], cb); tri([[28, 16], [44, 9], [60, 12], [58, 17], [44, 14], [30, 22]], cl); if (d.fone) p.b(13, 34, 9, 18, ['#fff', '#ff5a8c', '#c02868', '#701848'], 2).b(74, 34, 9, 18, ['#fff', '#ff5a8c', '#c02868', '#701848'], 2); if (d.fone) for (let i = 0; i < 60; i++) { const a = Math.PI + i / 59 * Math.PI; p.r(48 + Math.cos(a) * 32, 36 + Math.sin(a) * 34, 2, 3, '#fff'); } }
    if (d.est === 'cacho') { for (const [x, y, r] of [[22, 36, 7], [20, 25, 8], [27, 15, 9], [38, 9, 10], [51, 7, 10], [63, 11, 9], [73, 20, 9], [76, 32, 7], [36, 22, 9], [50, 20, 9], [62, 24, 8], [29, 28, 6]]) p.e(x, y, r, r, [cl, cb, cb, cs]); }
    if (d.brinco) p.r(23, 54, 2, 4, d.brinco).r(72, 54, 2, 4, d.brinco);
    if (d.est === 'coque') { tri([[21, 44], [23, 24], [36, 14], [60, 14], [73, 24], [75, 44], [68, 32], [50, 22], [28, 34]], cb); tri([[62, 16], [73, 24], [75, 44], [68, 32], [58, 26]], cs); tri([[34, 18], [48, 15], [58, 18], [48, 19]], cl); }
    if (d.est === 'longo') { tri([[17, 60], [18, 24], [32, 7], [52, 4], [70, 10], [79, 28], [79, 60], [72, 48], [70, 32], [64, 34], [62, 46], [56, 34], [48, 32], [44, 50], [34, 34], [31, 56], [26, 36], [24, 50]], cb); tri([[70, 12], [79, 28], [79, 60], [72, 48], [70, 32], [66, 24]], cs); tri([[30, 18], [46, 10], [60, 13], [58, 18], [46, 15], [32, 24]], cl); }
  });
}
// close dos olhos, para o golpe especial
const _olh = {};
function closeOlhos(id) { if (_olh[id]) return _olh[id]; const d = GENTE[id], c = novaTela(W, 58), x = c.getContext('2d'), r = (a, b, w, h, k) => { x.fillStyle = k; x.fillRect(ri(a), ri(b), ri(w), ri(h)); }; r(0, 0, W, 58, d.pele[0]); for (let y = 0; y < 58; y++) r(270 + y * .4, y, 60, 1, d.pele[1]); for (let y = 0; y < 20; y++) r(0, y, W, 1, y < 13 + Math.sin(y) ? d.pele[1] : d.pele[0]);
  for (const s of [0, 1]) { const X = (u) => s ? 236 - u : 84 + u; const f = (u, y, w, h, k) => r(s ? X(u + w) : X(u), y, w, h, k); for (let y = 18; y < 52; y++) { const l = 40 - Math.max(0, y - 42) * 2.2; f(-l + 4, y, l * 2 - 8, 1, '#fff'); } for (let y = 16; y < 51; y++) { const q = (y - 33) / 18, l = Math.sqrt(Math.max(0, 1 - q * q)) * 18; f(-l, y, l * 2, 1, y < 28 ? d.olho[2] : y < 41 ? d.olho[1] : d.olho[0]); } f(-5, 26, 10, 15, d.olho[2]); r(X(0) - 13, 21, 9, 9, '#fff'); r(X(0) + 6, 40, 5, 5, '#fff'); for (let i = -42; i < 40; i++) f(i, 17 + i * .1 - Math.cos(i / 42 * 1.4) * 5 + 2, 1, 6, '#2c1838'); f(-44, 14, 6, 16, '#2c1838'); for (let i = -36; i < 38; i++) f(i, 3 + i * .15, 1, 5, d.cab[2]); }
  const tr = (a, w, h, k) => { for (let y = 0; y < h; y++) r(a - w * (1 - y / h) / 2 + y * .2, y, w * (1 - y / h), 1, k); }; for (const [a, w, h] of [[10, 60, 58], [52, 40, 30], [120, 44, 34], [160, 40, 50], [204, 40, 28], [272, 46, 36], [312, 60, 58]]) { tr(a, w + 6, h + 5, d.cab[2]); tr(a, w, h, d.cab[1]); tr(a - w * .15, w * .3, h * .5, d.cab[0]); } return _olh[id] = c; }
// ---------- bonecos do jogo ----------
function chibi(id, q, pose = '', chap) { const d = GENTE[id], [cl, cb, cs] = d.cab, [r0, r1, r2] = d.roupa, [pl, ps] = d.pele, moça = !['davi', 'nilo', 'toshio', 'leo'].includes(id); return spr(32, 36, p => {
  const s = q === 1 || q === 3 ? 1 : 0, y = 4 + s, a = q === 1 ? 3 : q === 3 ? -3 : 0, X = pose === 'corre' ? 2 : 0;
  if (d.est === 'rabo') p.g([[11, 5 + y], [3, 3 + y + s], [0, 11 + y], [3, 17 + y - s * 2], [6, 11 + y], [11, 11 + y]], cb).g([[3, 9 + y], [0, 11 + y], [3, 17 + y - s * 2], [6, 11 + y]], cs); if (d.est === 'longo') p.g([[8, 6 + y], [24, 6 + y], [25, 25 + y], [21, 22 + y], [11, 25 + y], [6, 22 + y]], cs); if (d.est === 'coque') p.e(14, 1.5 + y, 3.6, 3, [cl, cb, cs]);
  p.r(12 + a, 28, 3, 5, moça ? ps : r1).r(17 - a, 28, 3, 5, moça ? pl : r1).r(12 + a, 33, 4, 2, '#583048').r(17 - a, 33, 4, 2, '#583048');
  p.g([[12 + X, 17 + y], [20 + X, 17 + y], [21, 24 + y], [11, 24 + y]], r0).r(18 + X, 18 + y, 2, 5, r1); if (moça && !d.velha) p.g([[11, 23 + y], [21, 23 + y], [23, 30 + s], [9, 30 + s]], r2); else p.g([[11, 23 + y], [21, 23 + y], [22, 31], [10, 31]], d.velha ? r1 : r1); if (d.est === 'rabo') p.r(12 + X, 17 + y, 8, 2, r2).r(15 + X, 18 + y, 3, 3, '#e8405c');
  p.r(9 + X + (pose === 'golpe' ? 12 : 0), 18 + y, pose === 'golpe' ? 5 : 3, pose === 'golpe' ? 3 : 6, r0).r(pose === 'golpe' ? 24 : 9 + X, pose === 'golpe' ? 18 + y : 23 + y, 2, 2, pl); if (pose !== 'golpe') p.r(20 + X, 18 + y, 2, 5, r1).r(20 + X, 22 + y, 2, 2, pl);
  p.b(9 + X, 5 + y, 15, 13, [pl, pl, pl, ps], 2); for (const ex of [14, 20]) p.r(ex + X, 10 + y, 2, 5, d.olho[2]).r(ex + X, 12 + y, 2, 2, d.olho[1]).p(ex + X, 10 + y, '#fff'); if (d.velha) p.r(14 + X, 11 + y, 3, 1, '#402c3c').r(20 + X, 11 + y, 3, 1, '#402c3c'); p.r(18 + X, 16 + y, 2, 1, '#a04858');
  p.g([[7 + X, 13 + y], [8 + X, 4 + y], [13 + X, y], [21 + X, y], [25 + X, 5 + y], [25 + X, 11 + y], [22 + X, 7 + y], [20 + X, 11 + y], [17 + X, 7 + y], [14 + X, 11 + y], [12 + X, 8 + y], [11 + X, 16 + y], [8 + X, 17 + y]], cb).g([[7 + X, 13 + y], [8 + X, 8 + y], [11 + X, 8 + y], [11 + X, 16 + y], [8 + X, 17 + y]], cs).r(14 + X, 2 + y, 6, 1, cl); if (d.est === 'espeto') p.g([[8, 6 + y], [4, 2 + y], [11, 2 + y], [12, -2 + y], [17, 1 + y], [22, -2 + y], [22, 3 + y]], cb); if (d.orelha) p.g([[9 + X, 5 + y], [8 + X, -2 + y], [14 + X, 2 + y]], cb).g([[19 + X, 2 + y], [25 + X, -2 + y], [24 + X, 5 + y]], cb); if (d.fone) p.r(9, 9 + y, 3, 6, '#ff5a8c'); if (d.est === 'cacho') for (const [a, b] of [[8, 8], [9, 3], [14, 1], [20, 1], [24, 5], [12, 6], [18, 5]]) p.e(a + X, b + y, 3.4, 3.4, [cl, cb, cs]); if (chap) p.r(4 + X, 4 + y, 25, 3, '#c89040').r(4 + X, 4 + y, 25, 1, '#ffe090').r(9 + X, -1 + y, 15, 5, '#f0c868').r(9 + X, 2 + y, 15, 2, '#e84858'); if (d.cach) p.r(9 + X, 4 + y, 2, 4, d.cach); }); }
