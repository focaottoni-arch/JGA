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
const GENTE = { duda: { n: 'Duda', cab: ['#ffb8d8', '#f06ca8', '#a83878'], olho: ['#ffe06a', '#f09028', '#8c3418'], pele: ['#ffdcc4', '#ecab94'], roupa: ['#ffffff', '#c8d4f0', '#3868e0'], est: 'rabo', cach: '#40d0ff', bl: '#ff9080' } };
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
