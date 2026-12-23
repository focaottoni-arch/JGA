// Toda a arte é desenhada por código, pixel a pixel. Luz sempre vem de cima, à esquerda.
const TINTA = '#3a1c2c';
const R = { // rampas de cor: claro -> escuro
  pao: ['#fff2bd', '#ffd97a', '#f4b04a', '#d0803a'], queijo: ['#fffbd6', '#ffe768', '#ffc22e', '#dd8a1c'],
  verm: ['#ff9a8a', '#ee4b4b', '#c22a43', '#841b3c'], azul: ['#d9f6ff', '#8fd6f5', '#4c9fdb', '#2f62aa'],
  metal: ['#ffffff', '#cfd8e3', '#8f9db5', '#56607f'], choc: ['#b9764f', '#7f4632', '#562b28', '#381a22'],
  formiga: ['#e08a5a', '#b5493a', '#7f2a37', '#501b33'], cafe: ['#9a6a4c', '#6d4030', '#482625', '#2d161d'],
  branco: ['#ffffff', '#f7efe4', '#dccbc4', '#a98f9c'], verde: ['#d6f58a', '#8bd450', '#459c4b', '#226248'],
  roxo: ['#e9b3f5', '#b56bd6', '#7a3fa8', '#49266f'], rosa: ['#ffe0e6', '#ffb0c0', '#ee7a9a', '#b64b78'],
  preto: ['#66709a', '#3a4068', '#252846', '#171830'], laranja: ['#ffe08a', '#ffa53c', '#ee6b2b', '#ad3a2c'], pele: ['#ffd9b8', '#eaae84', '#c9805f', '#965347'],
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
const spr = (w, h, fn) => { const p = new Px(w, h); fn(p); return p.o().fim(); };
// desenha sprite: x,y = centro-base
function des(sp, x, y, { v = 0, sx = 1, sy = 1, br = 0, al = 1, cx = g } = {}) {
  const im = br ? (v ? sp.bf : sp.b) : (v ? sp.f : sp.c), w = ri(sp.w * sx), h = ri(sp.h * sy);
  if (al < 1) cx.globalAlpha = al; cx.drawImage(im, ri(x - w / 2), ri(y - h), w, h); if (al < 1) cx.globalAlpha = 1;
}

const SP = {};
function criarSprites() {
  // ---- herói ----
  const heroi = (o = {}) => spr(20, 20, p => {
    const dy = o.dy || 0, cx = 10, cy = 11 + dy, ry = o.ry || 6, rx = o.rx || 7;
    const pe = (x, y) => p.r(x, y, 3, 2, '#8a4a30').p(x, y, '#b56a3d');
    for (const [x, y] of o.pes || [[5, 17], [12, 17]]) pe(x, y);
    p.e(cx, cy, rx, ry, R.pao);
    for (const [x, y] of [[-4, -4], [2, -5], [5, -1], [-6, 1], [3, 4]]) p.p(cx + x, cy + y, '#d99040');
    p.r(cx - 3, cy - ry, 5, 1, '#fff8cf').p(cx - 5, cy - 2, '#e8a04a').p(cx + 4, cy - 3, '#e8a04a');
    p.r(cx - 6, cy + 3, 12, 2, '#e23d4a').r(cx - 5, cy + 4, 10, 1, '#a92446').r(cx - 8, cy + 2 + (o.len || 0), 2, 2, '#e23d4a').p(cx - 9, cy + 1 + (o.len || 0), '#ff7a6b');
    if (o.dor) { for (const x of [cx - 1, cx + 4]) p.p(x, cy - 2, TINTA).p(x + 1, cy - 1, TINTA).p(x, cy, TINTA); }
    else if (o.pisca) p.r(cx - 1, cy, 2, 1, TINTA).r(cx + 4, cy, 2, 1, TINTA);
    else p.olhos(cx - 1, cy - 2, 5, 3);
    p.p(cx - 2, cy + 1, '#ff8f7a').p(cx + 6, cy + 1, '#ff8f7a');
    if (o.boca) p.r(cx + 2, cy + 1, 2, 2, '#7a2038'); else p.p(cx + 2, cy + 1, TINTA).p(cx + 3, cy + 1, TINTA);
  });
  SP.parado = [heroi(), heroi({ dy: 1, ry: 5.6, rx: 7.3 }), heroi({ pisca: 1 })];
  SP.corre = [heroi({ pes: [[3, 17], [13, 16]], len: -1 }), heroi({ dy: -1, pes: [[6, 17], [10, 16]] }), heroi({ pes: [[12, 17], [4, 16]], len: -1 }), heroi({ dy: -1, pes: [[8, 17], [11, 15]] })];
  SP.sobe = heroi({ dy: -1, ry: 6.6, rx: 6.4, pes: [[6, 17], [11, 18]], len: 2, boca: 1 }); SP.cai = heroi({ pes: [[3, 15], [14, 15]], len: -3, boca: 1 });
  SP.pendura = heroi({ dy: 0, ry: 6.8, rx: 6.2, pes: [[5, 18], [9, 18]], len: -1 }); SP.dor = heroi({ dor: 1, boca: 1, pes: [[3, 16], [14, 17]] });
  SP.rola = [0, 1, 2, 3].map(k => spr(20, 20, p => { p.e(10, 12, 7, 6.6, R.pao); const a = k * Math.PI / 2; for (let i = -6; i <= 6; i++) p.p(10 + Math.cos(a) * i, 12 + Math.sin(a) * i, '#e23d4a').p(10 + Math.cos(a) * i + .8, 12 + Math.sin(a) * i + .8, '#a92446'); p.p(10 + Math.cos(a + 1) * 4, 12 + Math.sin(a + 1) * 4, '#d99040'); }));

  // ---- chapéus (âncora: centro-base no topo da cabeça) ----
  SP.chapeu = {
    palha: spr(20, 10, p => p.e(10, 7.5, 9, 2, ['#ffe9a0', '#f0c35c', '#c98d3a']).e(10, 5, 5, 3.6, ['#fff2b8', '#f5cf6a', '#d29a42']).r(5, 6, 10, 1, '#d8374a')),
    cangaceiro: spr(22, 12, p => { p.e(11, 7, 10, 4.6, R.choc).r(3, 9, 16, 2, '#7f4632'); for (const x of [6, 11, 15]) p.r(x, 5, 1, 3, '#ffd34d').r(x - 1, 6, 3, 1, '#ffd34d'); }),
    coroa: spr(16, 10, p => p.r(2, 5, 12, 4, '#ffc22e').r(2, 5, 12, 1, '#fff3a0').m(2, 2, ['a....a.....a', 'aa..aaa...aa', 'aaaaaaaaaaaa'], { a: '#ffd75a' }).p(5, 7, '#e23d4a').p(8, 7, '#4c9fdb').p(11, 7, '#e23d4a')),
    chef: spr(18, 14, p => p.e(5, 5, 4, 3.6, R.branco).e(12, 5, 4.4, 3.8, R.branco).e(9, 4, 4, 3.4, R.branco).r(4, 7, 10, 5, '#f7efe4').r(4, 11, 10, 1, '#dccbc4').r(12, 7, 2, 5, '#dccbc4')),
    cafe: spr(18, 12, p => p.b(4, 3, 9, 8, R.azul).r(13, 5, 2, 1, '#8fd6f5').r(14, 6, 1, 2, '#4c9fdb').r(5, 3, 7, 1, '#482625').r(2, 11, 13, 1, '#d9f6ff')),
    flor: spr(14, 11, p => { for (const [x, y] of [[4, 5], [9, 5], [6, 3], [5, 8], [8, 8]]) p.e(x + .5, y, 2.2, 2.2, R.rosa); p.e(7, 5.8, 1.8, 1.8, '#ffd34d'); }),
    dourado: spr(20, 14, p => { p.e(10, 8, 6, 5, R.queijo).e(10, 12, 9, 1.8, R.queijo); p.p(8, 6, '#dd8a1c').p(12, 8, '#dd8a1c').p(9, 9, '#dd8a1c').p(5, 1, '#fff').p(16, 4, '#fff'); }),
  };

  // ---- amigos ----
  const cara = (p, x, y, d = 5) => p.olhos(x, y, d, 3).r(x + 2, y + 3, d - 2, 1, TINTA).p(x - 1, y + 3, '#ff8f7a').p(x + d + 2, y + 3, '#ff8f7a');
  const pes = (p, a = 6, b = 12, y = 19) => p.r(a, y, 3, 2, TINTA).r(b, y, 3, 2, TINTA);
  SP.amigos = [
    spr(22, 22, p => { pes(p); p.e(11, 12, 7.5, 7, R.choc); for (const [x, y, c] of [[6, 8, '#ffd34d'], [10, 6, '#ff7a6b'], [15, 8, '#8fd6f5'], [5, 14, '#ff7a6b'], [16, 15, '#ffd34d'], [11, 18, '#8bd450'], [8, 17, '#fff']]) p.r(x, y, 2, 1, c); p.b(5, 17, 12, 3, R.rosa); cara(p, 8, 11); }),
    spr(22, 24, p => { pes(p, 6, 12, 21); p.e(11, 15, 7.4, 6.6, R.laranja, .5); for (let i = 0; i < 8; i++) p.r(11 - (i >> 1), 2 + i, Math.max(1, i), 1, i < 3 ? '#ffe08a' : '#ffa53c'); cara(p, 8, 14); }),
    spr(24, 20, p => { p.e(12, 17, 11, 2, R.branco); for (let y = 0; y < 11; y++) { const w = 12 + (y >> 1); p.r(12 - (w >> 1), 5 + y, w, 1, y < 2 ? '#7f3a24' : y < 3 ? '#b86a2c' : '#ffd97a'); p.r(12 + (w >> 1) - 3, 5 + y, 3, 1, y < 2 ? '#562b28' : '#e8a94a'); } p.r(8, 8, 1, 3, '#b86a2c').r(14, 8, 1, 2, '#b86a2c'); cara(p, 9, 10); }),
    spr(24, 22, p => { p.e(11, 19, 10, 2, R.branco).b(4, 7, 14, 12, R.branco).r(18, 9, 3, 1, '#dccbc4').r(20, 10, 1, 4, '#dccbc4').r(18, 14, 3, 1, '#dccbc4').r(5, 7, 12, 2, '#6d4030').r(5, 17, 12, 1, '#4c9fdb'); cara(p, 8, 11); p.p(8, 3, '#fff').p(9, 2, '#fff').p(12, 4, '#fff').p(13, 3, '#fff'); }),
    spr(22, 22, p => { pes(p); p.e(11, 12, 7.5, 7, R.branco); for (const [x, y] of [[6, 7], [10, 6], [15, 9], [5, 13], [16, 14], [9, 17], [13, 17]]) p.r(x, y, 2, 1, '#e9c9c0'); p.r(11, 2, 1, 3, '#562b28').p(10, 4, '#7f4632').b(5, 17, 12, 3, R.azul); cara(p, 8, 11); }),
    spr(26, 20, p => { pes(p, 7, 15, 17); p.b(3, 5, 20, 12, R.pao, 2); for (let i = 4; i < 22; i += 3) p.r(i, 5, 1, 2, '#d0803a').r(i, 15, 1, 2, '#d0803a'); for (let j = 7; j < 15; j += 3) p.p(4, j, '#d0803a').p(21, j, '#d0803a'); p.e(8, 8, 1.5, 1, '#fff2bd'); cara(p, 10, 9); }),
    spr(20, 26, p => { pes(p, 6, 11, 23); p.b(5, 4, 10, 19, R.laranja, 2); for (let y = 6; y < 22; y += 3) p.r(6, y, 8, 1, '#c96a2c'); p.r(6, 3, 8, 2, '#7f4632').r(8, 2, 3, 1, '#b9764f').p(12, 5, '#7f4632').p(7, 5, '#7f4632'); cara(p, 7, 12); }),
    spr(22, 20, p => { pes(p, 6, 13, 17); p.b(4, 6, 14, 11, ['#f7dcae', '#dcae78', '#bd8755', '#8f5c43'], 1); for (const [x, y] of [[6, 8], [14, 7], [16, 13], [5, 14], [12, 15]]) p.p(x, y, '#8f5c43'); p.b(3, 4, 16, 3, R.verm); cara(p, 8, 9); }),
  ];
  SP.vovo = spr(30, 40, p => {
    p.b(6, 20, 18, 18, R.azul, 3).r(9, 22, 12, 16, '#fff').r(10, 23, 10, 15, '#f7efe4').r(12, 30, 6, 4, '#ffb0c0').p(14, 31, '#ee4b4b').p(15, 32, '#ee4b4b');
    p.r(3, 23, 4, 9, '#4c9fdb').r(23, 23, 4, 9, '#2f62aa').r(3, 31, 4, 3, '#eaae84').r(23, 31, 4, 3, '#c9805f');
    p.e(15, 12, 8, 8, R.pele).e(15, 6, 9, 4.6, ['#fff', '#e8e6f2', '#c0bcd6']).e(15, 2.8, 3.6, 2.4, ['#fff', '#e8e6f2', '#c0bcd6']).e(7, 10, 2, 4, '#e8e6f2').e(23, 10, 2, 4, '#c0bcd6');
    for (const x of [10, 17]) p.r(x, 11, 4, 1, '#ffd34d').r(x, 14, 4, 1, '#ffd34d').r(x - 1, 12, 1, 2, '#ffd34d').r(x + 4, 12, 1, 2, '#ffd34d').r(x, 12, 4, 2, '#fff').r(x + 1, 12, 2, 2, TINTA);
    p.r(13, 17, 5, 1, '#a03a4a').p(12, 16, '#a03a4a').p(18, 16, '#a03a4a').p(9, 16, '#ff9a8a').p(21, 16, '#ff9a8a').r(6, 38, 7, 2, '#841b3c').r(17, 38, 7, 2, '#841b3c');
  });
  SP.bule = spr(30, 26, p => { p.e(14, 15, 9.5, 8.6, R.verm, .4).r(8, 22, 12, 2, '#841b3c').e(14, 6.5, 6, 2, R.verm).e(14, 4, 2, 2, R.queijo).l(23, 14, 27, 7, '#c22a43', 2).r(1, 10, 4, 2, '#841b3c').r(0, 11, 2, 6, '#841b3c').r(1, 17, 4, 2, '#841b3c'); p.e(8, 17, 1.4, 1.4, '#fff').e(19, 19, 1.4, 1.4, '#fff'); cara(p, 11, 13, 6); });
  SP.queijao = spr(48, 34, p => { p.e(24, 21, 22, 11, R.queijo, .5).e(24, 14, 22, 9, ['#fffbd6', '#ffe768', '#ffd23e']); for (const [x, y, r] of [[14, 12, 3], [28, 16, 4], [36, 11, 2.4], [22, 8, 2]]) p.e(x, y, r, r * .6, ['#dd8a1c', '#eea02a']); });

  // ---- inimigos ----
  const ant = (f, casco) => spr(24, casco ? 22 : 18, p => {
    const o = casco ? 4 : 0, q = f ? 1 : -1;
    for (const x of [7, 11, 15]) p.l(x, 12 + o, x - 2 * q * (x === 11 ? -1 : 1), 16 + o, '#501b33');
    p.e(6, 10 + o, 5, 4.4, R.formiga).e(12, 11 + o, 3, 3, R.formiga).e(17.5, 9 + o, 4.6, 4.4, R.formiga).olhos(17, 8 + o, 3, 3);
    p.l(18, 5 + o, 16, 2 + o, '#501b33').l(20, 5 + o, 22, 2 + o, '#501b33').r(19, 12 + o, 3, 1, '#501b33');
    if (casco) p.e(18, 6, 6, 4.4, R.metal).r(11, 7, 13, 2, '#8f9db5').r(12, 7, 9, 1, '#fff').r(6, 5, 5, 2, '#56607f');
  });
  SP.a = [ant(0), ant(1)]; SP.A = [ant(0, 1), ant(1, 1)];
  SP.m = [0, 1].map(f => spr(22, 18, p => { p.e(7, f ? 5 : 11, 5, f ? 4 : 2.4, ['#fff', '#d9f6ff', '#a9cfe8']).e(12, f ? 4 : 10, 4, f ? 4 : 2, ['#fff', '#d9f6ff', '#a9cfe8']).e(10, 11, 6.4, 4.6, R.preto).e(16, 9, 3.4, 3.6, R.verm).r(16, 8, 1, 2, '#fff').p(19, 13, TINTA).p(20, 14, TINTA); }));
  SP.g = [0, 1].map(f => spr(16, 28, p => { const y = f ? 2 : 0; for (const x of [3, 7, 11]) p.r(x, 1 + y, 2, 9, '#cfd8e3').r(x, 1 + y, 1, 9, '#fff'); p.r(3, 9 + y, 10, 4, '#cfd8e3').r(3, 9 + y, 10, 1, '#fff').r(5, 13 + y, 6, 6 - y, '#8f9db5').b(5, 17, 6, 9, R.verm); p.olhos(5, 10 + y, 4, 3).r(5, 26, 2, 1, TINTA).r(9, 26, 2, 1, TINTA); }));
  SP.k = [0, 1].map(f => spr(20, 18, p => { p.b(3, 3, 14, 13, ['#fff', '#c9f1ff', '#93d4f2', '#5a9fd6'], 1).r(5, 5, 3, 1, '#fff').r(5, 6, 1, 3, '#fff').r(12, 12, 3, 2, '#fff'); p.r(9, 8, 2, f ? 3 : 2, TINTA).r(14, 8, 2, f ? 3 : 2, TINTA).p(8, 7, TINTA).p(16, 7, TINTA).r(10, 12, 5, 1, TINTA); }));
  SP.p = [0, 1].map(f => spr(18, 24, p => { p.e(9, 14, 6, 7.6, R.verm, .3).r(4, 21, 4, 2, '#501b33').r(10, 21, 4, 2, '#501b33').e(8, 6, 4, 2, R.verde).l(8, 5, 11, 1, '#459c4b', 2); p.olhos(8, 10, 4, 3).p(7, 9, TINTA).p(13, 9, TINTA); if (f) p.e(11.5, 16, 2.4, 2.4, ['#ffe08a', '#ffa53c']); else p.r(9, 16, 4, 1, TINTA); }));
  SP.i = spr(14, 20, p => { for (let y = 0; y < 18; y++) { const w = Math.max(1, 10 - y * .55 | 0); p.r(7 - (w >> 1), y + 1, w, 1, '#93d4f2').r(7 - (w >> 1), y + 1, Math.max(1, w >> 2), 1, '#fff').p(7 + (w >> 1) - 1, y + 1, '#5a9fd6'); } });
  SP.fogo = [0, 1].map(f => spr(12, 12, p => p.e(6, 6.5, 4.4, 4.2, ['#fff2bd', '#ffc22e', '#ee6b2b']).p(6 - f, 1, '#ee6b2b').p(5 + f * 2, 2, '#ffc22e')));
  SP.neve = spr(12, 12, p => p.e(6, 6, 4.6, 4.6, ['#fff', '#e6f7ff', '#a9d6ee'])); SP.feijao = spr(12, 10, p => p.e(6, 5, 4.6, 3.4, R.choc).p(4, 3, '#fff').r(5, 6, 3, 1, '#ffe0b0'));
  SP.acido = spr(12, 12, p => p.e(6, 6, 4.4, 4.4, R.verde).p(4, 4, '#fff')); SP.ovo = spr(14, 16, p => p.e(7, 8, 5, 6.4, R.branco).p(9, 6, '#dccbc4').p(5, 11, '#dccbc4'));
  SP.torrada = spr(18, 18, p => p.b(2, 4, 14, 12, ['#ffe3a0', '#f0b860', '#d99040', '#a5602f'], 1).e(6, 4.5, 4, 3, '#f0b860').e(12, 4.5, 4, 3, '#d99040').r(5, 7, 8, 6, '#ffe3a0'));

  // ---- objetos ----
  SP.o = [6, 4, 2, 4].map(w => spr(10, 10, p => p.e(5, 5, w / 2 + .6, 3.6, ['#fff8cf', '#ffd34d', '#ee9a2b'])));
  const cunha = (rp, c) => spr(22, 18, p => { for (let y = 0; y < 14; y++) { const a = y < 6 ? 14 - y * 2 : 2, w = 19 - a; p.r(a + 1, y + 2, w, 1, y < 6 ? rp[0] : y < 12 ? rp[1] : rp[2]); } p.r(3, 8, 17, 1, rp[0]); for (const [x, y, r] of [[7, 11, 1.8], [14, 12, 2.2], [17, 5, 1.4]]) p.e(x, y, r, r, c); });
  SP.Q = cunha(R.queijo, '#dd8a1c'); SP.Qf = cunha(['#e8ecff', '#a9b2dc', '#7c84b8'], '#6a70a8');
  SP.G = [0, 1].map(f => spr(16, 18, p => { p.e(8, 4, 3.6, 3.4, f ? R.queijo : R.metal).e(8, 4, 1.4, 1.4, TINTA).r(7, 7, 2, 4, f ? '#ffc22e' : '#8f9db5'); const c = f ? '#ffe768' : '#cfd8e3'; p.r(9, 10, 2, 1, c).r(11, 11, 2, 3, c).r(9, 14, 2, 2, c).r(5, 15, 5, 1, c).r(3, 13, 2, 2, c); }));
  SP.c = [0, 1].map(f => spr(18, 22, p => { p.r(2, 19, 14, 2, '#7f4632').e(9, 13, 6.5, 6.4, f ? R.queijo : R.metal).r(2, 16, 14, 3, f ? '#ffc22e' : '#8f9db5').r(2, 16, 14, 1, f ? '#fff3a0' : '#fff').r(8, 4, 3, 3, f ? '#dd8a1c' : '#56607f'); }));
  SP.E = spr(44, 36, p => { p.e(20, 32, 19, 3, R.branco).b(6, 10, 28, 22, R.branco, 4).r(34, 14, 6, 2, '#dccbc4').r(38, 16, 3, 7, '#dccbc4').r(33, 23, 6, 2, '#a98f9c').e(20, 11, 14, 3.4, R.branco).e(20, 11.4, 12, 2.4, ['#9a6a4c', '#6d4030']); p.r(7, 22, 26, 2, '#ee4b4b').e(20, 23, 4, 4, '#fff').m(17, 21, ['a.a.', 'aaaa', 'aaaa', '.aa.'].map(s => s), { a: '#ee4b4b' }); });
  SP.pote = spr(32, 34, p => { p.r(7, 3, 18, 4, '#c22a43').r(7, 3, 18, 1, '#ff9a8a').r(5, 7, 22, 24, null); for (let y = 8; y < 31; y++) p.p(4, y, '#d9f6ff').p(27, y, '#8fd6f5'); p.r(5, 31, 22, 1, '#8fd6f5').r(6, 7, 20, 1, '#d9f6ff').r(7, 10, 1, 9, '#fff'); });
  SP.mola = [0, 1].map(f => spr(20, 18, p => { const y = f ? 6 : 0; p.r(2, 14, 16, 2, '#cfd8e3').b(3, 5 + y, 14, 10 - y, R.rosa, 1).e(10, 5 + y, 6, 3, R.rosa).r(6, 4 + y, 3, 1, '#fff'); if (!f) p.olhos(7, 8, 4, 2); }));
  SP.s = spr(18, 20, p => { p.r(8, 12, 2, 7, '#7f4632').b(1, 2, 16, 11, ['#ffe9b8', '#f0c98a', '#d9a565', '#b57a48'], 1).r(4, 5, 10, 1, '#7f4632').r(4, 7, 8, 1, '#7f4632').r(4, 9, 9, 1, '#7f4632'); });
  SP.t = spr(18, 18, p => { p.r(7, 8, 4, 8, '#e8f5d8').r(10, 8, 1, 8, '#9fc4b0').e(9, 7, 7.4, 5.4, ['#e6fff0', '#7df0c8', '#35b9a6', '#1d7287']).r(2, 8, 14, 1, '#1d7287').p(6, 4, '#fff').p(11, 5, '#fff').e(3.5, 14, 2, 1.6, '#7df0c8'); });
  SP.plat = spr(36, 12, p => p.b(2, 2, 32, 7, ['#ffd9a0', '#d99a5a', '#b87440', '#8a4f34'], 2).r(4, 3, 28, 1, '#ffe9c0').r(8, 5, 6, 1, '#b87440').r(20, 6, 8, 1, '#b87440'));
  SP.x = spr(16, 16, p => { p.r(1, 1, 14, 14, '#e8a95a').r(1, 1, 14, 1, '#ffe0a0').r(1, 1, 1, 14, '#ffd08a').r(1, 14, 14, 1, '#a9653a').r(14, 1, 1, 14, '#a9653a'); for (const x of [4, 8, 12]) for (const y of [4, 8, 12]) p.p(x, y, '#8a4a30'); });
  SP.vida = [0, 1].map(f => spr(12, 12, p => { p.e(6, 6, 4.6, 4.2, f ? R.pao : ['#8a6478', '#6a475f']); if (f) p.p(5, 5, TINTA).p(8, 5, TINTA).r(5, 7, 3, 1, '#e23d4a'); }));

  // ---- chefes ----
  SP.torr = [0, 1, 2].map(f => spr(56, 46, p => {
    const rp = f === 1 ? ['#ffe08a', '#ff8a4a', '#e2403a', '#8a1f3a'] : R.metal;
    p.r(8, 41, 8, 3, TINTA).r(40, 41, 8, 3, TINTA).b(4, 8, 48, 34, rp, 7);
    for (let y = 9; y < 41; y++) for (let x = 5; x < 51; x++) if (p.q(x, y) === rp[1] && (x + y * 2) % 13 === 0 && y < 16) p.p(x, y, rp[0]);
    p.r(10, 7, 36, 3, '#3a4068').r(12, 7, 14, 2, f === 1 ? '#ffc22e' : '#171830').r(30, 7, 14, 2, f === 1 ? '#ffc22e' : '#171830').r(10, 36, 36, 2, rp[3]).r(51, 18, 3, 8, '#c22a43');
    if (f === 2) { for (const x of [16, 33]) p.l(x, 17, x + 6, 23, TINTA, 2).l(x + 6, 17, x, 23, TINTA, 2); p.e(28, 31, 4, 3, TINTA); }
    else { for (const x of [15, 32]) p.e(x + 4.5, 20.5, 5, 5, '#fff').r(x + 4, 19, 3, 4, f ? '#c22a43' : TINTA); p.l(13, 13, 22, 16, TINTA, 2).l(43, 13, 34, 16, TINTA, 2).r(18, 28, 20, 5, TINTA); for (let x = 19; x < 37; x += 4) p.r(x, 28, 3, 2, '#fff').r(x, 31, 3, 2, '#fff'); }
  }));
  const ping = f => spr(46, 50, p => {
    p.r(12, 45, 9, 3, '#ffa53c').r(25, 45, 9, 3, '#ee6b2b').e(23, 28, 17, 19, R.preto, .3).e(23, 31, 12, 15, R.branco, .3).e(23, 14, 13, 12, R.preto, .3).e(23, 17, 9, 8, R.branco);
    if (f === 1) p.l(6, 22, 1, 10, '#252846', 4).l(39, 22, 42, 10, '#171830', 4); else p.e(6, 30, 3, 9, R.preto).e(40, 30, 3, 9, R.preto);
    if (f === 2) { for (const x of [16, 26]) p.l(x, 12, x + 4, 16, TINTA).l(x + 4, 12, x, 16, TINTA); } else { p.r(17, 12, 4, 5, TINTA).r(26, 12, 4, 5, TINTA).r(17, 12, 2, 2, '#fff').r(26, 12, 2, 2, '#fff').l(15, 9, 20, 11, TINTA).l(31, 9, 26, 11, TINTA); }
    p.e(23.5, 19, 4, 2.4, R.laranja).r(11, 24, 25, 4, '#ee4b4b').r(12, 27, 23, 1, '#841b3c').r(28, 27, 4, 8, '#c22a43');
  });
  SP.ping = [0, 1, 2].map(ping);
  SP.pingD = spr(56, 30, p => { p.r(2, 14, 7, 4, '#ffa53c').r(2, 21, 7, 4, '#ee6b2b').e(28, 17, 21, 10, R.preto, .3).e(28, 22, 18, 5.4, R.branco).e(44, 13, 9.5, 9.5, R.preto).e(46, 15, 6, 6, R.branco).r(46, 10, 3, 5, TINTA).p(46, 10, '#fff').r(51, 14, 4, 3, '#ffa53c').r(34, 9, 4, 14, '#ee4b4b').l(26, 9, 14, 3, '#171830', 4); });
  SP.pan = [0, 1, 2].map(f => spr(64, 58, p => {
    const rp = f === 1 ? ['#ffd0a0', '#ff8a5a', '#d2403f', '#7d1c3a'] : ['#fff', '#d6dcea', '#97a2bf', '#5a6286'];
    p.r(14, 52, 8, 4, TINTA).r(42, 52, 8, 4, TINTA).b(9, 20, 46, 33, rp, 6).r(1, 27, 9, 5, '#252846').r(54, 27, 9, 5, '#252846').r(1, 27, 9, 1, '#66709a').r(54, 27, 9, 1, '#66709a');
    p.e(32, 19, 25, 6, rp).r(8, 20, 48, 3, rp[3]).r(18, 10, 28, 4, '#252846').r(18, 10, 28, 1, '#66709a').r(29, 3, 6, 9, rp[2]).r(29, 3, 2, 9, rp[0]).e(32, 3.6, 4.6, 2.8, R.verm);
    if (f === 2) { for (const x of [18, 38]) p.l(x, 30, x + 7, 37, TINTA, 2).l(x + 7, 30, x, 37, TINTA, 2); p.e(32, 45, 5, 3, TINTA); }
    else { for (const x of [17, 36]) p.e(x + 5.5, 33, 6, 5.4, '#fff').r(x + 4, 31, 4, 5, f ? '#c22a43' : TINTA); p.l(15, 24, 26, 28, TINTA, 2).l(48, 24, 37, 28, TINTA, 2).e(32, 45, 9, 4, TINTA).r(26, 42, 3, 2, '#fff').r(35, 42, 3, 2, '#fff'); }
  }));
  SP.rai = [0, 1, 2].map(f => spr(72, 52, p => {
    const asa = f === 1 ? 6 : 0; if (f < 2) p.e(26, 12 + asa, 17, 6, ['#fff', '#d9f6ff', '#9fd0ee'], .4).e(42, 11 + asa, 13, 5, ['#fff', '#d9f6ff', '#9fd0ee'], .4); else p.e(20, 40, 15, 4, '#9fd0ee');
    for (const x of [28, 35, 41]) p.l(x, 36, x - 5, 48, '#49266f', 2);
    p.e(18, 30, 16, 12, R.roxo, .5); for (const x of [10, 17, 24]) p.l(x, 20, x - 2, 40, '#49266f'); p.e(38, 29, 8, 7.6, R.roxo).e(53, 24, 12, 11, R.formiga, .3);
    p.l(50, 14, 45, 5, '#501b33', 2).l(58, 14, 64, 5, '#501b33', 2).m(46, 7, ['a..a..a..a.', 'aa.aa.aa.aa', 'aaaaaaaaaaa', 'bbcbbcbbcbb', 'aaaaaaaaaaa'], { a: '#ffc22e', b: '#ffe768', c: '#e23d4a' });
    if (f === 2) { for (const x of [48, 57]) p.l(x, 20, x + 4, 24, TINTA, 2).l(x + 4, 20, x, 24, TINTA, 2); } else p.r(48, 19, 5, 7, '#fff').r(57, 19, 5, 7, '#fff').r(50, 21, 3, 5, TINTA).r(59, 21, 3, 5, TINTA).l(46, 16, 52, 18, TINTA, 2).l(63, 16, 58, 18, TINTA, 2);
    p.r(52, 30, 8, 2, '#501b33').l(51, 32, 48, 36, '#ffe9c0', 2).l(60, 32, 62, 36, '#ffe9c0', 2);
  }));
  SP.falante = { vovo: SP.vovo, bule: SP.bule, heroi: SP.parado[0], torr: SP.torr[0], ping: SP.ping[0], pan: SP.pan[0], rai: SP.rai[0] }; SP.amigos.forEach((a, i) => SP.falante['a' + i] = a);
}

// ---------- blocos do cenário ----------
const MUNDOS = [
  { nome: 'Cozinha', ceu: ['#ffd9a0', '#ffb98a'], mus: 'm0', cor: '#ee4b4b', p: ['#ffe9b8'], som: '#7a2b45' },
  { nome: 'Geladeira', ceu: ['#cdeeff', '#7fc4ee'], mus: 'm1', cor: '#2f8fd0', p: ['#fff', '#e6f7ff'], som: '#1f4a86' },
  { nome: 'Fogão', ceu: ['#7a1f3a', '#3a1230'], mus: 'm2', cor: '#ee6b2b', p: ['#ffc22e', '#ff8a4a'], som: '#2a0d22' },
  { nome: 'Formigueiro', ceu: ['#3a2350', '#1d1433'], mus: 'm3', cor: '#7a3fa8', p: ['#7df0c8', '#b7ffe0'], som: '#150d28' },
  { nome: 'Sobremesa', ceu: ['#ffc9dc', '#ff94b8'], mus: 'm4', cor: '#c84a86', p: ['#fff', '#ffe768', '#8fd6f5'], som: '#6a1f4e' },
  { nome: 'Mesa', ceu: ['#ffd9a0', '#ffb98a'], mus: 'mesa', cor: '#ee4b4b', p: ['#ffe9b8'], som: '#7a2b45' },
];
function pintarFase(N) { // tudo o que é parado vai para uma tela só
  const c = novaTela(N.w * T, N.h * T), x = c.getContext('2d'), w = N.def.mundo, r = (a, b, l, h, k) => { x.fillStyle = k; x.fillRect(a, b, l, h); };
  const h2 = (a, b) => { const n = Math.sin(a * 127.1 + b * 311.7) * 43758.5; return n - Math.floor(n); };
  const solo = (i, j) => { const k = tile(N, i, j); return k === 1 || j >= N.h; };
  for (let j = 0; j < N.h; j++) for (let i = 0; i < N.w; i++) {
    const k = tile(N, i, j), X = i * T, Y = j * T, n = h2(i, j);
    if (k === 1) {
      const topo = !solo(i, j - 1), prof = solo(i, j - 2) && solo(i, j - 1);
      if (w === 0 || w === 5) { // madeira com toalha xadrez
        r(X, Y, 16, 16, prof ? '#8d4a3a' : '#a65c40'); r(X, Y + 15, 16, 1, '#6d3336'); r(X, Y, 16, 1, prof ? '#a35a42' : '#bf7349');
        r(X + (n * 12 | 0), Y + 5, 4, 1, '#7c3f38'); r(X + (n * 7 | 0), Y + 10, 7, 1, '#7c3f38'); if (i % 4 === 0) r(X, Y, 1, 16, '#6d3336');
        if (topo) { for (let a = 0; a < 4; a++) for (let b = 0; b < 2; b++) r(X + a * 4, Y + b * 4, 4, 4, (a + b + i * 0) % 2 ? '#fff6ea' : '#ee4b4b'); r(X, Y, 16, 1, '#ffd2c4'); r(X, Y + 8, 16, 2, '#fff6ea'); for (let a = 0; a < 16; a += 4) { r(X + a, Y + 10, 3, 1, '#fff6ea'); r(X + a + 1, Y + 11, 1, 1, '#fff6ea'); r(X + a, Y + 11, 1, 1, '#6d3336'); } r(X, Y + 12, 16, 1, '#7c3f38'); }
      } else if (w === 1) { // gelo
        r(X, Y, 16, 16, prof ? '#4f93cf' : '#69b1e2'); if (n > .5) { r(X + 3, Y + 4, 1, 6, '#9fd8f5'); r(X + 4, Y + 3, 1, 4, '#9fd8f5'); } if (n > .75) r(X + 10, Y + 9, 3, 1, '#c9f1ff'); if (n < .2) { r(X + 9, Y + 5, 1, 4, '#3b78b8'); r(X + 10, Y + 8, 3, 1, '#3b78b8'); }
        r(X, Y + 15, 16, 1, '#3f80bf');
        if (topo) { r(X, Y, 16, 5, '#fff'); r(X, Y + 5, 16, 1, '#d9f0fc'); for (let a = 0; a < 16; a += 4) { const q = 1 + (h2(i * 4 + a, 3) * 5 | 0); r(X + a, Y + 5, 3, q, '#fff'); r(X + a + 2, Y + 5, 1, q, '#d2ecfa'); } }
      } else if (w === 2) { // tijolo e grelha
        r(X, Y, 16, 16, '#4a1c33'); for (let b = 0; b < 2; b++) for (let a = -1; a < 2; a++) { const ox = a * 16 + (b % 2 ? 8 : 0), x1 = Math.max(0, ox), x2 = Math.min(16, ox + 15); if (x2 > x1) { r(X + x1, Y + b * 8, x2 - x1, 7, prof ? '#7a2a3c' : '#96343f'); r(X + x1, Y + b * 8, x2 - x1, 1, prof ? '#93373f' : '#b9493f'); } }
        if (topo) { r(X, Y, 16, 6, '#2b2440'); r(X, Y, 16, 2, '#8f8aa8'); r(X, Y + 2, 16, 1, '#5d587a'); for (let a = 1; a < 16; a += 5) r(X + a, Y + 3, 3, 3, '#ff8a3c'); for (let a = 1; a < 16; a += 5) r(X + a, Y + 3, 3, 1, '#ffd24d'); r(X, Y + 6, 16, 1, '#1d1433'); }
      } else if (w === 3) { // terra
        r(X, Y, 16, 16, prof ? '#3d2443' : '#57304c'); for (let q = 0; q < 3; q++) { const a = h2(i * 3 + q, j) * 13 | 0, b = h2(j * 5 + q, i) * 13 | 0; r(X + a, Y + b, 3, 2, prof ? '#4d2e50' : '#704058'); r(X + a, Y + b + 2, 3, 1, '#2d1a38'); }
        if (n > .88) { r(X + 4, Y + 5, 6, 5, '#d9a565'); r(X + 4, Y + 5, 6, 1, '#ffe0a0'); r(X + 6, Y + 7, 1, 1, '#8a4a30'); r(X + 8, Y + 8, 1, 1, '#8a4a30'); }
        if (topo) { r(X, Y, 16, 4, '#4bb58f'); r(X, Y, 16, 1, '#a5f0b8'); for (let a = 0; a < 16; a += 3) r(X + a, Y + 4, 2, 1 + (h2(i * 5 + a, 1) * 4 | 0), '#2f8478'); }
      } else { // bolo
        const cam = j % 3; r(X, Y, 16, 16, cam === 0 ? '#8a4a3c' : cam === 1 ? '#7a3d36' : '#fff0dc'); if (cam === 2) { r(X, Y, 16, 1, '#ffd9c0'); r(X, Y + 11, 16, 5, '#8a4a3c'); } r(X + (n * 12 | 0), Y + 6, 2, 1, '#5e2b2e'); r(X + (n * 5 | 0), Y + 13, 2, 1, '#5e2b2e');
        if (topo) { r(X, Y, 16, 7, '#ff9ac0'); r(X, Y, 16, 2, '#ffd6e6'); for (let a = 0; a < 16; a += 4) r(X + a, Y + 7, 3, 1 + (h2(i * 4 + a, 9) * 6 | 0), '#ff9ac0'); r(X + (n * 12 | 0), Y + 3, 3, 1, ['#8fd6f5', '#ffe768', '#fff', '#8bd450'][n * 40 % 4 | 0]); }
      }
      const esc = 'rgba(40,14,40,.55)';
      if (!solo(i - 1, j)) { r(X, Y, 1, 16, esc); r(X + 1, Y + (topo ? 1 : 0), 1, 16, 'rgba(255,255,255,.16)'); } if (!solo(i + 1, j)) { r(X + 15, Y, 1, 16, esc); r(X + 13, Y, 2, 16, 'rgba(40,14,40,.18)'); } if (topo) r(X, Y - 1, 16, 1, esc);
      if (!solo(i, j + 1)) r(X, Y + 15, 16, 1, esc);
    } else if (k === 2) {
      const e = tile(N, i - 1, j) !== 2, d = tile(N, i + 1, j) !== 2, pal = [['#ffd9a0', '#c98850', '#8a4f34'], ['#fff', '#a9dcf5', '#4c8fc8'], ['#cfcbe0', '#7a7598', '#3d3858'], ['#c0f5c8', '#8a6a4c', '#4c2f3c'], ['#fff0dc', '#ff9ac0', '#b64b78'], ['#ffd9a0', '#c98850', '#8a4f34']][w];
      r(X, Y, 16, 1, TINTA); r(X, Y + 1, 16, 2, pal[0]); r(X, Y + 3, 16, 3, pal[1]); r(X, Y + 6, 16, 1, pal[2]); r(X, Y + 7, 16, 1, TINTA); if (e) { r(X, Y, 1, 8, TINTA); r(X + 3, Y + 8, 2, 3, TINTA); } if (d) { r(X + 15, Y, 1, 8, TINTA); r(X + 11, Y + 8, 2, 3, TINTA); }
    } else if (k === 3) {
      const pal = [['#fff', '#cfd8e3', '#7d8aa6'], ['#fff', '#a9e4ff', '#4c9fdb'], ['#ffe0a0', '#ff8a4a', '#a92a3c'], ['#e6c4f0', '#a05cb8', '#54297a'], ['#fff', '#8fe0f0', '#3f8fc0']][w] || ['#fff', '#ccc', '#888'];
      for (let a = 0; a < 3; a++) { const cx = X + 3 + a * 5; for (let q = 0; q < 10; q++) { const l = 1 + (q >> 1); r(cx - (l >> 1) - 1, Y + 6 + q, l + 2, 1, TINTA); r(cx - (l >> 1), Y + 6 + q, l, 1, pal[1]); r(cx - (l >> 1), Y + 6 + q, 1, 1, pal[0]); if (l > 2) r(cx + (l >> 1), Y + 6 + q, 1, 1, pal[2]); } r(cx, Y + 5, 1, 1, TINTA); }
    }
  }
  return c;
}

// ---------- fundos em camadas ----------
const LF = 480;
function criarFundo(w) {
  const cam = [], nova = f => { const c = novaTela(LF, H), x = c.getContext('2d'); cam.push({ c, f }); const o = {
    r: (a, b, l, h, k) => { x.fillStyle = k; for (const d of [0, -LF, LF]) x.fillRect(a + d | 0, b | 0, l, h); },
    e: (cx, cy, rx, ry, k) => { for (let y = -ry; y <= ry; y++) { const l = Math.sqrt(Math.max(0, 1 - (y / ry) ** 2)) * rx | 0; if (l) o.r(cx - l, cy + y, l * 2, 1, k); } },
    px: (p, a, b) => { const s = p.o ? p : p; x.drawImage(s, a, b); }, x }; return o; };
  const grad = (o, a, b, n = 6) => { const h = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16)), A = h(a), B = h(b); for (let y = 0; y < H; y++) for (let q = 0; q < 4; q++) { const t = lim((Math.floor(y / H * n * 1 + (BAYER[y & 3][q] / 16 - .5)) + .5) / n, 0, 1); o.x.fillStyle = `rgb(${A.map((v, i) => ri(v + (B[i] - v) * t))})`; for (let X = q; X < LF; X += 4) o.x.fillRect(X, y, 1, 1); } };
  const cz = w === 0 || w === 5;
  if (cz) {
    const a = nova(.1); grad(a, '#ffe2b0', '#f7b98e', 7);
    for (let i = 0; i < LF; i += 24) for (let j = 84; j < H; j += 24) { a.r(i, j, 23, 23, '#fbe6cd'); a.r(i, j, 23, 1, '#fff6e6'); a.r(i + 22, j, 1, 23, '#e6b99c'); a.r(i, j + 22, 23, 1, '#e6b99c'); if ((i + j) / 24 % 2 < 1) { a.r(i + 10, j + 5, 3, 13, '#7fb3cf'); a.r(i + 5, j + 10, 13, 3, '#7fb3cf'); a.r(i + 10, j + 10, 3, 3, '#ffc65c'); } }
    a.r(0, 80, LF, 5, '#c8745a'); a.r(0, 80, LF, 1, '#ffd0a0');
    const b = nova(.25);
    for (const X of [40, 300]) { // janelas ao fim da tarde
      b.r(X, 14, 84, 62, '#8a4a44'); b.r(X + 3, 17, 78, 56, '#ff9d6e'); b.r(X + 3, 17, 78, 18, '#ffcf7a'); b.r(X + 3, 35, 78, 10, '#ffb56e'); b.e(X + 56, 40, 11, 11, '#fff0b0');
      b.e(X + 20, 74, 24, 18, '#a85a78'); b.e(X + 62, 78, 26, 18, '#8d4a70'); b.r(X + 3, 70, 78, 3, '#6d3a62'); b.r(X + 40, 14, 4, 62, '#8a4a44'); b.r(X, 42, 84, 3, '#8a4a44'); b.r(X - 5, 74, 94, 6, '#b0644e'); b.r(X - 5, 74, 94, 1, '#ffd0a0');
      for (let i = 0; i < 26; i++) { b.r(X - 6 + i, 10, 1, 58 - i * 1.6, i % 6 < 3 ? '#fff3e0' : '#f2cdb8'); b.r(X + 89 - i, 10, 1, 58 - i * 1.6, i % 6 < 3 ? '#fff3e0' : '#e8bfae'); } b.r(X - 9, 8, 102, 3, '#6d3a42');
    }
    for (const X of [160, 420]) { b.r(X, 56, 100, 5, '#a65c44'); b.r(X, 56, 100, 1, '#e39a68'); b.r(X + 8, 61, 4, 6, '#7c3f38'); b.r(X + 86, 61, 4, 6, '#7c3f38'); [['#d8574f', 14, 22], ['#e9b04e', 12, 17], ['#6aa9bd', 15, 26], ['#7aa35c', 12, 19], ['#c87aa0', 14, 15]].forEach(([c, l, h], i) => { const q = X + 6 + i * 18; b.r(q, 56 - h, l, h, c); b.r(q + 2, 58 - h, 2, h - 5, '#ffeed0'); b.r(q - 1, 54 - h, l + 2, 3, '#8a4a44'); b.r(q + 4, 50 - h / 2, l - 6, 5, '#fff0dc'); }); }
    const d = nova(.5); for (const X of [20, 250]) { d.r(X, 0, 130, 3, '#7a3d42'); for (let i = 0; i < 4; i++) { const q = X + 12 + i * 32; d.r(q, 3, 2, 14, '#b0705c'); if (i % 2) { d.e(q + 1, 28, 11, 11, '#b0705c'); d.e(q, 27, 8, 8, '#c98a6c'); } else { d.r(q - 1, 14, 4, 20, '#b0705c'); d.e(q + 1, 38, 6, 8, '#b0705c'); d.e(q, 37, 4, 5, '#c98a6c'); } } }
  } else if (w === 1) {
    const a = nova(.1); grad(a, '#e2f7ff', '#8fcdf0', 8); for (let i = 0; i < LF; i += 60) { a.r(i, 0, 2, H, '#a9daf3'); a.r(i + 2, 0, 1, H, '#eefbff'); } a.e(240, 8, 46, 26, '#fffef0'); a.e(240, 6, 30, 16, '#fff');
    const b = nova(.28);
    for (const Y of [78, 150]) { b.r(0, Y, LF, 5, '#6fb4de'); b.r(0, Y, LF, 2, '#d9f4ff'); for (let i = 0; i < LF; i += 12) b.r(i, Y + 5, 2, 4, '#8cc7e8'); }
    const leite = (X, Y) => { b.r(X, Y - 46, 26, 46, '#cfe6f5'); b.r(X, Y - 46, 7, 46, '#eaf7ff'); b.r(X, Y - 26, 26, 14, '#6d9fd8'); b.e(X + 13, Y - 19, 5, 4, '#eaf7ff'); for (let i = 0; i < 13; i++) b.r(X + i, Y - 46 - i, 26 - i * 2, 1, '#b5d6ec'); b.r(X + 9, Y - 63, 8, 5, '#6d9fd8'); };
    const ovo = (X, Y) => { b.r(X, Y - 9, 58, 9, '#9fb3cf'); for (let i = 0; i < 5; i++) { b.e(X + 7 + i * 11, Y - 12, 5, 7, '#f2e6e2'); b.e(X + 6 + i * 11, Y - 14, 2, 3, '#fff'); } };
    const alface = (X, Y) => { b.e(X, Y - 12, 20, 13, '#7fc0a8'); b.e(X - 6, Y - 15, 11, 9, '#a5dcb8'); b.e(X + 8, Y - 10, 9, 8, '#93cfae'); };
    const jarra = (X, Y) => { b.r(X, Y - 36, 24, 36, '#bfe3f5'); b.r(X + 2, Y - 26, 20, 24, '#f0a890'); b.r(X + 3, Y - 34, 2, 30, '#f5fdff'); b.r(X + 24, Y - 28, 7, 2, '#bfe3f5'); b.r(X + 29, Y - 28, 2, 16, '#bfe3f5'); b.r(X + 24, Y - 13, 7, 2, '#bfe3f5'); };
    leite(24, 78); ovo(70, 78); alface(170, 78); jarra(215, 78); leite(290, 78); alface(350, 78); ovo(390, 78); jarra(40, 150); alface(110, 150); leite(150, 150); ovo(200, 150); leite(300, 150); jarra(350, 150); alface(430, 150);
    const d = nova(.55); for (let i = 0; i < LF; i += 15) { const n = 12 + (Math.sin(i * 1.7) + 1) * 13 | 0; for (let y = 0; y < n; y++) { const l = Math.max(1, 9 * (1 - y / n) | 0); d.r(i + 7 - (l >> 1), y, l, 1, '#b9e4f7'); d.r(i + 7 - (l >> 1), y, 1, 1, '#fff'); } }
  } else if (w === 2) {
    const a = nova(.08); grad(a, '#2d0f2c', '#a92f3a', 9); for (let i = 0; i < LF; i += 40) a.r(i, 0, 3, H, '#3a1230');
    const b = nova(.25); for (const X of [20, 260]) { b.r(X, 20, 170, 8, '#1f0b22'); b.r(X, 58, 170, 8, '#1f0b22'); for (const Y of [23, 61]) { b.r(X + 6, Y, 158, 3, '#ff7a3c'); b.r(X + 6, Y, 158, 1, '#ffd24d'); } b.r(X + 164, 20, 8, 46, '#1f0b22'); b.r(X - 4, 20, 6, 46, '#1f0b22'); }
    for (const X of [70, 330]) { b.r(X, 98, 66, 34, '#4d1730'); b.r(X, 98, 66, 2, '#c24a42'); b.r(X, 98, 12, 34, '#6a2238'); b.r(X - 5, 95, 76, 4, '#7d2b3e'); b.r(X - 13, 106, 13, 5, '#1f0b22'); b.r(X + 66, 106, 13, 5, '#1f0b22'); b.e(X + 33, 92, 6, 3, '#1f0b22'); }
    const d = nova(.5); for (let i = 0; i < LF; i++) { const h = 26 + Math.sin(i * PI2 / 60) * 9 + Math.sin(i * PI2 / 24) * 7 | 0; d.r(i, H - h, 1, h, '#d2403a'); d.r(i, H - h + 9, 1, h, '#f2702f'); d.r(i, H - h + 18, 1, h, '#ffb03c'); }
  } else if (w === 3) {
    const a = nova(.08); grad(a, '#46295c', '#1d1433', 8); for (const [X, Y, s] of [[60, 60, 30], [180, 110, 40], [320, 50, 34], [430, 120, 30]]) { a.e(X, Y, s, s * .6 | 0, '#2a1a42'); a.e(X, Y + 3, s - 6, s * .42 | 0, '#563468'); a.e(X, Y + 5, s - 14, s * .25 | 0, '#7d4a72'); }
    const b = nova(.28); for (const [X, Y, l] of [[0, 78, 150], [210, 58, 120], [370, 96, 110], [130, 136, 140]]) { b.r(X, Y, l, 7, '#3a2348'); b.r(X, Y, l, 1, '#6a4470'); for (let i = 6; i < l - 10; i += 17) { const c = ['#8a5a56', '#a5785a', '#73486a'][i % 3]; b.e(X + i + 4, Y - 5, 6, 5, c); b.r(X + i + 1, Y - 8, 3, 1, '#d9a577'); } }
    for (const [X, Y] of [[30, 130], [280, 150], [410, 60], [200, 40]]) { b.r(X, Y, 4, 14, '#7fa8a0'); b.e(X + 2, Y, 10, 6, '#2f9a94'); b.e(X, Y - 2, 6, 3, '#7df0c8'); }
    const d = nova(.5); for (let i = 0; i < LF; i += 22) { const n = 14 + (Math.sin(i * 2.3) + 1) * 22 | 0; for (let y = 0; y < n; y++) d.r(i + Math.sin(y * .22 + i) * 3, y, y < n * .6 ? 3 : 2, 1, '#24152f'); }
  } else {
    const a = nova(.08); grad(a, '#ffd9e6', '#ff9dc0', 8); a.e(110, 44, 24, 24, '#fff3c8'); for (const [X, Y] of [[40, 30], [230, 50], [380, 26]]) { a.e(X, Y, 26, 9, '#fff'); a.e(X + 12, Y - 7, 14, 9, '#fff'); }
    const b = nova(.28); for (const [X, h, c, k] of [[10, 70, '#f7b4d0', '#fff'], [120, 100, '#c98bd8', '#ffe0f0'], [240, 78, '#8fc8ec', '#fff'], [360, 94, '#f5c27a', '#fff3d8']]) { b.e(X + 40, H - h, 46, 34, c); b.r(X - 6, H - h, 92, h, c); b.e(X + 30, H - h - 14, 30, 14, k); for (let i = 0; i < 6; i++) b.r(X + i * 14, H - h - 6, 8, 10 + i * 5 % 14, k); b.e(X + 34, H - h - 32, 6, 6, '#e23d5a'); b.r(X + 36, H - h - 42, 1, 6, '#7a2038'); }
    const d = nova(.5); for (let i = 0; i < 6; i++) { const X = i * 80 + 20; d.r(X, 110, 4, 70, '#fff3e6'); for (let y = 110; y < 180; y += 8) d.r(X, y, 4, 3, '#ee6a90'); d.e(X + 2, 100, 15, 15, ['#ff7aa8', '#7ac0ee', '#ffd05c'][i % 3]); d.e(X + 2, 100, 9, 9, '#fff0f5'); d.e(X + 2, 100, 5, 5, ['#ff7aa8', '#7ac0ee', '#ffd05c'][i % 3]); }
  }
  return cam;
}
const _fd = {}; const fundo = w => _fd[w] || (_fd[w] = criarFundo(w));
function desFundo(w, camx, camy = 0) {
  for (const { c, f } of fundo(w)) { let x = -ri(camx * f) % LF; if (x > 0) x -= LF; const y = f > .2 && f < .4 ? -ri(camy * f * .25) : 0; for (; x < W; x += LF) g.drawImage(c, x, y); }
}
