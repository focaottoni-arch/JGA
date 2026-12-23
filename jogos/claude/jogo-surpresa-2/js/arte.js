// Toda a arte é desenhada por código. Luz vem de cima; o escuro é um pontilhado de verdade.
const R = {
  ouro: ['#fff6c8', '#ffd27a', '#e8963e', '#a85a34'], verm: ['#ffab8f', '#ee5a4f', '#b03050', '#6a1e48'], azul: ['#d4f4ff', '#7cc4ec', '#4080c0', '#2a4a88'], metal: ['#f4f8ff', '#b8c4dc', '#7484a8', '#404c74'],
  verde: ['#d8f8a0', '#7cc870', '#3c8868', '#205058'], roxo: ['#f0c0f8', '#b070d8', '#7040a8', '#402468'], rosa: ['#ffe0ec', '#ff9cc0', '#d85a98', '#883470'], cinza: ['#c8d0e8', '#8088b0', '#505880', '#303458'], preto: ['#5a6490', '#30386a', '#1c2248', '#10142c'],
  areia: ['#fff0c8', '#e8c088', '#b88868', '#785058'], branco: ['#ffffff', '#e4ecf8', '#a8b8d8', '#6878a8'], ciano: ['#ecfffc', '#8cf4e4', '#40b8c8', '#286c98'], laranja: ['#ffe0a0', '#ff9c50', '#d85a40', '#883450'], pele: ['#ffdcc0', '#e0a080', '#b06c68', '#704458'],
};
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
function criarSprites() {
  const olho = (p, x, y, c = TINTA) => p.r(x, y, 2, 2, '#fff').p(x + 1, y + 1, c);
  // submarino: 2 quadros de hélice; olha para a direita
  SP.sub = [0, 1].map(f => spr(30, 22, p => {
    p.r(2, f ? 7 : 9, 2, f ? 9 : 5, '#b8c4dc').r(4, 11, 3, 2, '#7484a8').e(15, 12.5, 10, 6.4, R.ouro, .3).b(11, 3, 9, 5, R.ouro, 1).r(13, 1, 1, 3, '#7484a8').r(13, 1, 4, 1, '#b8c4dc').r(7, 16, 16, 1, '#a85a34').r(9, 9, 1, 7, '#e8963e');
    p.e(19, 12, 4, 4, ['#7484a8', '#404c74']).e(19, 12, 3, 3, ['#bff4ff', '#6cc4e8', '#3a7ab8']).m(17, 10, ['a..a', 'aaaa', 'abab', 'aaaa'], { a: '#1c1a34', b: '#ffe768' }).p(26, 12, '#fff6c8').p(26, 13, '#fff6c8').r(12, 18, 8, 1, '#7484a8');
  }));
  SP.arpao = spr(12, 7, p => p.r(1, 3, 8, 1, '#f4f8ff').r(7, 2, 2, 3, '#b8c4dc').p(9, 3, '#fff'));
  // vozes
  SP.gato = spr(28, 28, p => { p.e(14, 24, 9, 6, R.preto).e(14, 14, 9, 8, R.preto).m(5, 3, ['a.....', 'aa....', 'aba...', 'abba..'], { a: '#30386a', b: '#d85a98' }).m(17, 3, ['.....a', '....aa', '...aba', '..abba'], { a: '#30386a', b: '#d85a98' }); p.e(10.5, 13, 2.6, 3, ['#fff6a0', '#ffd23e']).e(18, 13, 2.6, 3, ['#fff6a0', '#ffd23e']).r(10, 11, 1, 4, TINTA).r(17, 11, 1, 4, TINTA).r(13, 17, 2, 1, '#ff9cc0').r(4, 17, 4, 1, '#8088b0').r(20, 17, 4, 1, '#8088b0').r(8, 21, 12, 2, '#ee5a4f').e(14, 24, 1.6, 1.6, R.ouro); });
  SP.ivone = spr(28, 28, p => { p.e(14, 28, 11, 8, R.azul).e(14, 13, 8, 9, R.pele).e(14, 6, 9, 5, R.laranja).e(6, 12, 3, 6, R.laranja).e(22, 12, 3, 6, R.laranja).olhos(10, 12, 7, 3).r(12, 18, 5, 1, '#b03050').r(3, 10, 3, 7, '#404c74').r(22, 10, 3, 7, '#404c74').r(5, 4, 18, 1, '#b8c4dc').l(5, 17, 10, 20, '#b8c4dc').p(10, 20, '#ee5a4f'); });
  SP.amalia = spr(28, 28, p => { p.e(14, 28, 11, 8, R.verde).e(14, 14, 7, 8, ['#d8f0f0', '#a8d0d8', '#78a0b8', '#486890']).e(14, 7, 8, 5, R.branco).e(6, 15, 3, 9, R.branco).e(22, 15, 3, 9, R.branco).olhos(10, 13, 6, 3).r(12, 19, 4, 1, '#486890').r(6, 5, 16, 2, '#7484a8'); });
  SP.ela = spr(28, 28, p => { p.e(14, 15, 12, 11, R.preto, .4); for (const [x, y, r] of [[9, 12, 3.4], [19, 12, 3.4], [14, 19, 1.8], [5, 18, 1.3], [23, 18, 1.3]]) p.e(x, y, r, r, R.ciano).p(x, y, TINTA); });
  // tesouros
  SP.concha = spr(12, 11, p => { p.e(6, 6, 4.6, 4, R.rosa); for (const x of [3, 6, 8]) p.l(6, 9, x, 3, '#d85a98'); }); SP.perola = spr(10, 10, p => p.e(5, 5, 3.6, 3.6, ['#fff', '#f4e8ff', '#c8b8e8', '#8878b8']));
  SP.coral = spr(13, 13, p => p.l(6, 11, 6, 5, '#ee5a4f', 2).l(6, 8, 2, 4, '#ee5a4f', 2).l(7, 7, 10, 3, '#b03050', 2).p(2, 3, '#ffab8f').p(6, 4, '#ffab8f').p(10, 2, '#ffab8f')); SP.ambar = spr(12, 12, p => p.e(6, 6, 4.4, 4.6, R.ouro).p(6, 7, '#6a1e48').p(7, 6, '#6a1e48').p(5, 6, '#6a1e48'));
  SP.moeda = spr(11, 11, p => p.e(5.5, 5.5, 4, 4, R.ouro).r(5, 3, 1, 5, '#a85a34')); SP.relogio = spr(13, 14, p => p.e(6.5, 8, 4.8, 4.8, R.ouro).e(6.5, 8, 3.2, 3.2, '#fff').r(6, 6, 1, 3, TINTA).r(6, 8, 3, 1, TINTA).r(5, 1, 3, 2, '#e8963e'));
  SP.cristal = spr(12, 14, p => { for (let y = 0; y < 11; y++) { const w = y < 4 ? 2 + y * 2 : 8 - (y - 4); p.r(6 - (w >> 1), y + 1, w, 1, '#4080c0').r(6 - (w >> 1), y + 1, w >> 1, 1, '#7cc4ec'); } p.r(4, 4, 1, 4, '#d4f4ff'); }); SP.opala = spr(12, 12, p => p.e(6, 6, 4.6, 4.2, R.ciano).p(4, 7, '#ff9cc0').p(7, 4, '#ffd27a').p(8, 7, '#b070d8').p(6, 8, '#ff9cc0'));
  SP.osso = spr(14, 12, p => p.l(3, 9, 10, 2, '#e4ecf8', 2).e(3, 8, 2, 2, R.branco).e(5, 10, 1.6, 1.6, R.branco).e(10, 2.6, 2, 2, R.branco).e(12, 4, 1.6, 1.6, R.branco)); SP.negra = spr(14, 14, p => { for (let i = 0; i < 5; i++) { const a = i / 5 * PI2 - Math.PI / 2; p.l(7, 7, 7 + Math.cos(a) * 5, 7 + Math.sin(a) * 5, '#b03050', 2); } p.e(7, 7, 3, 3, R.preto).p(6, 6, '#ffab8f'); });
  SP.garrafa = spr(11, 17, p => p.b(2, 6, 7, 10, ['#d8f8e8', '#80c8b0', '#48907c', '#285c5c'], 1).r(4, 2, 3, 4, '#80c8b0').r(4, 1, 3, 2, '#b88868').r(4, 8, 3, 6, '#fff0c8').r(4, 10, 3, 1, '#b88868')); SP.amostra = spr(10, 10, p => p.e(5, 5, 3.4, 3.4, R.verde).p(4, 4, '#fff'));
  SP.frag = [0, 1].map(f => spr(22, 26, p => { for (let y = 0; y < 21; y++) { const w = y < 8 ? 2 + y * 2 : Math.max(1, 16 - (y - 8) * 1.2 | 0); p.r(11 - (w >> 1), y + 2, w, 1, '#ffd27a').r(11 - (w >> 1), y + 2, w >> 1, 1, '#fff6c8').r(11 + (w >> 1) - 2, y + 2, 2, 1, '#e8963e'); } p.l(8 + f * 3, 7, 6 + f * 3, 13, '#fff', 1); }));
  SP.est = [0, 1].map(f => spr(34, 32, p => { p.e(17, 13, 13, 11, f ? ['#fff6c8', '#8cf4e4', '#40b8c8', '#286c98'] : R.cinza, .5).r(4, 14, 26, 4, '#7484a8').r(4, 14, 26, 1, '#f4f8ff').r(7, 18, 3, 11, '#7484a8').r(24, 18, 3, 11, '#404c74').r(5, 28, 24, 2, '#7484a8').r(15, 1, 4, 3, f ? '#ffd27a' : '#505880'); })); SP.coracao = [0, 1].map(f => spr(11, 11, p => p.m(1, 1, ['.aa.aa.', 'abaaaac', 'abaaaac', 'aaaaaac', '.aaaac.', '..aac..', '...c...'], f ? { a: '#ee5a4f', b: '#ffab8f', c: '#b03050' } : { a: '#30386a', b: '#505880', c: '#1c2248' })));
  // bichos: 2 quadros cada, olhando para a direita
  const d2 = fn => [0, 1].map(fn), peixe = (rp, rx, ry, cauda, extra) => d2(f => spr(rx * 2 + 12, ry * 2 + 8, p => { const cx = rx + 7, cy = ry + 4; for (let i = 0; i < 5; i++) p.r(6 - i, cy - 1 - (i * .8 | 0) - (f ? 0 : 0), 1, 2 + (i * .8 | 0) * 2 + (f ? 1 : 0), rp[cauda]); p.r(cx - 2, cy - ry - 1 + f, 4, 2, rp[2]).e(cx, cy, rx, ry, rp); extra && extra(p, cx, cy, f); }));
  SP.sardinha = peixe(R.metal, 5, 2.2, 2, (p, x, y) => p.r(x - 3, y, 5, 1, '#4080c0').p(x + 3, y - 1, TINTA)); SP.donzela = peixe(R.laranja, 6, 4.4, 1, (p, x, y) => { p.r(x - 1, y - 4, 2, 8, '#fff'); olho(p, x + 3, y - 2); });
  SP.agua = d2(f => spr(18, 22, p => { p.e(9, 7, 6.6 - f, 5.4, R.rosa).r(3 + f, 8, 12 - f * 2, 1, '#d85a98'); for (const x of [5, 8, 11]) for (let y = 0; y < 9; y++) p.p(x + Math.sin(y * .9 + f * 2 + x) * 1.2 + .5, 9 + y, y % 3 ? '#ff9cc0' : '#ffe0ec'); })); SP.medusa = d2(f => spr(34, 40, p => { p.e(17, 12, 14 - f, 9, R.ciano, .5).e(17, 11, 7, 5, R.roxo); for (let i = 0; i < 7; i++) p.r(4 + i * 4, 15 + (i % 2), 3, 2, '#ffd27a'); for (const x of [7, 12, 17, 22, 26]) for (let y = 0; y < 20; y++) p.p(x + Math.sin(y * .5 + f * 2 + x) * 2, 17 + y, y % 4 ? '#40b8c8' : '#ecfffc'); }));
  SP.ourico = d2(f => spr(20, 20, p => { for (let i = 0; i < 14; i++) { const a = i / 14 * PI2 + f * .1; p.l(10, 10, 10 + Math.cos(a) * 8, 10 + Math.sin(a) * 8, i % 2 ? '#b070d8' : '#7040a8'); } p.e(10, 10, 4.6, 4.6, R.roxo).olhos(9, 9, 3, 2, '#fff'); }));
  SP.cavalo = d2(f => spr(16, 24, p => { p.e(8, 6, 3.6, 3.4, R.ouro).r(11, 6, 3, 2, '#e8963e').e(8, 12, 3.2, 4.4, R.ouro).l(7, 16, 6, 20, '#e8963e', 2).l(6, 20, 9, 21, '#a85a34', 2).r(3, 10 + f, 2, 4, '#ff9c50').olhos(9, 5, 0, 2).r(6, 1, 1, 2, '#e8963e').r(8, 1, 1, 2, '#e8963e'); })); SP.tartaruga = d2(f => spr(34, 24, p => { p.e(28, 11, 4.4, 3.6, R.verde).p(30, 10, TINTA).p(30, 11, TINTA); p.l(21, 15, 25, 20 - f * 6, '#3c8868', 3).l(8, 14, 4, 17 - f * 2, '#3c8868', 3).e(15, 11, 11, 6.6, R.areia).e(15, 10, 8, 4, R.verde).r(14, 7, 2, 5, '#fff6c8').r(13, 6, 4, 1, '#ffd27a'); }));
  SP.barracuda = d2(f => spr(38, 14, p => { p.l(3, 3 + f, 7, 7, '#7484a8', 2).l(3, 10 - f, 7, 7, '#7484a8', 2).e(20, 7, 14, 3.4, R.metal).r(29, 8, 6, 1, TINTA); for (let x = 29; x < 35; x += 2) p.p(x, 9, '#fff'); for (let x = 10; x < 26; x += 4) p.r(x, 5, 2, 2, '#404c74'); p.r(28, 5, 2, 2, '#ffd27a').p(29, 5, TINTA); })); SP.moreia = d2(f => spr(30, 16, p => { p.e(8, 8, 8, 4.4, R.verde).e(20, 7, 7.4, 5, R.verde); if (f) p.r(20, 9, 8, 3, '#6a1e48').p(21, 9, '#fff').p(24, 9, '#fff').p(26, 11, '#fff'); else p.r(20, 9, 7, 1, '#205058'); p.r(22, 4, 2, 2, '#fff6a0').p(23, 4, TINTA); for (let x = 3; x < 18; x += 4) p.p(x, 6, '#d8f8a0').p(x + 1, 9, '#205058'); }));
  SP.fantasma = peixe(R.branco, 6, 3.4, 2, (p, x, y) => { p.l(x - 4, y, x + 2, y, '#7cc4ec'); for (let i = -3; i < 2; i += 2) p.p(x + i, y - 1, '#7cc4ec').p(x + i, y + 1, '#7cc4ec'); p.r(x + 3, y - 1, 2, 2, '#30386a'); }); SP.tubarao = d2(f => spr(48, 24, p => { p.l(4, 4 + f, 9, 12, '#505880', 3).l(5, 18 - f, 9, 12, '#505880', 2).l(20, 3, 25, 8, '#505880', 3).e(23, 12, 16, 5.6, R.cinza).e(23, 15, 13, 2.6, '#e4ecf8').b(38, 5, 5, 14, R.cinza, 1).r(41, 6, 2, 2, '#ffd27a').r(41, 16, 2, 2, '#ffd27a').r(30, 15, 7, 2, '#6a1e48'); for (let x = 30; x < 37; x += 2) p.p(x, 15, '#fff'); p.l(24, 16, 20, 20 - f, '#505880', 2); }));
  SP.mina = d2(f => spr(24, 24, p => { for (let i = 0; i < 8; i++) { const a = i / 8 * PI2; p.l(12, 12, 12 + Math.cos(a) * 9, 12 + Math.sin(a) * 9, '#8088b0', 2); } p.e(12, 12, 7, 7, R.cinza, .4).e(12, 12, 2, 2, f ? '#ff5040' : '#6a1e48'); })); SP.enguia = d2(f => spr(42, 14, p => { for (let x = 0; x < 34; x++) { const y = 7 + Math.sin(x * .28 + f * 3) * 2.4; p.r(x + 2, y - 1, 1, 4, x % 6 < 3 ? '#4080c0' : '#2a4a88').p(x + 2, y - 1, '#7cc4ec'); } p.e(36, 7 + Math.sin(34 * .28 + f * 3) * 2, 4, 3.4, R.azul).p(38, 6, '#ffd27a'); }));
  SP.lanterninha = peixe(R.preto, 4.4, 2.8, 1, (p, x, y) => p.r(x + 1, y - 1, 2, 2, '#fff').p(x - 2, y + 1, '#8cf4e4').p(x, y + 2, '#8cf4e4').p(x - 4, y, '#8cf4e4')); SP.tamboril = d2(f => spr(40, 32, p => { p.l(4, 16, 8, 20, '#1c2248', 4).l(4, 26, 8, 21, '#1c2248', 4).e(20, 20, 13, 9.4, R.preto, .4).l(22, 11, 27, 4, '#505880').l(27, 4, 33, 6, '#505880').e(34, 7, 2.6, 2.6, R.ouro); p.r(21, f ? 19 : 21, 13, f ? 7 : 3, '#6a1e48'); for (let x = 21; x < 34; x += 3) p.r(x, f ? 19 : 21, 1, 3, '#fff').r(x + 1, f ? 23 : 22, 1, 3, '#fff'); p.e(25, 15, 2.6, 2.6, '#e4ecf8').r(25, 14, 2, 2, TINTA); }));
  SP.lula = d2(f => spr(32, 22, p => { for (let i = 0; i < 5; i++) p.l(16, 8 + i * 1.5, 4 - f * 2 + i % 2 * 2, 4 + i * 3.4, i % 2 ? '#b03050' : '#6a1e48', 2); p.e(20, 11, 8, 6, R.verm, .4).l(23, 4, 28, 2, '#b03050', 2).l(23, 17, 28, 19, '#b03050', 2).e(17, 10, 3, 3, '#7cc4ec').r(16, 9, 2, 3, TINTA); }));
  SP.isopode = d2(f => spr(32, 16, p => { p.e(16, 8, 12, 5, R.areia, .3); for (let x = 7; x < 26; x += 4) p.r(x, 4, 1, 8, '#785058').r(x + f, 12, 1, 3, '#b88868'); p.r(26, 6, 2, 2, TINTA).l(27, 4, 30, 1, '#b88868'); })); SP.sombra = d2(f => spr(34, 32, p => { p.e(17, 15, 11, 11, ['#241c40', '#181230', '#100c22'], .5); for (let i = 0; i < 6; i++) p.l(8 + i * 3.6, 22, 6 + i * 4.4, 29 - (i + f) % 2 * 3, '#181230', 2); p.e(13, 13, 2.4, 3, '#fff').e(21, 13, 2.4, 3, '#fff').r(13, 13, 1, 2, '#b03050').r(21, 13, 1, 2, '#b03050'); }));
  SP.vela = d2(f => spr(14, 22, p => { p.e(7, 14, 3, 6, ['#fff', '#c8d8ff', '#8898e0', '#5058a8']).e(7, 6 - f * .5, 2, 3.4, ['#fff', '#ffd27a']).p(6, 14, TINTA).p(8, 14, TINTA); })); SP.lancinha = d2(f => spr(46, 14, p => { p.l(2, 2 + f, 8, 7, '#883450', 2).l(2, 11 - f, 8, 7, '#883450', 2).e(20, 7, 13, 3.8, R.verm, .3).r(32, 6, 11, 2, '#f4f8ff').r(32, 7, 11, 1, '#7484a8').r(27, 5, 3, 1, '#ffe0a0').l(18, 3, 13, 1, '#b03050', 2); }));
  // guardiões
  SP.g0 = [spr(48, 40, p => { p.l(4, 12, 10, 20, '#e8963e', 4).l(4, 28, 10, 20, '#a85a34', 4).e(26, 21, 16, 12, R.ouro, .4).e(27, 27, 12, 5, '#fff0c8'); for (const x of [16, 24, 32]) p.l(x, 9, x - 2, 6, '#fff6c8', 2); p.e(34, 16, 4, 4, '#fff').r(35, 15, 3, 4, TINTA).r(36, 24, 6, 2, '#883450').m(20, 2, ['a..a..a', 'aa.a.aa', 'aaaaaaa'], { a: '#ffd23e' }); }), spr(72, 72, p => { for (let i = 0; i < 22; i++) { const a = i / 22 * PI2; p.l(36 + Math.cos(a) * 24, 37 + Math.sin(a) * 24, 36 + Math.cos(a) * 33, 37 + Math.sin(a) * 33, '#fff6c8', 2); } p.e(36, 37, 26, 26, R.ouro, .4).e(38, 48, 19, 13, '#fff0c8').e(47, 28, 6, 6, '#fff').r(49, 26, 4, 6, TINTA).l(42, 20, 52, 23, TINTA, 2).e(56, 42, 4, 3, '#883450').m(31, 4, ['a..a..a', 'aa.a.aa', 'aaaaaaa'], { a: '#ffd23e' }); })];
  SP.g1 = [0, 1].map(f => spr(84, 64, p => { for (const x of [18, 26, 58, 66]) p.l(x, 50, x + (x < 42 ? -7 : 7), 61, '#6a1e48', 3); p.b(26, 4, 32, 36, R.cinza, 3).b(34, 1, 16, 8, R.cinza, 2).r(38, 14, 8, 14, '#ffd27a').r(41, 14, 2, 14, '#404c74').r(38, 20, 8, 1, '#404c74').r(29, 18, 5, 9, '#30386a').r(50, 18, 5, 9, '#30386a'); p.e(42, 44, 26, 13, R.verm, .4); p.l(30, 36, 28, 28, '#b03050', 2).l(54, 36, 56, 28, '#b03050', 2).e(28, 27, 4, 4, '#fff').e(56, 27, 4, 4, '#fff').r(28, 26, 3, 3, TINTA).r(55, 26, 3, 3, TINTA); const y = f ? 34 : 44; p.e(12, y, 9, 8, R.verm).e(72, y, 9, 8, R.verm).r(8, y - 9, 5, 7, TINTA).r(70, y - 9, 5, 7, TINTA); if (f) p.e(42, 47, 8, 5, R.ouro); else p.r(34, 47, 16, 2, '#6a1e48'); }));
  SP.g2 = [0, 1].map(f => spr(72, 68, p => { p.e(36, 30, 27, 26, R.roxo, .5).e(36, 48, 24, 13, R.roxo, .4); for (const [x, y] of [[18, 20], [52, 16], [24, 12], [48, 44], [22, 44]]) p.e(x, y, 3, 3, '#f0c0f8'); if (f) p.e(36, 34, 13, 11, '#fff6c8').e(37, 34, 6, 9, '#ee5a4f').r(36, 28, 2, 12, TINTA); else p.l(24, 34, 48, 34, '#402468', 3).l(26, 36, 46, 36, '#402468', 2); p.m(30, 1, ['a...a...a', 'aa.aaa.aa', 'aaaaaaaaa'], { a: '#7484a8' }); })); SP.tent = spr(12, 12, p => p.e(6, 6, 5, 5, R.roxo).p(6, 8, '#f0c0f8'));
  SP.g3 = [0, 1].map(f => spr(96, 50, p => { p.l(6, 6, 18, 24, '#505880', 6).l(8, 42, 18, 26, '#505880', 5).l(42, 4, 54, 14, '#505880', 7).e(50, 25, 36, 13, R.cinza, .5).e(52, 32, 30, 6, '#c8d0e8').l(52, 34, 42, 46, '#505880', 5); p.r(64, 30, 22, 5, '#6a1e48'); for (let x = 64; x < 86; x += 4) p.r(x, 30, 2, 3, '#fff').r(x + 2, 33, 2, 2, '#fff'); for (const x of [46, 51, 56]) p.r(x, 20, 1, 9, '#10142c'); if (f) p.l(70, 17, 76, 23, OURO, 2).l(76, 17, 70, 23, OURO, 2); else p.l(68, 21, 78, 19, '#c8d0e8', 2).l(72, 14, 74, 26, '#c8d0e8', 1); }));
  SP.g4 = [0, 1].map(f => spr(64, 60, p => { p.e(32, 30, 28, 26, R.preto, .6); for (let i = 0; i < 9; i++) { const a = i / 9 * PI2; p.l(32 + Math.cos(a) * 24, 30 + Math.sin(a) * 22, 32 + Math.cos(a) * 30, 30 + Math.sin(a) * 28, '#5a6490', 2); } for (const [x, y, r] of [[22, 24, 7], [42, 24, 7], [32, 38, 4], [14, 38, 3], [50, 38, 3]]) { p.e(x, y, r, r, f ? R.ouro : R.ciano); if (r > 3) p.r(x - 1, y - 2, 3, 5, TINTA); else p.p(x, y, TINTA); } if (f) p.e(32, 48, 9, 3, '#6a1e48'); })); SP.seg = spr(34, 34, p => p.e(17, 17, 14, 14, R.preto, .6).e(17, 17, 4, 4, R.ciano).p(17, 17, '#fff'));
}

// ---------- luz pontilhada ----------
const _lz = new Map();
function luzRedonda(r) { r = Math.max(4, ri(r / 4) * 4); let c = _lz.get(r); if (c) return c; c = novaTela(r * 2, r * 2); const x = c.getContext('2d'); for (let j = 0; j < r * 2; j++) for (let i = 0; i < r * 2; i++) { const v = 1 - Math.hypot(i + .5 - r, j + .5 - r) / r; if (v * 2.1 > (BAYER[j & 3][i & 3] + .5) / 16) x.fillRect(i, j, 1, 1); } _lz.set(r, c); return c; }
function luzCone(l, a) { l = ri(l / 8) * 8; const n = 28, k = ((ri(a / PI2 * n) % n) + n) % n, id = 'c' + l + '_' + k; let c = _lz.get(id); if (c) return c; const A = k / n * PI2; c = novaTela(l * 2, l * 2); const x = c.getContext('2d'); for (let j = 0; j < l * 2; j++) for (let i = 0; i < l * 2; i++) { const dx = i + .5 - l, dy = j + .5 - l, d = Math.hypot(dx, dy); if (d > l || d < 2) continue; const q = Math.abs(difAng(Math.atan2(dy, dx), A)) / .46; if (q > 1) continue; const v = Math.min(1 - d / l, (1 - q) * 1.1) * 2.4; if (v > (BAYER[j & 3][i & 3] + .5) / 16) x.fillRect(i, j, 1, 1); } if (_lz.size > 240) _lz.clear(); _lz.set(id, c); return c; }

// ---------- zonas ----------
const ZONAS = [
  { n: 'Recife de Cima', agua: ['#48b0b8', '#1f6c90'], roc: ['#ffd098', '#d08468', '#844a5c', '#48304c'], eco: '#ffe9b0', esc: .12 },
  { n: 'Floresta de Algas', agua: ['#1f6c90', '#14484c'], roc: ['#b8dc88', '#5c9464', '#305c54', '#1a383c'], eco: '#b8ffa0', esc: .5 },
  { n: 'Cemitério de Navios', agua: ['#174850', '#242848'], roc: ['#e0b8a0', '#88687c', '#4c4064', '#282644'], eco: '#ffc890', esc: .76 },
  { n: 'A Fossa', agua: ['#20264c', '#10142c'], roc: ['#90b4f4', '#4858a8', '#2a3068', '#14183c'], eco: '#80f0ff', esc: .95 },
  { n: 'O Breu', agua: ['#140f28', '#05040c'], roc: ['#e86888', '#78305c', '#3c1a3c', '#180c20'], eco: '#ff90a8', esc: 1 },
];
const hx = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16));
function criarAgua(z) { const c = novaTela(16, ZH * T), x = c.getContext('2d'), [a, b] = ZONAS[z].agua.map(hx), n = 9; for (let y = 0; y < ZH * T; y++) for (let i = 0; i < 16; i++) { const t = lim((Math.floor(y / (ZH * T) * n + BAYER[y & 3][i & 3] / 16)) / n, 0, 1); x.fillStyle = `rgb(${a.map((v, k) => ri(v + (b[k] - v) * t))})`; x.fillRect(i, y, 1, 1); } return c; }
function criarLonge(z) { // silhuetas de fundo, repetem a cada 480x320
  const c = novaTela(480, 320), x = c.getContext('2d'), cor = ['rgba(20,80,120,.45)', 'rgba(10,50,56,.6)', 'rgba(16,24,48,.6)', 'rgba(8,10,34,.6)', 'rgba(60,10,40,.3)'][z], r = rngDe(z * 99 + 5); x.fillStyle = cor;
  const f = (a, b, w, h) => { for (const d of [-480, 0, 480]) x.fillRect(a + d | 0, b | 0, w | 0, h | 0); };
  const arc = (cx, cy, rx, ry) => { for (let y = -ry; y <= ry; y++) { const l = Math.sqrt(1 - (y / ry) ** 2) * rx; f(cx - l, cy + y, l * 2, 1); } };
  if (z === 0) for (let i = 0; i < 9; i++) { const X = r() * 480, Y = 120 + r() * 200; for (let k = 0; k < 6; k++) { const a = -Math.PI / 2 + (k - 2.5) * .3; for (let q = 0; q < 40; q++) f(X + Math.cos(a) * q, Y + Math.sin(a) * q, 5 - q / 12, 3); } f(X - 3, Y, 6, 320 - Y); }
  if (z === 1) for (let i = 0; i < 22; i++) { const X = r() * 480, w = 3 + r() * 4; for (let y = 0; y < 320; y += 2) { f(X + Math.sin(y * PI2 / 160 + i) * 7, y, w, 2); if (y % 20 === i % 5 * 4) f(X + Math.sin(y * PI2 / 160 + i) * 7 - (i % 2 ? 9 : -4), y, 10, 4); } }
  if (z === 2) for (const [X, Y, s] of [[90, 90, 1], [330, 240, 1]]) { for (let k = 0; k < 40; k++) f(X - 80 + k * 1.2, Y + k, 160 - k * 2.4, 1); f(X - 86, Y - 8, 14, 10); f(X - 30, Y - 80, 5, 80); f(X + 26, Y - 60, 5, 60); f(X - 56, Y - 62, 56, 3); f(X + 2, Y - 44, 50, 3); for (let k = 0; k < 24; k++) f(X - 50 + k, Y - 58 + k * 1.4, 2, 30 - k); f(X + 70, Y - 14, 30, 4); void s; }
  if (z === 3) { for (let i = 0; i < 14; i++) { const X = r() * 480, h = 60 + r() * 120, w = 16 + r() * 22, cima = i % 2; for (let k = 0; k < h; k++) f(X - w * (1 - k / h) / 2, cima ? k : 320 - k, w * (1 - k / h), 1); } x.fillStyle = 'rgba(128,240,255,.5)'; for (let i = 0; i < 50; i++) f(r() * 480, r() * 320, 1, 1); }
  if (z === 4) for (const [X, Y] of [[120, 160], [360, 40], [360, 300]]) for (let i = 0; i < 9; i++) for (let a = 0; a < 1; a += .02) { const q = a * Math.PI; f(X - 90 + i * 22 + Math.sin(q) * 12, Y + (a - .5) * 120, 4, 3); } void arc; return c;
}
const _ag = [], _lg = [], _tz = [];
function pintarZona(M, z) { const c = novaTela(LW * T, ZH * T); for (let y = 0; y < ZH; y++) for (let x = 0; x < LW; x++) pintarBloco(M, c, z, x, y); return c; }
function pintarBloco(M, c, z, x, y0) {
  const y = y0 + z * ZH, q = c.getContext('2d'), k = bloco(M, x, y), X = x * T, Y = y0 * T, p = ZONAS[z].roc, r = (a, b, w, h, k2) => { q.fillStyle = k2; q.fillRect(X + a, Y + b, w, h); }; q.clearRect(X, Y, T, T); if (!k) return;
  const s = (a, b) => bloco(M, x + a, y + b) > 0, h = Math.abs(Math.sin(x * 12.9898 + y * 78.233) * 43758.5) % 1; let d = 4; for (let n = 1; n < 4 && d === 4; n++) for (let j = -n; j <= n && d === 4; j++) for (let i = -n; i <= n; i++) if ((Math.abs(i) === n || Math.abs(j) === n) && !s(i, j)) { d = n; break; }
  r(0, 0, 8, 8, d === 1 ? p[1] : d === 2 ? p[2] : p[3]); if (d === 2) { for (let j = 0; j < 8; j++) for (let i = 0; i < 8; i++) if (BAYER[j & 3][i & 3] < 4) r(i, j, 1, 1, p[1]); } if (d === 3) for (let j = 0; j < 8; j++) for (let i = 0; i < 8; i++) if (BAYER[j & 3][i & 3] < 6) r(i, j, 1, 1, p[2]);
  if (h > .6) r(h * 50 % 5 | 0, h * 90 % 6 | 0, 3, 1, d === 1 ? p[2] : p[3]); if (h < .25) r(h * 20 | 0, h * 23 | 0, 2, 2, d === 1 ? p[2] : d === 2 ? p[1] : p[2]);
  const U = !s(0, -1), D = !s(0, 1), L = !s(-1, 0), R1 = !s(1, 0); if (D) r(0, 6, 8, 2, p[2]); if (R1) r(6, 0, 2, 8, p[2]); if (L) r(0, 0, 1, 8, p[0]); if (U) { r(0, 0, 8, 2, p[0]); if (h > .5) r(h * 40 % 6 | 0, 2, 2, 1, p[0]); }
  const canto = (a, b) => q.clearRect(X + a, Y + b, 2, 2); if (U && L) { canto(0, 0); r(1, 1, 2, 2, p[0]); } if (U && R1) { canto(6, 0); r(5, 1, 2, 2, p[0]); } if (D && L) canto(0, 6); if (D && R1) canto(6, 6);
  if (k === 2) { r(0, 0, 8, 8, p[2]); r(1, 1, 6, 6, p[1]); r(1, 1, 6, 1, p[0]); r(2, 3, 2, 1, TINTA); r(3, 4, 3, 1, TINTA); r(5, 5, 1, 2, TINTA); r(4, 2, 1, 2, TINTA); }
}
